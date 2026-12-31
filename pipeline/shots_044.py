# 044: camera moves for the two terrain3d shots (run example_terrain_044.py first to build sup/; sup2 = same scene with the rift line painted on color.jpg)
import sys; sys.path.insert(0,'/home/claude/how-on-earth-videos/pipeline')
import terrain3d as t
u=0.000156613392701052; dry=-407*u
# A: hook - camera low over the west end looking down the whole lake, already falling at frame 0
A=[dict(t=0,pos=[-1.02,.62,.30],look=[-.10,-.10,-.02],water=-.004),dict(t=.55,pos=[-.93,.66,.36],look=[-.06,-.12,-.02],water=dry*.55),dict(t=1,pos=[-.80,.70,.42],look=[-.02,-.13,-.02],water=dry*1.0)]
# B: dry basin fly-through, along the rift axis
B=[dict(t=0,pos=[-1.0,.62,.36],look=[-.05,-.10,-.02],water=dry*1.3),dict(t=1,pos=[-.55,.50,.44],look=[.10,-.10,-.02],water=dry*1.3)]
w=sys.argv[1]; K=dict(A=A,B=B)[w]
if sys.argv[2]=='s': t.render(sys.argv[3] if len(sys.argv)>3 else 'sup',w+'-%d.jpg',K,8,frames=[0,.3,.6,1])
else: t.render(sys.argv[3] if len(sys.argv)>3 else 'sup',(sys.argv[4] if len(sys.argv)>4 else w)+'.mp4',K,float(sys.argv[2]))
