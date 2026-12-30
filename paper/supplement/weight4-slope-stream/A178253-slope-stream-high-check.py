#!/usr/bin/env python3
"""Check the seven independently enumerated high-denominator rows at J=12."""
import json,importlib.util
from pathlib import Path
p=Path(__file__).parent
spec=importlib.util.spec_from_file_location('stream',p/'A178253-slope-stream.py')
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
a=json.loads((p/'A178253-degree12-high-python.json').read_text())
b=json.loads((p/'A178253-degree12-high-allpairs.json').read_text())
assert a['row']['phase_histogram']==b['phase12']
h={(d,r):v for d,r,v in b['phase12']}
for d in b['denominators']:
    v=[h.get((d,r),0) for r in range(d)]
    _,rem=s.poly_divmod(v,s.cyclotomic(d))
    assert any(rem)
    print(d,sum(v),next((i,a) for i,a in enumerate(rem) if a))
# The large-prime and 5-adic valuations follow from unique maximum
# valuation denominator rows, provided plane denominator is smaller.
from fractions import Fraction
plane=Fraction(a['row']['plane'])
for p,k,d in [(5,3,125),(127,1,127),(131,1,131),(137,1,137),(139,1,139)]:
    assert 144//d==1 and plane.denominator%(p**k)
    assert sum(v for (e,r),v in h.items() if e==d)%p
print('seven phase rows and five mean-denominator valuations verified')
