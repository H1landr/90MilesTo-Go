from pathlib import Path
import json, math, os
ROOT = Path(__file__).resolve().parent
SRC = Path(os.environ.get('TEMP', r'C:\Windows\Temp')) / 'ne_50m_admin_0_countries.geojson'
data = json.loads(SRC.read_text(encoding='utf-8'))
W,H = 1100, 920
lon_min, lon_max = -89.2, -68.2
lat_min, lat_max = 17.1, 31.25
def merc(lat):
    return math.log(math.tan(math.pi/4 + math.radians(lat)/2))
def proj(lon, lat):
    x = (lon - lon_min)/(lon_max-lon_min)*W
    y = (merc(lat_max)-merc(lat))/(merc(lat_max)-merc(lat_min))*H
    return x,y
def fmt(p):
    return f'{p[0]:.1f},{p[1]:.1f}'
def rings(geom):
    if geom['type']=='Polygon':
        return [geom['coordinates'][0]]
    return [poly[0] for poly in geom['coordinates']]
names = {'United States of America':'us','Cuba':'cu','The Bahamas':'bs','Jamaica':'jm','Haiti':'ht','Dominican Republic':'do','Mexico':'mx','Turks and Caicos Islands':'tc','Cayman Islands':'ky'}
selected = []
for f in data['features']:
    n=f['properties'].get('ADMIN')
    if n not in names: continue
    for ring in rings(f['geometry']):
        lons=[p[0] for p in ring]; lats=[p[1] for p in ring]
        if max(lons) < lon_min-2 or min(lons)>lon_max+2 or max(lats)<lat_min-1 or min(lats)>lat_max+2:
            continue
        # keep region-relevant polygons; for the US keep only the Florida/Gulf coast portion
        if n=='United States of America' and max(lats)<24.0:
            continue
        pts=[proj(p[0],p[1]) for p in ring]
        selected.append((names[n],n,'M'+' L'.join(fmt(p) for p in pts)+' Z'))
# paths grouped
by={}
for code,name,d in selected:
    by.setdefault(code,[]).append((name,d))
styles={
 'us':('#f4efe2','#121413'),
 'cu':('#e13a2e','#121413'),
 'bs':('#b9bead','#121413'),
 'jm':('#b9bead','#121413'),
 'ht':('#cac9b9','#121413'),
 'do':('#e5b54a','#121413'),
 'mx':('#b9bead','#121413'),
 'tc':('#b9bead','#121413'),
 'ky':('#b9bead','#121413'),
}
labels = {
 'us':'UNITED STATES', 'cu':'CUBA', 'bs':'THE BAHAMAS', 'jm':'JAMAICA', 'ht':'HAITI', 'do':'DOMINICAN\nREPUBLIC','mx':'MEXICO'
}
# Approximate label anchors in lon/lat
anchor = {'us':(-86.2,30.2),'cu':(-79.3,22.15),'bs':(-76.6,24.9),'jm':(-77.3,18.15),'ht':(-72.9,19.0),'do':(-70.85,19.05),'mx':(-88.45,21.45)}
svg=[]
svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="map-title map-desc">')
svg.append('<title id="map-title">Schematic map of Florida, Cuba, and the northern Caribbean</title>')
svg.append('<desc id="map-desc">Map showing recent U.S. force movements and the Dominican seizure of Cuba-bound diesel, December 2026.</desc>')
svg.append('''<style>
@font-face{font-family:"Barlow Condensed";src:url("barlow-condensed-600-normal.woff2") format("woff2");font-weight:600}
@font-face{font-family:"Barlow Condensed";src:url("barlow-condensed-800-normal.woff2") format("woff2");font-weight:800}
@font-face{font-family:"IBM Plex Mono";src:url("ibm-plex-mono-500-normal.woff2") format("woff2");font-weight:500}
.map-label{font-family:"Barlow Condensed",Arial Narrow,sans-serif;font-weight:600;letter-spacing:.08em;fill:#f4efe2}
.map-mono{font-family:"IBM Plex Mono",Consolas,monospace;font-weight:500;fill:#f4efe2}
.route{fill:none;stroke:#ffd84a;stroke-width:3;stroke-dasharray:10 8;stroke-linecap:round;stroke-linejoin:round}
.route--thin{stroke-width:2;stroke-dasharray:4 6}
.leader{fill:none;stroke:#f4efe2;stroke-width:1.5;stroke-dasharray:2 4}
</style>''')
svg.append(f'<rect width="{W}" height="{H}" fill="#112f39"/>')
# graticule
svg.append('<g opacity=".15" stroke="#d7e5df" stroke-width="1">')
for lon in range(-88,-67,4):
    x,_=proj(lon,lat_min); svg.append(f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{H}"/>')
for lat in range(18,32,2):
    _,y=proj(lon_min,lat); svg.append(f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}"/>')
svg.append('</g>')
# land shapes
for code in ['us','mx','bs','tc','ky','jm','ht','do','cu']:
    fill,stroke=styles[code]
    ds=' '.join(d for _,d in by.get(code,[]))
    if ds:
        svg.append(f'<path d="{ds}" fill="{fill}" stroke="{stroke}" stroke-width="1.5" fill-rule="evenodd"/>')
# subtle inner texture on Cuba: vignette line? skip
# labels
for code in ['cu','jm','ht','do']:
    if code not in anchor: continue
    x,y=proj(*anchor[code])
    words=labels[code].split('\n')
    for i,w in enumerate(words):
        fill = '#f4efe2' if code == 'cu' else '#1a1b17'
        svg.append(f'<text x="{x:.1f}" y="{y+i*15:.1f}" text-anchor="middle" font-size="18" class="map-label" style="fill:{fill};opacity:.86;letter-spacing:.12em">{w}</text>')
# US label: only southern Florida is shown. Move to water west of peninsula for legibility
x,y=proj(-86.45,29.2)
svg.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="24" class="map-label">FLORIDA</text>')
x,y=proj(-86.45,28.65)
svg.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="11" class="map-mono" opacity=".75">UNITED STATES</text>')
# marker helper
def marker(lon,lat,color='#ffd84a',r=8,stroke='#112f39'):
    x,y=proj(lon,lat)
    return x,y,f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="{stroke}" stroke-width="2"/>'
def dotlabel(lon,lat,title,sub='',align='start',dx=14,dy=-8,color='#ffd84a',title_size=18):
    x,y=proj(lon,lat)
    parts=[f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{color}" stroke="#112f39" stroke-width="2"/>']
    anchor={'start':'start','end':'end','middle':'middle'}[align]
    parts.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{anchor}" font-size="{title_size}" class="map-label">{title}</text>')
    if sub: parts.append(f'<text x="{x+dx:.1f}" y="{y+dy+15:.1f}" text-anchor="{anchor}" font-size="11" class="map-mono" opacity=".9">{sub}</text>')
    return '\n'.join(parts)
# routes (draw before markers)
# Mayport -> western tip / north coast near Playa Covarrubias
sx,sy=proj(-81.39,30.39); ex,ey=proj(-75.95,22.03)
# cubic curve bow east over Atlantic
svg.append(f'<path d="M {sx:.1f} {sy:.1f} C {sx+80:.1f} {sy+230:.1f}, {ex+170:.1f} {ey-240:.1f}, {ex:.1f} {ey:.1f}" class="route"/>')
# arrow head near destination
svg.append(f'<path d="M {ex:.1f} {ey:.1f} l 12 -2 l -9 -10" fill="none" stroke="#ffd84a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
# Key West -> Havana
kx,ky=proj(-81.78,24.56); hx,hy=proj(-82.37,23.13)
svg.append(f'<line x1="{kx:.1f}" y1="{ky:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" class="route route--thin"/>')
# labels for routes
# route label in open Atlantic water
svg.append('<text x="710" y="342" font-size="18" class="map-label" style="fill:#ffd84a">WOODY WILLIAMS · REPORTED TRACK</text>')
svg.append('<text x="710" y="360" font-size="11" class="map-mono" opacity=".86">MAYPORT → OFF PLAYA COVARRUBIAS</text>')
# labels with markers
svg.append(dotlabel(-82.52,27.85,'MACDILL AFB · TAMPA','8 KC-135 STRATOTANKERS REPORTED','end',-15,-6))
# Jacksonville cluster: Cecil and Mayport are a few miles apart at this scale.
svg.append(dotlabel(-81.68,30.22,'JACKSONVILLE: CECIL + MAYPORT','KC-46A TANKERS · SHIP DEPARTED','start',20,3))
# Havana
svg.append(dotlabel(-82.37,23.13,'HAVANA','','start',12,25,color='#f4efe2',title_size=19))
# Key West small dot & label
svg.append(dotlabel(-81.78,24.56,'KEY WEST','','end',-12,-6,color='#f4efe2',title_size=14))
# 90 mile label near line
lx,ly=proj(-81.15,23.95)
svg.append(f'<text x="{lx:.1f}" y="{ly:.1f}" font-size="16" class="map-label" style="fill:#ffd84a">≈ 90 MILES</text>')
# Woody Williams callout marker on route endpoint region
x,y=proj(-75.95,22.03)
svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="none" stroke="#ffd84a" stroke-width="2" stroke-dasharray="4 4"/><circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="#ffd84a" stroke="#112f39" stroke-width="2"/>')
svg.append(f'<text x="{x+22:.1f}" y="{y-2:.1f}" font-size="18" class="map-label">USS HERSHEL “WOODY” WILLIAMS</text><text x="{x+22:.1f}" y="{y+15:.1f}" font-size="11" class="map-mono" opacity=".9">SPOTTED ~7.5 MI OFF PLAYA COVARRUBIAS · DEC. 24</text>')
# Guantanamo marker/ring
gx,gy=proj(-75.21,19.90)
svg.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="32" fill="none" stroke="#f4efe2" stroke-width="1.5" stroke-dasharray="4 6" opacity=".9"/>')
svg.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="7" fill="#f4efe2" stroke="#112f39" stroke-width="2"/>')
svg.append(f'<text x="{gx-24:.1f}" y="{gy+31:.1f}" text-anchor="end" font-size="18" class="map-label">GUANTÁNAMO BAY</text><text x="{gx-24:.1f}" y="{gy+47:.1f}" text-anchor="end" font-size="11" class="map-mono" opacity=".9">TRAINING EXERCISES · TROOPS REPORTED</text>')
# Haina seizure marker
hx,hy=proj(-70.03,18.42)
svg.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="16" fill="none" stroke="#ffd84a" stroke-width="2"/><circle cx="{hx:.1f}" cy="{hy:.1f}" r="7" fill="#ffd84a" stroke="#112f39" stroke-width="2"/>')
# Callout box left of marker
box_x,box_y=758,654
svg.append(f'<g><rect x="{box_x:.1f}" y="{box_y:.1f}" width="270" height="76" rx="2" fill="#112f39" stroke="#ffd84a" stroke-width="1.5"/><path d="M {box_x+270:.1f} {box_y+38:.1f} L {hx-17:.1f} {hy-2:.1f}" class="leader"/><text x="{box_x+14:.1f}" y="{box_y+27:.1f}" font-size="19" class="map-label" style="fill:#ffd84a">HAINA, DOMINICAN REPUBLIC</text><text x="{box_x+14:.1f}" y="{box_y+46:.1f}" font-size="11" class="map-mono">SEIZED: ~70,200 GAL DIESEL</text><text x="{box_x+14:.1f}" y="{box_y+62:.1f}" font-size="11" class="map-mono" opacity=".85">BOUND FOR CUBA · DEC. 26</text></g>')
# Compass/north arrow top-left
svg.append('<g transform="translate(66 365)"><path d="M0 -22 L9 10 L0 4 L-9 10 Z" fill="#f4efe2"/><text x="0" y="31" text-anchor="middle" font-size="15" class="map-label">N</text></g>')
# footer note in map
svg.append('<text x="1080" y="900" text-anchor="end" font-size="11" class="map-mono" opacity=".75">SCHEMATIC · NOT TO SCALE · POSITIONS APPROXIMATE</text>')
svg.append('</svg>')
out = ROOT/'cuba-pressure-map.svg'
out.write_text('\n'.join(svg), encoding='utf-8')
print('wrote', out, out.stat().st_size, 'bytes; polygons', len(selected))

