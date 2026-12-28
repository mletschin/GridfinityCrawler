"""Base_4x4_Screw: the standard 4x4 Gridfinity frame plus four countersunk holes for #4 flat head wood screws.
The holes sit where four squares meet, and the heads finish below the feet of the course pieces."""
from course import *
HEAD_TOP=2.5; HEAD_R=3.1; SHANK_R=1.6; SPOTS=[(x,y) for x in(-P,P) for y in(-P,P)]
def screw_hole():
    cone=(HEAD_R-SHANK_R)/np.tan(np.radians(41))
    return M.cylinder(5,SHANK_R,SHANK_R,48).translate((0,0,-1))+M.cylinder(cone,SHANK_R,HEAD_R,48).translate((0,0,HEAD_TOP-cone))+M.cylinder(4,HEAD_R,HEAD_R,48).translate((0,0,HEAD_TOP-.001))
def base_screw():
    h=screw_hole(); return base(4,4)-M.batch_boolean([h.translate((x,y,0)) for x,y in SPOTS],m3.OpType.Add)
if __name__=='__main__':
    b=base_screw(); assert b.status()==m3.Error.NoError and len(b.decompose())==1
    print('volume mm3',round(b.volume()),'approx g solid',round(b.volume()*1.24e-3,1)); save(b,'Base_4x4_Screw.stl')
