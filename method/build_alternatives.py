"""Build data/alternatives.geojson: land closer to Walpole substation than the Longmarsh sites.
Inputs: data/longmarsh.geojson (scheme), data/lowgrade.geojson (Defra predictive ALC 3b/4/5 blocks >=5 ha),
data/flood-zones.geojson (EA Flood Map for Planning), brownfield register extract (planning.data.gov.uk, 7 Dec 2026)."""
import json, sys
from shapely.geometry import shape, mapping, Point
from shapely.ops import transform, unary_union
from pyproj import Transformer
R = sys.argv[1]
TF = Transformer.from_crs(4326, 27700, always_xy=True).transform
TB = Transformer.from_crs(27700, 4326, always_xy=True).transform
D = json.load(open(R + '/data/longmarsh.geojson'))
G = {f['properties']['kind']: transform(TF, shape(f['geometry'])) for f in D['features'] if f['properties']['kind'] != 'tower'}
W = G['walpole_substation']; WC = W.centroid
parts = list(G['solar'].geoms)
west = unary_union([p for p in parts if p.centroid.x < 562000]); east = unary_union([p for p in parts if p.centroid.x >= 562000])
REF = {'west': W.distance(west), 'dc': W.distance(G['datacentre_west']), 'east': W.distance(east)}
print({k: round(v / 1000, 2) for k, v in REF.items()})
B = G['boundary_area'].buffer(0)
FZ = [(f['properties']['flood_zone'], transform(TF, shape(f['geometry'])).buffer(0)) for f in json.load(open(R + '/data/flood-zones.geojson'))['features']]
FZ3 = unary_union([g for z, g in FZ if z == 'FZ3']); FZ2 = unary_union([g for z, g in FZ if z != 'FZ3'])
FZBOX = transform(TF, shape({'type': 'Polygon', 'coordinates': [[[0, 52.48], [0.8, 52.48], [0.8, 52.84], [0, 52.84], [0, 52.48]]]}))
ORG = {'257': 'Peterborough City Council', '176': 'Huntingdonshire District Council', '186': "Borough Council of King's Lynn and West Norfolk", '296': 'South Holland District Council', '138': 'Fenland District Council'}
def closer(d):
    return 'west' if d < REF['west'] else 'dc' if d < REF['dc'] else 'east' if d < REF['east'] else 'none'
feats = []
# rings: equal distance from the substation's edge to the nearest part of each Longmarsh element
for key, label in [('west', 'Western Site solar'), ('dc', 'data centre zone'), ('east', 'Eastern Site solar')]:
    from shapely.geometry import LineString
    ring = LineString(W.buffer(REF[key], 128).exterior.coords)
    feats.append({'type': 'Feature', 'properties': {'kind': 'ring', 'ref': key, 'label': f'{REF[key]/1000:.1f} km: same distance as the {label}'},
                  'geometry': mapping(transform(TB, ring))})
# brownfield
addr = dict(x.split('|', 1) for x in open('' + R + '/method/brownfield_addresses.txt').read().strip().split(';'))
nb = 0
for row in open(R + '/method/brownfield_extract.txt').read().strip().split(';'):
    _, ha, lon, lat, org, perm, ent = row.split(',')
    pt = transform(TF, Point(float(lon), float(lat)))
    d = W.distance(pt)
    if d > 25000: continue
    fz = None
    if FZBOX.contains(pt): fz = 'FZ3' if FZ3.contains(pt) else 'FZ2' if FZ2.contains(pt) else 'FZ1'
    feats.append({'type': 'Feature', 'properties': {'kind': 'bf', 'name': addr[ent].strip().rstrip(','), 'ha': round(float(ha), 2), 'org': ORG.get(org, org),
        'perm': int(perm), 'entity': int(ent), 'km': round(d / 1000, 1), 'dir': 'west' if pt.x < WC.x else 'east', 'closer': closer(d), 'fz': fz},
        'geometry': {'type': 'Point', 'coordinates': [float(lon), float(lat)]}})
    nb += 1
# lower-grade blocks
nl = 0
for f in json.load(open(R + '/data/lowgrade.geojson'))['features']:
    p = f['properties']
    if p.get('ring'): continue
    g = transform(TF, shape(f['geometry'])).buffer(0)
    d = W.distance(g)
    if d >= REF['east']: continue
    ov = g.intersection(B).area / 1e4
    fz3 = None
    if FZBOX.contains(g.centroid): fz3 = round(100 * g.intersection(FZ3).area / g.area)
    feats.append({'type': 'Feature', 'properties': {'kind': 'low', 'grade': p['grade'], 'ha': p['ha'], 'ha_undesignated': p['ha_undesignated'],
        'km': round(d / 1000, 1), 'dir': 'west' if g.centroid.x < WC.x else 'east', 'closer': closer(d), 'in_site_ha': round(ov), 'fz3': fz3},
        'geometry': f['geometry']})
    nl += 1
out = {'type': 'FeatureCollection', 'properties': {'ref_km': {k: round(v / 1000, 2) for k, v in REF.items()}, 'walpole': list(transform(TB, WC).coords)[0]}, 'features': feats}
json.dump(out, open(R + '/data/alternatives.geojson', 'w'), separators=(',', ':'))
print('brownfield', nb, 'lowgrade', nl)
# summary
import collections
S = collections.defaultdict(lambda: collections.Counter())
for f in feats:
    p = f['properties']
    if p['kind'] == 'ring': continue
    for lim in ('west', 'dc', 'east'):
        order = ['west', 'dc', 'east']
        if p['closer'] != 'none' and order.index(p['closer']) <= order.index(lim):
            k = p['kind'] + '_' + p['dir']
            S[lim][k + '_n'] += 1; S[lim][k + '_ha'] += p.get('ha_undesignated', p['ha']) - p.get('in_site_ha', 0)
for k, v in S.items(): print(k, dict(v))
