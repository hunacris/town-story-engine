import json
B=[]
def b(set_,place,do,shot,**k): B.append(dict(text="photo x x x",set=set_,place=place,do=do,shots=[dict(at=0,move="hold",**shot)],life=[0,0],**k))
D=lambda w,v,at=0,**k:dict(who=w,do=v,at=at,**k)
cape=D("me","wear",item="cape")

b("bedroom",{"me":[-.6,1,-62]},[D("me","worm",pre=True),D("me","face",face="joy"),cape],dict(on="prop:zone",size="medium",height="chest",az=0,world_az=True),frames=[dict(name="zone",pos=[-.6,1,0],size=[9.6,1,4.2])])
b("park",{"mayor":[1.3,.4,115]},[D("mayor","pose",0,pre=True,pose="hold_forward",keep=True),D("mayor","face",face="pain")],dict(on=["mayor","prop:d"],size="medium",az=0,height="chest",world_az=True),props=[dict(prop="pull_door",name="d",pos=[-1.9,-1.0,0],yaw=-40)])
b("classroom",{"vince":[1.1,-1,60],"teacher":[-1.1,-1,-60]},[D("vince","hug",.2,to="teacher",face="love"),D("teacher","face",.3,face="shock")],dict(on=["vince","teacher"],size="medium",az=0,world_az=True))
b("bedroom",{"me":[1.8,0,40]},[D("me","face",face="love"),D("me","pose",0,pre=True,pose={"rarm.swing":85,"rarm.raise":-5},keep=True)],dict(on=["me","prop:mop"],size="medium",az=0,world_az=True),props=[dict(prop="mop",name="mop",pos=[-1.8,0,0],yaw=-20)])
b("bedroom",{"me":[0,0,0]},[cape,D("me","pose",0,pre=True,pose="flex_r",face="smug",keep=True)],dict(on="me",size="medium",az=5,height="ground"))
b("classroom",{"teacher":[0,-3,0]},[D("teacher","wave",.05,face="happy")],dict(on="teacher",size="medium",az=0))
json.dump(dict(cast=dict(me="finn",mayor="mayor_plum",teacher="joy",vince="vince",ghost="finn_soul",usher="principal_stone"),beats=B),open("bounce/clips/cc_shoot/plan.json","w"))
open("bounce/clips/cc_shoot/script.txt","w").write(" ".join(x["text"] for x in B))
