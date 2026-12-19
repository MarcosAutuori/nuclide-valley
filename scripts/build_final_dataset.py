"""Create a geometry-only half-life input. Never overwrite the scientific source."""
import argparse
import csv
import math
from collections import defaultdict, Counter
from decimal import Decimal
from pathlib import Path

TMIN = Decimal('8.608e-23')
TMAX = Decimal('4.35e17')
LOG_RANGE = math.log(float(TMAX/TMIN))

def height(t):
    return max(0.0,min(100.0,100.0*math.log(float(TMAX/t))/LOG_RANGE))

def equivalent_time(h):
    if h <= 0: return str(TMAX).lower()
    if h >= 100: return str(TMIN).lower()
    t = float(TMAX)*math.exp(-h*LOG_RANGE/100.0)
    return format(t,'.12g')

def bracket(p, points):
    lower = [v for v in points if v < p]
    upper = [v for v in points if v > p]
    if not lower or not upper: return None
    return max(lower), min(upper)

def interpolate(p, lo, hi, h_lo, h_hi):
    return h_lo+(h_hi-h_lo)*(p-lo)/(hi-lo)

def build(src, dst, audit):
    with src.open(encoding='utf-8',newline='') as f:
        reader=csv.DictReader(f); rows=list(reader)
        assert reader.fieldnames==['nuclide','A','Z','half_life_s']
    keys={(int(r['A']),int(r['Z'])):r for r in rows}
    assert len(keys)==len(rows)
    known={}
    all_by_z=defaultdict(list)
    a_by_z=defaultdict(list)
    z_by_a=defaultdict(list)
    for (a,z),r in keys.items():
        all_by_z[z].append(a)
        raw=r['half_life_s']
        if raw=='missing': continue
        t=TMAX if raw=='stable' else Decimal(raw)
        assert t>0
        known[a,z]=height(t)
        a_by_z[z].append(a)
        z_by_a[a].append(z)
    result=[]; changes=[]
    for (a,z),r in keys.items():
        raw=r['half_life_s']; method='unchanged'; anchor=''
        if raw=='stable':
            t=str(TMAX).lower(); h=0.0; method='stable_to_cutoff'
        elif raw!='missing':
            value=Decimal(raw)
            if value>TMAX:
                t=str(TMAX).lower(); h=0.0; method='above_cutoff'
            else:
                t=raw; h=height(value)
        else:
            bx=bracket(a,a_by_z[z])
            by=bracket(z,z_by_a[a])
            if bx:
                lo,hi=bx
                hx=interpolate(a,lo,hi,known[lo,z],known[hi,z])
                anchor=f'X:({lo},{z});({hi},{z})'
                if by:
                    zl,zh=by
                    hy=interpolate(z,zl,zh,known[a,zl],known[a,zh])
                    # Give narrower brackets greater weight.
                    wx,wy=1/(hi-lo),1/(zh-zl)
                    h=(hx*wx+hy*wy)/(wx+wy)
                    method='interior_xy_interpolation'
                    anchor+=f' | Y:({a},{zl});({a},{zh})'
                else:
                    h=hx; method='interior_x_interpolation'
            elif by:
                # General fallback for possible future datasets.
                zl,zh=by
                h=interpolate(z,zl,zh,known[a,zl],known[a,zh])
                method='interior_y_interpolation'
                anchor=f'Y:({a},{zl});({a},{zh})'
            else:
                # At the isotopic edge, converge from the last known level
                # to height 100 at the outermost retained nuclide.
                if not a_by_z[z]:
                    raise ValueError(f'No known values at Z={z}')
                if a<min(a_by_z[z]):
                    near,outer=min(a_by_z[z]),min(all_by_z[z])
                elif a>max(a_by_z[z]):
                    near,outer=max(a_by_z[z]),max(all_by_z[z])
                else:
                    raise ValueError(f'Unclassified gap {(a,z)}')
                frac=abs(a-near)/abs(outer-near)
                h=known[near,z]+(100.0-known[near,z])*frac
                method='peripheral_convergence'
                anchor=f'known:({near},{z}); outer:({outer},{z})'
            h=max(0.0,min(100.0,h))
            t=equivalent_time(h)
        assert TMIN<=Decimal(t)<=TMAX
        if method!='unchanged':
            changes.append(dict(nuclide=r['nuclide'],A=a,Z=z,original_half_life_s=raw,
                final_half_life_s=t,geometry_height=format(h,'.12g'),method=method,anchors=anchor))
        result.append(dict(nuclide=r['nuclide'],A=a,Z=z,half_life_s=t))
    assert len(result)==len(rows)
    assert all(abs(height(Decimal(x['final_half_life_s']))-float(x['geometry_height']))<1e-8 for x in changes)
    dst.parent.mkdir(parents=True,exist_ok=True)
    audit.parent.mkdir(parents=True,exist_ok=True)
    for path,data in [(dst,result),(audit,changes)]:
        with path.open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n')
            w.writeheader();w.writerows(data)
    print('Records:',len(result))
    print('Changed:',dict(Counter(x['method'] for x in changes)))
    print('Height zero:',sum(Decimal(x['half_life_s'])==TMAX for x in result))
    print('Height max:',sum(Decimal(x['half_life_s'])==TMIN for x in result))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path,default=Path('data/processed/nuclides_only_seconds_symbols.csv'))
    p.add_argument('--output',type=Path,default=Path('data/processed/nuclides_only_seconds_symbols_final.csv'))
    p.add_argument('--audit',type=Path,default=Path('data/validation/geometry_adjustments.csv'))
    args=p.parse_args()
    build(args.input,args.output,args.audit)
