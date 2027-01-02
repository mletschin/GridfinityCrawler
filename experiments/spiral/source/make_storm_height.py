import sys,trimesh,numpy as np
from scipy.interpolate import griddata
from scipy.ndimage import gaussian_filter
m=trimesh.load(sys.argv[1],file_type='stl');b=m.bounds;k=m.vertices[:,2]>b[0][2]+.3;v=m.vertices[k]
n=336;g=(np.arange(n)+.5)/n;X,Y=np.meshgrid(b[0][0]+g*(b[1][0]-b[0][0]),b[0][1]+g*(b[1][1]-b[0][1]),indexing='ij')
H=griddata(v[:,:2],v[:,2]-b[0][2],(X,Y),method='linear');H=np.where(np.isnan(H),np.nanmin(H),H)*167.5/97.5
q=np.percentile(H,[3,99.5]);H=np.clip((H-q[0])/(q[1]-q[0]),0,1);B=gaussian_filter(H,4.5);L=gaussian_filter(H,24);S=gaussian_filter((B-L)**2,24)**.5
D=(B-L)/(S+.05);r_=np.hypot(X-X.mean(),Y-Y.mean())/(X.max()-X.min())*167.5   # banding, evened out so the faint outer arms show as well
H=np.clip(.42*L/L.max()+.58*np.clip(.42+.36*D,0,1),0,1);H=(H-H.min())/(H.max()-H.min())
c=slice(n//3,2*n//3);G=gaussian_filter(H,3);r=[(G[i,j]-G[i-8:i+9:8,j-8:j+9:8].mean(),i,j) for i in range(n//3,2*n//3) for j in range(n//3,2*n//3)];s=min(r)
np.savez_compressed('storm_height.npz',h=(H*255).round().astype('u1'))

