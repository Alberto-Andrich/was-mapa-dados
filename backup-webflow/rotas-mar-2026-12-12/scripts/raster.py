import json, numpy as np, rasterio.features as rf
from rasterio.transform import from_origin
from shapely.geometry import shape
RES=0.02; W=int(360/RES); H=int(180/RES)
T=from_origin(-180,90,RES,RES)
def load(f): return [shape(ft['geometry']) for ft in json.load(open('/home/claude/ne/'+f))['features'] if ft['geometry']]
land=load('ne_10m_land.geojson')+load('ne_10m_minor_islands.geojson')
shel=load('ne_10m_antarctic_ice_shelves_polys.geojson')
lakes=load('ne_10m_lakes.geojson')
m=rf.rasterize([(g,1) for g in land],out_shape=(H,W),transform=T,dtype='uint8',all_touched=False)
s=rf.rasterize([(g,1) for g in shel],out_shape=(H,W),transform=T,dtype='uint8')
lk=rf.rasterize([(g,1) for g in lakes],out_shape=(H,W),transform=T,dtype='uint8')
# 1 land, 2 shelf (counts as land for ships), lakes inside land -> 3 (water but not ocean)
M=m.copy(); M[(s==1)&(m==0)]=2; M[(lk==1)&(m==1)]=3
np.save('/home/claude/work/mask002.npy',M)
print(M.shape, np.bincount(M.ravel()))
