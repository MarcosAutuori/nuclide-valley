"""Build the canonical ENSDF-based input dataset without calculating geometry."""
import argparse
import csv
import re
from collections import Counter
from decimal import Decimal
from pathlib import Path

D = Decimal
# NUBASE2012 section 2.3: hbar * ln(2) in MeV seconds, rounded to 4 significant digits.
WIDTH_TIME_CONSTANT_MEV_S = D('4.562e-22')
WIDTH_TO_MEV = {'EV':D('1e-6'), 'KEV':D('1e-3'), 'MEV':D('1'), 'GEV':D('1e3')}
REVERSE_RELATION = {'':'', '<':'>', '<=':'>=', '>':'<', '>=':'<=', '~':'~', 'systematics':'systematics'}
ADDED_FIELDS = [
    'Canonical_source', 'Energy_width_MeV', 'Width_derived_half_life_s',
    'Model_half_life_s', 'Model_half_life_relation', 'Model_half_life_method',
    'Geometry_status'
]

def build(input_path, output_path):
    with input_path.open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        fields = list(reader.fieldnames)
        rows = list(reader)
    keys = {(int(r['Z']),int(r['N'])) for r in rows}
    assert len(keys) == len(rows), 'Duplicate nuclide keys'
    assert all(int(r['A']) == int(r['Z']) + int(r['N']) for r in rows)
    assert not set(fields) & set(ADDED_FIELDS), 'Input already has canonical fields'
    result = []
    for original in rows:
        r = dict(original)
        r.update({k:'' for k in ADDED_FIELDS})
        r['Canonical_source'] = 'NNDC ENSDF 2026-12-07'
        status = r['Half_life_status']
        if status == 'half_life':
            t = D(r['Half_life_s'])
            assert t.is_finite() and t > 0
            r['Model_half_life_s'] = r['Half_life_s']
            r['Model_half_life_relation'] = r['Half_life_relation']
            r['Model_half_life_method'] = 'reported_time'
        elif status == 'energy_width':
            match = re.fullmatch(r'([+]?(?:\d+(?:\.\d*)?|\.\d+)(?:E[+-]?\d+)?)\s+([A-Z]+)', r['Half_life_raw'], re.I)
            if not match or match[2].upper() not in WIDTH_TO_MEV:
                raise ValueError(f"Unexpected width: {r['A']} {r['Symbol']}: {r['Half_life_raw']}")
            width = D(match[1]) * WIDTH_TO_MEV[match[2].upper()]
            assert width.is_finite() and width > 0
            t = WIDTH_TIME_CONSTANT_MEV_S / width
            r['Energy_width_MeV'] = str(width.normalize()).lower()
            r['Width_derived_half_life_s'] = format(t, '.4g').lower()
            r['Model_half_life_s'] = r['Width_derived_half_life_s']
            r['Model_half_life_relation'] = REVERSE_RELATION[r['Half_life_relation']]
            r['Model_half_life_method'] = 'derived_from_total_width'
        elif status == 'stable':
            r['Model_half_life_method'] = 'stable'
            r['Geometry_status'] = 'stable_zero_height'
        elif status in ('missing','unknown','unit_missing_or_unparsed','unparsed'):
            r['Model_half_life_method'] = 'unavailable'
            r['Geometry_status'] = 'no_height'
        else:
            raise ValueError(f'Unrecognized status {status}')
        if r['Model_half_life_s']:
            relation = r['Model_half_life_relation']
            r['Geometry_status'] = {
                '':'time_value','>':'time_lower_bound','>=':'time_lower_bound',
                '<':'time_upper_bound','<=':'time_upper_bound',
                '~':'approximate_time','systematics':'systematics_time'
            }[relation]
        result.append(r)
    assert len(result) == len(rows)
    assert all(all(old[k] == new[k] for k in fields) for old,new in zip(rows, result))
    assert all(bool(r['Model_half_life_s']) == (r['Model_half_life_method'] in ('reported_time','derived_from_total_width')) for r in result)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open('w',encoding='utf-8',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=fields+ADDED_FIELDS,lineterminator='\n')
        writer.writeheader()
        writer.writerows(result)
    print('Rows:',len(result),'Columns:',len(fields)+len(ADDED_FIELDS))
    print('Methods:',dict(Counter(r['Model_half_life_method'] for r in result)))
    print('Geometry statuses:',dict(Counter(r['Geometry_status'] for r in result)))
    print('Width-derived relations:',dict(Counter(r['Model_half_life_relation'] for r in result if r['Model_half_life_method']=='derived_from_total_width')))
    return result

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path,default=Path('data/processed/ensdf_nuclides.csv'))
    p.add_argument('--output',type=Path,default=Path('data/processed/canonical_nuclides.csv'))
    args=p.parse_args()
    build(args.input,args.output)
