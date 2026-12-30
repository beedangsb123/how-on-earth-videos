import terrain3d as t, sys
t.setup(); TIF = t.great_lake('superior', 'noaa')  # work folder: keep build output out of git
i=t.build('sup',-92.19,46.05,-84.02,49.2,8,8,exag=48,size=2.0,lake=(183,-87.5,47.9),bed=((150,190,214),(60,74,104)),grid=1100,sat='blue',bright=1.35,smooth=1.6,
  dem_file=(TIF,183),sky='#6f93b8',skyTop='#0d1b33',fov=44,fog=[2.5,7],base=-.13,sunDir=[-1,.55,.35],sun=3.6,ambient=1.3); print(i)
dry=-407*i['unit_per_m']
K=[dict(t=0,pos=[-1.55,1.45,.75],look=[-.08,-.1,.0],water=0.0),dict(t=.2,pos=[-1.42,1.32,.78],look=[-.05,-.1,.0],water=0.0),dict(t=.82,pos=[-.92,1.02,.98],look=[.05,-.14,.0],water=dry),dict(t=1,pos=[-.8,.95,1.0],look=[.08,-.14,.0],water=dry)]
if len(sys.argv)>1: t.render('sup','sup.mp4',K,7)
else: t.render('sup','sup-%d.jpg',K,7,frames=[0,.5,.65,1])
