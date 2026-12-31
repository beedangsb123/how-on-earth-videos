# 044: stitches NASA Blue Marble (z5) for the Americas + Natural Earth land masks for render_044.flood(); needs map/c.geojson = ne_50m_admin_0_countries
import sys; sys.path.insert(0,'/home/claude/how-on-earth-videos/pipeline')
import terrain3d as t,cv2,numpy as np,json
Z=5; lon0,lon1,lat0,lat1=-179,40,-76,82
im=np.vstack([t.mosaic(t.BLUE,lon0,a,lon1,b,Z) for a,b in ((66,82),(20,66),(-45,20),(-76,-45))])
x0,y0=t._px(lon0,lat1,Z); h,w=im.shape[:2]; print(im.shape); cv2.imwrite('map/map.jpg',im,[1,95])
D=json.load(open('map/c.geojson')); M={k:np.zeros((h,w),np.uint8) for k in 'usa na sa'.split()}
def P(r): return np.array([[(q-o) for q,o in zip(t._px(a,max(-84,min(84,b)),Z),(x0,y0))] for a,b,*_ in r]).round().astype(np.int32)
for f in D['features']:
    p=f['properties']; g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for q in polys:
        r=P(q[0]); c=np.mean([a[:2] for a in q[0]],0)
        if c[0]>-25: continue
        if p['CONTINENT']=='North America': cv2.fillPoly(M['na'],[r],255)
        if p['CONTINENT']=='South America' or p['ADMIN']=='France' and -56<c[0]<-50: cv2.fillPoly(M['sa'],[r],255)
        if p['ADMIN']=='United States of America' and c[0]>-130 and 24<c[1]<50: cv2.fillPoly(M['usa'],[r],255)
for k,v in M.items(): cv2.imwrite(f'map/{k}.png',v)
