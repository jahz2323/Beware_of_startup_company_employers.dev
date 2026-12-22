"""Exact geometry feasibility witness, not a dynamic model."""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib
p=Path(__file__).with_name('geometry_protocol.json')
a=(F(0),F(0)); b=(F(1),F(0)); c=(F(1),F(1)); d=(F(0),F(1)); o=(F(1,2),F(1,2))
triangles=[(a,b,o),(b,c,o),(c,d,o),(d,a,o)]
def area(poly):
    return abs(sum(x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1])))/2
areas=[area(t) for t in triangles]
assert areas==[F(1,4)]*4 and sum(areas)==1
# Independent cross-section integral: base 1, altitude 1/2; integral 0..1/2 of (1-2h) dh.
assert F(1,2)-F(1,2)**2==areas[0]
# The four triangles are the four sectors cut by both diagonals. They meet only along shared boundaries.
r={'protocol_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'triangle_areas':[str(x) for x in areas],'cells_before':24,'cells_after':24,'area_before':24,'area_after':25,'four_neighbor_area_after_each':'5/4','four_neighbor_footprint_increase_percent':25,'mean_required_footprint_increase_percent':float(F(100,24)),'decision':'geometric coverage feasible with footprint expansion; dynamic mechanism unknown','biological_validation':False}
print(json.dumps(r,indent=2,sort_keys=True))
