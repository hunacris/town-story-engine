import json,os
B=[]
def P(who,set_,face,pose=None,size="close",az=0,h="chest",xy=(0,0,0),do=(),**k):
    d=[dict(who=who,do="face",at=0,face=face)]
    if pose: d.append(dict(who=who,do="pose",at=0.05,pose=pose,face=face,keep=True))
    B.append(dict(text="photo "+who+" x x",set=set_,place={who:list(xy)},do=d+list(do),shots=[dict(at=0,on=who,size=size,az=az,height=h)],life=[0,0],**k))
arm={"larm.swing":120,"larm.raise":20}
for f,a in (("wink_bad1",0),("wink_bad2",5),("pain",-4),("wink_bad3",3),("sleep",0),("wink",0)): P("finn","bedroom",f,None,az=a)          #0-5
for f,p,a in (("smug","flex_r",10),("grin","flex_l",-10),("joy","both_arms_up",0),("smug","hips",20),("pain","flex_r",-15),("wink","flex_l",12)): P("mayor_plum","driveway",f,p,"medium",a) #6-11
for a,x in ((14,3.4),(-10,-3.6),(24,2.6),(-22,-3.0),(5,3.9)):                                                                                     #12-16
    P("finn","park","scream","both_arms_up" if a%2 else None,"wide",a,xy=(0,1,0),turkeys=[dict(id="t",at=[x*.9,0.2,25 if x>0 else -25],scale=1.2)])
P("sunny","playground","joy","ta-da","close",6,look="day"); P("elena","driveway","happy","wave","close",-6); P("finn","park","grin","hips","close",5)   #17-19
P("rocco","school_hall","evil","hips","close",5)                                                                                                  #20
json.dump(dict(cast={n:n for n in ("finn","mayor_plum","sunny","elena","rocco")},beats=B),open(os.path.dirname(os.path.abspath(__file__))+"/plan.json","w"))
