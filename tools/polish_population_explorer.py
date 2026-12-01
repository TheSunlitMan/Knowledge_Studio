#!/usr/bin/env python3
"""Knowledge Studio California Explorer v3. Patch v2 in place; no network."""
import argparse,json,re,shutil,time
from pathlib import Path
from shapely.geometry import Polygon
import shapely
from pyproj import Geod,Transformer
ROOT=Path.home()/'Projects/Knowledge_Studio'
BOOK=re.compile(r'(<script id="book-data" type="application/json">)(.*?)(</script>)',re.S)
SCRIPT=re.compile(r'(<script id="ks-real-pop-script">)(.*?)(</script>)',re.S)
def dump(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'),allow_nan=False).replace('<','\\u003c')
def replace(s,a,b):
    if s.count(a)!=1:raise ValueError('Unexpected v2 format: '+a[:100])
    return s.replace(a,b,1)
def patch(s):
    m=BOOK.search(s);j=SCRIPT.search(s)
    if not m or not j:raise ValueError('Map or notebook data missing')
    js=j[2]
    if 'KS_POP_V3' in js:raise ValueError('Already upgraded')
    if 'const R=' not in js or 'const palette=' not in js:raise ValueError('Requires Explorer v2')
    d=json.JSONDecoder();rows,n=d.raw_decode(js.split('const R=',1)[1]);tail=js.split('const R=',1)[1][n:];assert tail.startswith(',C=');cities,n=d.raw_decode(tail[3:]);tail=tail[3+n:];assert tail.startswith(',L=');levels,_=d.raw_decode(tail[3:]);assert len(rows)>8000 and len({r[0] for r in rows})==len(rows)
    print('Building outline from existing census polygons...',flush=True)
    shapes=[shapely.make_valid(Polygon(p[0],p[1:])) for r in rows for p in r[6] if p and len(p[0])>=4]
    geom=shapely.union_all(shapes).simplify(.35,preserve_topology=True)
    def polygons(g):
        if g.geom_type=='Polygon':yield g
        elif hasattr(g,'geoms'):
            for sub in g.geoms:yield from polygons(sub)
    outline=[[[round(x,3),round(y,3)] for x,y in p.exterior.coords] for p in polygons(geom) if p.area>0.1]
    geod=Geod(ellps='WGS84'); tr=Transformer.from_crs(4326,3310,always_xy=True)
    rings=[]
    for km in range(100,901,100):
        pts=[]
        for az in range(0,361,3):
            lon,lat,_=geod.fwd(-122.2585,37.8719,az,km*1000); x,y=tr.transform(lon,lat);pts.append([round(x/1000,3),round(y/1000,3)])
        rings.append([km,pts])
    books=json.loads(m[2]);assert len(books)==5 and sum(len(b['cells']) for b in books.values())==320
    c=next(c for c in books['eda_ii']['cells'] if c['id']=='eda_ii-5193dc68');h=c['html']
    h=replace(h,'<option value="2">2D · плотность</option>','<option value="2" selected>2D · плотность</option>')
    h=replace(h,'<button data-k="reset">Сброс</button>','''<button data-k="reset">Сброс</button><label>Ракурс <select data-k="preset"><option value="state">California</option><option value="UC Berkeley">Bay Area</option><option value="Los Angeles">Los Angeles</option><option value="San Diego">San Diego</option><option value="Sacramento">Sacramento</option><option value="custom">Пользовательский</option></select></label><label><input type="checkbox" data-k="labels" checked> Города</label><label><input type="checkbox" data-k="outline" checked> Контур</label><label><input type="checkbox" data-k="rings"> Кольца 100 км</label><label><input type="checkbox" data-k="pan"> Перемещение</label><p style="flex-basis:100%;margin:4px 0;color:var(--muted);font-size:12px">2D: перетаскивание карты. 3D: вращение; Shift + перетаскивание — панорама. Колесо мыши над картой — масштаб. Кольца показывают геодезические расстояния от Berkeley. Пресеты работают в обоих режимах.</p>''')
    h=replace(h,'max="250" value="100"','max="650" value="100"')
    h=replace(h,'California Population Explorer · Census 2020','California Population Explorer · Census 2020 · v3')
    c['html']=h
    js=replace(js,'const palette=','const KS_POP_V3=true,OUTLINE='+dump(outline)+',RINGS='+dump(rings)+';const palette=')
    js=replace(js,'let angle=-.22,tilt=.70,sel=null','let fx=cx,fy=cy,angle=-.22,tilt=.70,sel=null')
    js=replace(js,'let X=x-cx,Y=y-cy','let X=x-fx,Y=y-fy')
    js=replace(js,'500-cx*z,350+cy*z','500-fx*z,350+fy*z')
    js=replace(js,'x=(p[0]-500)/z+cx,y=(350-p[1])/z+cy','x=(p[0]-500)/z+fx,y=(350-p[1])/z+fy')
    js=replace(js,"g.fillRect(0,0,1000,680);hit=[];",'''g.fillRect(0,0,1000,680);hit=[];function line(pts,stroke,width){g.beginPath();pts.forEach(([x,y],i)=>{let p=P(x,y);i?g.lineTo(...p):g.moveTo(...p)});g.strokeStyle=stroke;g.lineWidth=width;g.stroke()}if(!flat&&q('outline').checked)for(const ring of OUTLINE)line(ring,'#7a9ca4',1.4);''')
    js=replace(js,"// Labels have fixed, readable contrast and avoid overlap.",'''if(flat&&q('outline').checked)for(const ring of OUTLINE)line(ring,'#83aeb5',1.3);if(q('rings').checked){g.save();g.setLineDash([5,5]);for(const [km,pts] of RINGS){line(pts,'#a9c9f088',1);const p=P(...pts[30]);if(p[0]>15&&p[0]<940&&p[1]>20&&p[1]<650){g.fillStyle='#d5e8ff';g.font='12px system-ui';g.fillText(km+' km',p[0]+5,p[1]-5)}}g.restore()}// Labels have fixed, readable contrast and avoid overlap.''')
    js=replace(js,'for(const [name,x,y] of C){','for(const [name,x,y] of (q(\'labels\').checked?C:[])){')
    js=replace(js,"drag=[e.clientX,e.clientY,angle,tilt]","drag=[e.clientX,e.clientY,angle,tilt,fx,fy,e.shiftKey||q('pan').checked||mode()!=='3']")
    js=replace(js,"if(drag&&mode()==='3'&&Math.hypot(e.clientX-drag[0],e.clientY-drag[1])>3){angle=drag[2]+(e.clientX-drag[0])*.008;tilt=Math.max(.25,Math.min(.95,drag[3]+(e.clientY-drag[1])*.004));preview()}","""if(drag&&Math.hypot(e.clientX-drag[0],e.clientY-drag[1])>3){if(drag[6]){let box=cv.getBoundingClientRect(),z=+q('zoom').value/100*510/span,a=mode()==='3'?angle:0,t=mode()==='3'?tilt:1,u=(e.clientX-drag[0])*1000/box.width/z,v=-(e.clientY-drag[1])*680/box.height/z/t;fx=drag[4]-u*Math.cos(a)-v*Math.sin(a);fy=drag[5]+u*Math.sin(a)-v*Math.cos(a)}else{angle=drag[2]+(e.clientX-drag[0])*.008;tilt=Math.max(.25,Math.min(.95,drag[3]+(e.clientY-drag[1])*.004))}q('preset').value='custom';preview()}""")
    js=replace(js,"q('reset').onclick=()=>{angle=-.22;tilt=.70;sel=null;","""for(const k of ['labels','outline','rings'])q(k).onchange=schedule;q('preset').onchange=()=>{let name=q('preset').value;if(name==='custom')return;let city=C.find(c=>c[0]===name);fx=city?city[1]:cx;fy=city?city[2]:cy;q('zoom').value=city?(name==='UC Berkeley'?400:480):100;angle=-.22;tilt=.70;schedule()};cv.addEventListener('wheel',e=>{e.preventDefault();q('zoom').value=Math.max(60,Math.min(650,+q('zoom').value*Math.exp(-e.deltaY*.001)));q('preset').value='custom';preview()},{passive:false});q('reset').onclick=()=>{fx=cx;fy=cy;q('preset').value='state';angle=-.22;tilt=.70;sel=null;""")
    # Add distinct outlines on extruded tops only at regional zoom, not during movement.
    js=replace(js,'polygon(u,color(n,shade));if(!interact)hit.push','polygon(u,color(n,shade));if(hh>.005&&!interact&&+q(\'zoom\').value>=250){g.strokeStyle=\'rgba(8,18,24,.28)\';g.lineWidth=.55;g.stroke()}if(!interact)hit.push')
    out=s[:m.start(2)]+dump(books)+s[m.end(2):];out=SCRIPT.sub(lambda _:j[1]+js+j[3],out,count=1);assert json.loads(BOOK.search(out)[2])==books
    print(f'Preserved {len(rows)} tracts, population {sum(r[1] for r in rows):,}, {len(levels)} LOD levels.');return out

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--html',type=Path,default=ROOT/'docs/exploratory-data-analysis/index.html');a=ap.parse_args();p=a.html;s=p.read_text(encoding='utf-8');out=patch(s);b=Path.home()/'.cache/knowledge-studio/backups';b.mkdir(parents=True,exist_ok=True);backup=b/f'eda-before-map-v3-{time.time_ns()}.html';shutil.copy2(p,backup);tmp=p.with_suffix('.tmp');tmp.write_text(out,encoding='utf-8');tmp.replace(p);print('V3 installed:',p,'\nBackup:',backup)
if __name__=='__main__':main()
