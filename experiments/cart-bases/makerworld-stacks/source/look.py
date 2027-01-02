import sys;sys.path.insert(0,'/tmp/w/mws')
from rd import load
import numpy as np,manifold3d as m3
def P(f):
    A,z=load(f);O=[];neg=[]
    for i,v,t in A:
        m=m3.Manifold(m3.Mesh(v.astype('f4'),t.astype('u4')));(neg if len(t)<20 else O).append(m)
    r=[]
    for m in O:
        for n in neg:m=m-n
        b=m.bounding_box();r.append(m.translate((-b[0],-b[1],-b[2])))
    return r
if __name__=='__main__':
    for f in('/tmp/w/mw/top/US_General_4_drawer_top.3mf','/tmp/w/mw/full/US_General_4_drawer_full.3mf'):
        for k,m in enumerate(P(f)):
            b=m.bounding_box();o=[]
            for nm,ln in(('front',((b[3],.3),(0,.35))),('back',((b[3],.3),(0,b[4]-.65))),('left',((.3,b[4]),(.35,0))),('right',((.3,b[4]),(b[3]-.65,0)))):
                c=m.slice(3.9)^m3.CrossSection.square(ln[0]).translate(ln[1]);ax=0 if nm in('front','back') else 1;s=sorted((round(p[:,ax].min(),1),round(p[:,ax].max(),1)) for p in c.to_polygons());o.append((nm,'solid' if len(s)<2 else s[:5]))
            y=(m.slice(.1)^m3.CrossSection.square((b[3],.2)).translate((0,b[4]/2))).to_polygons();
            print(k,np.round(b[3:],1),round(m.volume()/1e3,1),*o,'rib x',sorted(round((p[:,0].min()+p[:,0].max())/2,1) for p in y),sep='\n   ')
