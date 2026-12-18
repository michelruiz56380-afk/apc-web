import json, math, sys
d=json.load(open(sys.argv[1]))
codes={'22':"Côtes-d'Armor",'29':'Finistère','35':'Ille-et-Vilaine','56':'Morbihan'}
lat0=48.1; k=math.cos(math.radians(lat0))
feats=[f for f in d['features'] if f['properties']['code'] in codes]
def proj(lon,lat): return (lon*k, -lat)
pts=[]
for f in feats:
    g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for p in polys:
        for r in p: pts+= [proj(*c) for c in r]
minx=min(p[0] for p in pts); maxx=max(p[0] for p in pts); miny=min(p[1] for p in pts); maxy=max(p[1] for p in pts)
W=800; s=W/(maxx-minx); H=(maxy-miny)*s
def P(lon,lat):
    x,y=proj(lon,lat); return ((x-minx)*s,(y-miny)*s)
out=[]
for f in feats:
    c=f['properties']['code']; g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    dstr=''
    for p in polys:
        for r in p:
            if len(r)<8: continue
            q=[P(*xy) for xy in r]
            dstr+='M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y in q)+'Z'
    out.append((c,dstr))
cent={'22':(-2.95,48.42),'29':(-4.15,48.2),'35':(-1.55,47.78),'56':(-2.85,47.85)}
res={'W':W,'H':round(H,1),'paths':out,'labels':{c:P(*cent[c]) for c in codes},'names':codes,
 'pts':{'sg':P(-1.685,48.151),'dol':P(-1.751,48.549),'rennes':P(-1.678,48.112),'stmalo':P(-2.0,48.65)}}
json.dump(res,open(sys.argv[2],'w'))
print(W,H,sum(len(p[1]) for p in out))
