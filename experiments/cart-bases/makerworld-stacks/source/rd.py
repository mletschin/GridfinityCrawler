import zipfile,sys,re,numpy as np
import xml.etree.ElementTree as ET
def load(f):
    z=zipfile.ZipFile(f);N='{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}';Pp='{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}path'
    C={}
    def model(p):
        p=p.lstrip('/')
        if p not in C:C[p]={o.get('id'):o for o in ET.fromstring(z.read(p)).iter(N+'object')}
        return C[p]
    def T(s):
        m=np.eye(4)
        if s:m[:,:3]=np.array(s.split(),float).reshape(4,3)
        return m
    def get(p,i):
        o=model(p)[i];me=o.find(N+'mesh');out=[]
        if me is not None:
            v=np.array([[float(q.get(a)) for a in'xyz'] for q in me.find(N+'vertices')]);t=np.array([[int(q.get(a)) for a in('v1','v2','v3')] for q in me.find(N+'triangles')]);return [(v,t)]
        for c in o.find(N+'components'):
            m=T(c.get('transform'))
            for v,t in get(c.get(Pp) or p,c.get('objectid')):out.append(((np.c_[v,np.ones(len(v))]@m)[:,:3],t))
        return out
    R='3D/3dmodel.model';root=ET.fromstring(z.read(R));A=[]
    for it in root.iter(N+'item'):
        m=T(it.get('transform'))
        for v,t in get(R,it.get('objectid')):A.append((it.get('objectid'),(np.c_[v,np.ones(len(v))]@m)[:,:3],t))
    return A,z
