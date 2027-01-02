"""All six main tray pieces in one stack. Bottom one upright, the rest upside down, loose scrap lattice where a wider piece follows."""
import sys;sys.path[:0]=['/tmp/w/mws','/home/user/gridfinitycrawler/source']
sys.argv=['x','Main_Tray_1_of_2']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):exec(open('/tmp/w/mws/st.py').read().split("sel=sys.argv[1]")[0])
CS=m3.CrossSection;full=fx(T[0]);D=38.
def sil(m):                       # outline without the openings
    c=m.project();return CS(max(c.to_polygons(),key=lambda p:abs(np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1))))[None][0:1] if 0 else [max(c.to_polygons(),key=lambda p:abs(np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1))))])
def scrap(part,h):
    s=(full^M.cube((999,h,9)).translate((-1,-1,-1)))-sil(part).offset(.5,m3.JoinType.Miter,2).extrude(9).translate((0,0,-1))
    return [q for q in s.decompose() if q.volume()>60]
mv=lambda m:m.translate((D,0,0))
RF,LF,MB,LB,RB=mv(fx(T[2])),fx(T[1]),fy(T[3]),mv(fy(T[4])),fy(T[5])
L=[[n(T[0])],[MB]+scrap(MB,224),[RF]+scrap(RF,224),[LF]+scrap(LF,182),[LB]+scrap(LB,182),[RB]]
Z=[[b.translate((0,0,k*(4+G))) for b in l] for k,l in enumerate(L)];q=[b for l in Z for b in l];H=6*(4+G)-G
post=M.cylinder(H,6,6,64).translate((147,119,0));assert max((M.cylinder(H,8,8,32).translate((147,119,0))^b).volume() for b in q)<1e-6
m=M.batch_boolean(q+[post],A);b=m.bounding_box();save(m,out+'Main_Tray_All_6.stl');print(np.round(b[3:],1),'bodies',len(m.decompose()),'expected',len(q)+1,'scrap g',round(sum(x.volume() for l in Z for x in l[1:])*1.27e-3,1),'per level',[len(l)-1 for l in Z],'g',round(m.volume()*1.27e-3))
print('touching',max((q[i]^q[j]).volume() for i in range(len(q)) for j in range(i)))
for k in range(1,6):
    z0=k*(4+G);R=Counter();u_=M.batch_boolean(Z[k],A);d=M.batch_boolean(Z[k-1],A)
    for j in range(20):
        z=z0+.1+.2*j;pv=d.slice(z0-G-.02) if j==0 else u_.slice(z-.2)
        for c in ((u_.slice(z)-pv.offset(.24)).offset(-.02).offset(.02)).decompose():
            bb=c.bounds();s=sorted((bb[2]-bb[0],bb[3]-bb[1]))
            if c.area()>.3:R[(round(.2*j,1),round(s[1]),round(s[0],1))]+=1
    print(k+1,dict(R))
