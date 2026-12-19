"""Transform final geometry-only seconds into normalized Blender heights."""
import argparse
import csv
import math
from decimal import Decimal
from pathlib import Path

def build(src, dst):
    with src.open(encoding='utf-8',newline='') as f:
        rows=list(csv.DictReader(f))
    times=[Decimal(r['half_life_s']) for r in rows]
    assert all(t.is_finite() and t>0 for t in times)
    tmin,tmax=min(times),max(times)
    assert tmax>tmin
    denominator=math.log(float(tmax/tmin))
    output=[]
    for row,t in zip(rows,times):
        if t==tmin: h='100'
        elif t==tmax: h='0'
        else: h=format(max(0.0,min(100.0,100*math.log(float(tmax/t))/denominator)),'.12g')
        output.append(dict(nuclide=row['nuclide'],A=row['A'],Z=row['Z'],height=h))
    assert len({(r['A'],r['Z']) for r in output})==len(rows)
    assert min(float(r['height']) for r in output)==0
    assert max(float(r['height']) for r in output)==100
    dst.parent.mkdir(parents=True,exist_ok=True)
    with dst.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['nuclide','A','Z','height'],lineterminator='\n')
        w.writeheader();w.writerows(output)
    print('Tmin:',tmin,'Tmax:',tmax,'rows:',len(output))
    print('Zero:',sum(r['height']=='0' for r in output),'Maximum:',sum(r['height']=='100' for r in output))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path,default=Path('data/processed/nuclides_only_seconds_symbols_final.csv'))
    p.add_argument('--output',type=Path,default=Path('data/processed/nuclides_blender.csv'))
    a=p.parse_args()
    build(a.input,a.output)
