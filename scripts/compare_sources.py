"""Compare archived ENSDF and LiveChart ground-state data without modifying inputs."""
import argparse
import csv
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path
import zipfile

D = Decimal
FACTORS = {u: D(v) for u, v in {
    'AS':'1e-18','FS':'1e-15','PS':'1e-12','NS':'1e-9','US':'1e-6',
    'MS':'1e-3','S':'1','M':'60','MIN':'60','H':'3600','D':'86400',
    'Y':'31557600'}.items()}
WIDTHS = {'EV','KEV','MEV','GEV'}
RELATIONS = {'GT':'>','GE':'>=','LT':'<','LE':'<=','AP':'~','CA':'~','SY':'systematics'}

def read_rows(path, z, n):
    with path.open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    result = {(int(row[z]), int(row[n])):row for row in rows}
    assert len(result) == len(rows), f'Duplicate nuclide keys in {path}'
    return result

def positive(value):
    try:
        x = D(value)
        return x if x.is_finite() and x > 0 else None
    except (InvalidOperation, ValueError):
        return None

def lc_status(row):
    raw, unit = row['half_life'].strip(), row['unit_hl'].upper()
    if raw == 'STABLE': return 'stable'
    if raw == '?': return 'unknown'
    if unit in WIDTHS: return 'energy_width'
    if not raw: return 'missing'
    if unit in FACTORS and positive(raw) is not None: return 'half_life'
    return 'unparsed'

def display(value):
    return '' if value is None else str(value)

def compare(ensdf, livechart, archive, output):
    E = read_rows(ensdf, 'Z', 'N')
    L = read_rows(livechart, 'z', 'n')
    assert all(int(row['A']) == z+n for (z,n),row in E.items())
    excluded = set()
    with zipfile.ZipFile(archive) as f:
        for name in f.namelist():
            for raw in f.read(name).decode('latin1').splitlines():
                if raw[5:9] == '    ' and 'ADOPTED LEVELS' in raw[9:39]:
                    if 'UNOBSERVED' in raw[9:39] or 'NOT OBSERVED' in raw[9:39]:
                        excluded.add(raw[:5].strip())
    rows = []
    for z,n in sorted(E.keys() | L.keys(), key=lambda k:(sum(k),k[0])):
        e,l = E.get((z,n),{}),L.get((z,n),{})
        symbol = e.get('Symbol',l.get('symbol',''))
        es,ls = e.get('Half_life_status','absent'),lc_status(l) if l else 'absent'
        er,lr = e.get('Half_life_relation',''),RELATIONS.get(l.get('operator_hl',''),l.get('operator_hl',''))
        et = positive(e.get('Half_life_s','')) if es=='half_life' else None
        lt = positive(l.get('half_life','')) * FACTORS[l['unit_hl'].upper()] if ls=='half_life' else None
        source_lt = positive(l.get('half_life_sec',''))
        ratio = max(et,lt)/min(et,lt) if et is not None and lt is not None else None
        exclusion = str(z+n)+('NN' if z==0 else symbol.upper()) in excluded
        if not e: review = 'livechart_only_excluded_unobserved' if exclusion else 'livechart_only'
        elif not l: review = 'ensdf_only'
        elif es != ls: review = 'status_difference'
        elif es != 'half_life': review = 'same_status_non_time'
        elif ratio is None: review = 'invalid_time'
        elif er != lr: review = 'qualifier_difference'
        elif er or lr: review = 'qualified_values_review'
        elif ratio > D('1.1'): review = 'time_difference_over_10_percent'
        elif ratio > D('1.01'): review = 'time_difference_over_1_percent'
        else: review = 'time_agreement_within_1_percent'
        rows.append(dict(A=z+n,Z=z,N=n,Symbol=symbol,
            ENSDF_status=es,LiveChart_status=ls,ENSDF_ground_state_status=e.get('Ground_state_status',''),
            ENSDF_level_energy_raw=e.get('Level_energy_raw',''),LiveChart_level_energy=l.get('energy',''),
            LiveChart_energy_shift=l.get('energy_shift',''),ENSDF_half_life_raw=e.get('Half_life_raw',''),
            ENSDF_uncertainty_raw=e.get('Half_life_uncertainty_raw',''),ENSDF_relation=er,
            ENSDF_half_life_s=display(et),LiveChart_half_life_raw=l.get('half_life',''),
            LiveChart_unit=l.get('unit_hl',''),LiveChart_uncertainty_raw=l.get('unc_hl',''),
            LiveChart_relation=lr,LiveChart_source_seconds=l.get('half_life_sec',''),
            LiveChart_recomputed_time_s=display(lt),time_ratio_max_min=display(ratio),
            ENSDF_record_date=e.get('ENSDF_record_date',''),LiveChart_publication_cutoff=l.get('ENSDFpublicationcut-off',''),
            LiveChart_extraction_date=l.get('Extraction_date',''),review_category=review,
            ENSDF_header_excluded_unobserved=exclusion))
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print('ENSDF:',len(E),'LiveChart:',len(L),'shared:',len(E.keys() & L.keys()),'union:',len(rows))
    print('Review categories:',dict(Counter(r['review_category'] for r in rows)))
    print('Shared status pairs:',dict(Counter((r['ENSDF_status'],r['LiveChart_status']) for r in rows if 'absent' not in (r['ENSDF_status'],r['LiveChart_status']))))
    return rows

if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--ensdf',type=Path,default=Path('data/processed/ensdf_nuclides.csv'))
    p.add_argument('--livechart',type=Path,default=Path('data/raw/livechart.csv'))
    p.add_argument('--archive',type=Path,default=Path('data/raw/ensdf_261207.zip'))
    p.add_argument('--output',type=Path,default=Path('data/validation/source_comparison.csv'))
    a=p.parse_args()
    compare(a.ensdf,a.livechart,a.archive,a.output)
