# TEMPLATE for a one-minute vertical video with the regular cast. Rewrite SHOTS and scene() for each story.
import cast,art,os
art.W,art.H=1080,1920
from art import *
W,H=1080,1920
END=cues[-1][2]+1.0;DUR=END+5.2
TITLE=['Pip and the','Lost Star']
SHOTS=[('field',0,END*.5),('sky',END*.5,END)]   # name, start, end: set these from cues.json, one shot every 4 to 8 seconds
SPEAK=json.load(open('who.json')) if os.path.exists('who.json') else []
def who(c,k,x,y,s=1,e='open',v=0,fly=0,t=0):   # a character bobs while it speaks
    for w,a,b in SPEAK:
        if a<=t<b and cast.WHO.get(w,w)==k:y-=12*abs(math.sin((t-a)*5.5))*min(1,(t-a)*5,(b-t)*5)
    cast.draw(c,k,k,dict(k=k,x=x,y=y,s=s,a=1,e=e,v=v,fly=fly),t)
@lru_cache(None)
def back(n):
    def f(c):
        vgrad(c,0,H,'#1C144C','#4A37A6');random.seed(len(n))
        for _ in range(150):circ(c,random.random()*W,random.random()*1100,random.choice((2,3,4)));fill(c,'#B9ACF5',.7)
        if n=='field':
            for y,col in((980,'#2E3F86'),(1100,'#2C5A6E'),(1230,'#1F4458')):
                c.move_to(0,H);c.line_to(0,y);c.curve_to(300,y-90,700,y+70,W,y-40);c.line_to(W,H);c.close_path();fill(c,col)
    return surf(f)
def scene(c,n,t,u):   # u runs 0 to 1 through the shot
    c.set_source_surface(back(n));c.paint()
    if n=='field':
        who(c,'pip',330,1230,1.35,'open',t=t);who(c,'starry',760,-100+1150*ease(u*2.5),1.0,'open',t=t)
    else:
        who(c,'moon',780,330,1.1,'closed',.5,t=t);who(c,'olive',420,1050-250*ease(u),1.5,'happy',fly=1,t=t);who(c,'starry',430,470-200*ease(u),.9,'happy',t=t)
def frame(c,t):
    c.save()
    if t<END:
        n,a,b=next(s for s in SHOTS if t<s[2]);scene(c,n,t,(t-a)/(b-a));c.restore();f=1-ease((t-a)/.3) if a else 0
        if t<3.4:
            for k,l in enumerate(TITLE):txt(c,l,540,235+k*104,108,Y,out=22,a=cl((3.4-t)/.3))
        caption(c,t)
    else:
        a=END;c.set_source_surface(back('end'));c.paint();e=ease((t-a)/.7);c.translate(540,720+60*(1-e));circ(c,0,0,330);fill(c,Y);c.translate(-411,-408+5*math.sin(t*1.8));c.scale(1.03,1.03);c.set_source_surface(getrobot());c.paint();c.restore()
        txt(c,'Sleep tight.',540,1230,120,a=ease((t-a-.5)/.5),out=0);txt(c,'See you next story time',540,1330,62,Y,'BalooV700',0,ease((t-a-1.2)/.5));f=1-ease((t-a)/.3)
        if t>DUR-.7:f=ease((t-DUR+.7)/.6)
    if f>0:c.rectangle(0,0,W,H);fill(c,'#120C33',f)
S=SHOTS+[('end',END,DUR)]
