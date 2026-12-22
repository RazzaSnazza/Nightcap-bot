# Landscape cast, places and frame() for the long bedtime videos
import art;art.W,art.H=1920,1080
from art import *
import cairosvg,io
W,H=1920,1080
from stories import STORIES,TITLE
from voices import clean
TM=json.load(open('long.json')) if os.path.exists('long.json') else None
def eyes(c,xs,y,r,e,t,col=K,ph=0):
    bl=(t+ph)%4.1<.14
    for x in xs:
        if e=='happy':c.new_sub_path();c.arc(x,y+r*.4,r*1.05,math.pi*1.1,math.pi*1.9);line(c,col,max(5,r*.42))
        elif e=='closed' or bl:c.new_sub_path();c.arc(x,y-r*.3,r*1.05,math.pi*.12,math.pi*.88);line(c,col,max(5,r*.42))
        else:ell(c,x,y,r*.8,r);fill(c,col);circ(c,x+r*.28,y-r*.36,r*.3);fill(c,'#FFFFFF')
def smile(c,x,y,w,e):c.move_to(x-w,y);c.curve_to(x-w*.5,y+w*(1.0 if e=='happy' else .7),x+w*.5,y+w*(1.0 if e=='happy' else .7),x+w,y);line(c,K,6)
def shadow(c,w):ell(c,0,2,w,14);fill(c,K,.28)
def pip(c,e,t,v):
    shadow(c,90);c.move_to(60,-40);c.curve_to(140,-10,150,-90,115,-110);line(c,K,20);c.move_to(60,-40);c.curve_to(140,-10,150,-90,115,-110);line(c,'#E79BB0',9)
    ell(c,0,-62,74,66);both(c,'#A99BDD',10);ell(c,0,-46,44,42);fill(c,'#D9D0F5')
    for s in(-1,1):
        ell(c,s*30,-4,24,12);both(c,'#E79BB0',8);circ(c,s*66,-238,46);both(c,'#A99BDD',10);circ(c,s*66,-236,25);fill(c,'#E79BB0')
    ell(c,0,-172,84,70);both(c,'#A99BDD',10);eyes(c,(-32,32),-178,15,e,t,ph=.7);ell(c,0,-150,11,8);fill(c,'#E0607E');smile(c,0,-134,14,e)
    for s in(-1,1):
        circ(c,s*54,-148,13);fill(c,'#E79BB0',.6)
        for d in(-6,6):c.move_to(s*62,-140+d*.4);c.line_to(s*104,-140+d*1.8);line(c,K,4)
    rr(c,-70,-118,140,34,17);both(c,'#F0483E',9);c.save();c.translate(42,-96);c.rotate(-.18+.05*math.sin(t*1.3));rr(c,-14,0,32,74,10);both(c,'#F0483E',9);c.restore()
def olive(c,e,t,v,fly=0):
    if not fly:shadow(c,90)
    f=math.sin(t*7)*fly
    for s in(-1,1):
        c.save();c.translate(s*72,-150);c.rotate(s*(-1.15+.55*f)*fly+s*-.08);ell(c,s*8,62,32,84);both(c,'#8A5A3C',10);c.restore()
    c.move_to(-94,-90);c.curve_to(-104,-250,-90,-290,-78,-300);c.curve_to(-50,-272,50,-272,78,-300);c.curve_to(90,-290,104,-250,94,-90);c.curve_to(84,8,-84,8,-94,-90);c.close_path();both(c,'#B97A4E',11)
    ell(c,0,-82,58,66);fill(c,'#F3D9A8')
    for yy in(-112,-82,-52):
        for xx in(-26,0,26):c.new_sub_path();c.arc(xx,yy,10,.2,math.pi-.2);line(c,'#C99A5E',5)
    for s in(-1,1):circ(c,s*38,-204,40);both(c,'#FFF3CC',9);ell(c,s*28,-2,22,10);both(c,Y,7)
    eyes(c,(-38,38),-204,19,e,t,ph=2.1);poly(c,[(-13,-182),(13,-182),(0,-154)]);both(c,Y,7)
def ember(c,e,t,v):
    shadow(c,120);G='#46C2AE';c.move_to(70,-60);c.curve_to(170,-20,210,-60,190,-120);line(c,K,48);c.move_to(70,-60);c.curve_to(170,-20,210,-60,190,-120);line(c,G,28);poly(c,[(190,-165),(222,-112),(160,-112)]);both(c,Y,8)
    for s in(-1,1):
        c.save();c.translate(s*66,-150);c.rotate(s*.1*math.sin(t*1.5));poly(c,[(0,0),(s*88,-64),(s*76,-6),(s*46,20)]);both(c,'#7A55F2',9);c.restore()
    ell(c,0,-88,92,90);both(c,G,11);ell(c,0,-74,56,64);fill(c,'#FFE9A8')
    for yy in(-100,-74,-48):c.move_to(-40,yy);c.curve_to(-15,yy+9,15,yy+9,40,yy);line(c,'#E9C877',5)
    for s in(-1,1):
        ell(c,s*46,-6,34,17);both(c,G,9);poly(c,[(s*34,-300),(s*62,-352),(s*72,-288)]);both(c,'#FFF3CC',8)
    ell(c,0,-232,102,82);both(c,G,11);ell(c,0,-198,62,38);fill(c,'#7ADBC9');eyes(c,(-42,42),-246,18,e,t,ph=3.2)
    for s in(-1,1):circ(c,s*18,-212,5);fill(c,K);circ(c,s*74,-214,15);fill(c,'#EE8F78',.6)
    smile(c,0,-190,24,e)
BOT={}
def bot(c,e,t,v):
    if e not in BOT:
        s=open('robot.svg').read();i=s.index('<g stroke=');body=s[i:]
        if e!='open':
            body=re.sub(r'<ellipse cx="(334|466)".*?</ellipse>','',body);body=re.sub(r'<circle cx="(344|476)" cy="370".*?</circle>','',body)
            arc='<path d="M%d 392Q%d %d %d 392" fill="none" stroke="#5CF2E3" stroke-width="14" stroke-linecap="round"/>';q=420 if e=='closed' else 350
            j=body.rindex('</svg>');body=body[:j]+''.join(arc%(x-32,x,q,x+32) for x in(334,466))+body[j:]
        BOT[e]=C.ImageSurface.create_from_png(io.BytesIO(cairosvg.svg2png(bytestring=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800">'+body).encode(),output_width=1000,output_height=1000)))
    c.save();c.scale(.72,.72);c.translate(-505,-890);c.set_source_surface(BOT[e]);c.paint();c.restore()
def starry(c,e,t,v):
    glow(c,0,0,300,Y,.6);c.rotate(.06*math.sin(t*1.1));p=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5;r=100 if i%2==0 else 58;p.append((r*math.cos(a),r*math.sin(a)))
    poly(c,p);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(*hx(K));c.set_line_width(44);c.stroke_preserve();c.set_source_rgba(*hx(Y));c.set_line_width(24);c.stroke_preserve();c.fill();eyes(c,(-24,24),-6,12,e,t,ph=1.4);smile(c,0,20,12,e)
def moonf(c,e,t,v):
    glow(c,0,0,420,Y,.25+.4*v);circ(c,0,0,120);both(c,Y,9);circ(c,-72,-52,15);fill(c,'#F2B21F');circ(c,66,60,19);fill(c,'#F2B21F');eyes(c,(-36,36),-10,15,e,t,ph=.3);smile(c,0,28,18,e)
def cloudshape(c):
    for x,y,r in((-150,20,70),(-70,-40,90),(40,-60,105),(140,0,80)):c.new_sub_path();c.arc(x,y,r,0,TAU)
    rr(c,-215,10,430,85,42)
def cloudf(c,e,t,v,face=1):
    cloudshape(c);c.set_source_rgba(*hx(K));c.set_line_width(20);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke();cloudshape(c);fill(c,'#EEF3FF');
    if face:
        eyes(c,(-40,44),0,16,e,t,ph=1.9);smile(c,2,34,17,e)
        for x in(-78,82):circ(c,x,28,16);fill(c,'#F3A6B5',.6)
def boat(c,e,t,v):
    c.rotate(.04*math.sin(t*1.2));c.move_to(0,-40);c.line_to(0,-210);line(c,K,12);poly(c,[(12,-200),(12,-62),(104,-62)]);both(c,'#FFF3CC',9);poly(c,[(-12,-180),(-12,-62),(-76,-62)]);both(c,'#F0483E',9)
    c.move_to(-120,-44);c.line_to(120,-44);c.curve_to(100,20,60,26,0,26);c.curve_to(-60,26,-100,20,-120,-44);c.close_path();both(c,'#8FA9E8',10);circ(c,-96,-62,11);both(c,Y,6);glow(c,-96,-62,80,Y,.6)
def flower(c,e,t,v,col='#F08CB4'):
    c.move_to(0,0);c.curve_to(10,-60,-8,-110,0,-150);line(c,K,16);c.move_to(0,0);c.curve_to(10,-60,-8,-110,0,-150);line(c,'#58B07A',8);ell(c,28,-60,28,11);both(c,'#58B07A',7)
    c.translate(0,-165);o=1-v
    for i in range(7):
        a=(i-3)*(.9*o+.12);c.save();c.rotate(a);ell(c,0,-44,17+4*o,40);both(c,col,3+4*o);c.restore()
    circ(c,0,-6 ,27);both(c,Y,7);eyes(c,(-10,10),-8,6,e,t)
def hog(c,e,t,v):
    shadow(c,110);b=(e=='closed');p=[];R=112
    for i in range(27):
        a=math.pi*(1.0+i/26*1.0) if not b else math.pi*(.95+i/26*1.1);r=R if i%2 else R+26;p.append((r*math.cos(a),r*math.sin(a)*.95-10))
    poly(c,p+[(90,0),(-90,0)]);both(c,'#7B5743',10)
    if b:ell(c,-52,-34,44,32);both(c,'#E8BE93',9);eyes(c,(-58,),-38,9,'closed',t);circ(c,-92,-30,9);fill(c,K)
    else:
        c.move_to(-50,-84);c.curve_to(-120,-70,-150,-44,-164,-28);c.curve_to(-130,-4,-80,0,-40,0);c.close_path();both(c,'#E8BE93',9);circ(c,-162,-30,12);fill(c,K);eyes(c,(-98,),-50,10,e,t)
def puff(c,e,t,v):
    glow(c,0,0,190,'#FFB36B',.5)
    for x,y,r in((-34,8,40),(6,-18,48),(42,10,38)):circ(c,x,y+4*math.sin(t*1.5+x),r);fill(c,'#FFE3C2')
def maraf(c,e,t,v):
    for s in(-1,1):rr(c,s*78-52,440,104,110,24);both(c,'#F0483E',11)
    ex='happy' if e=='happy' else 'smile'
    if e=='closed':
        mara(c,0,0,1,'happy',t)
    else:mara(c,0,0,1,ex,t)
def house(c,e,t,v):lighthouse(c,0,0,1,v,t*.55+.6)
def mist(c,e,t,v):
    for i in range(9):
        x=i*270-1080+45*math.sin(t*.13+i*1.9);ell(c,x,-10-75*(i%3),360,125);fill(c,'#EEF3FF',.34)
def fly(k,y):return 1 if k=='olive' and y<560 else 0
def draw(c,k,name,a,t):
    if a['a']<.01:return
    c.save();yy=a['y'];bob=0
    if k in('cloud','cloudp','starry'):bob=9*math.sin(t*.9+a['x']*.001)
    if k=='boat':bob=7*math.sin(t*1.1+len(name)+ord(name[-1]))
    if k=='moon':bob=3*math.sin(t*.5)
    c.translate(a['x'],yy+bob);c.scale(a['s'],a['s'])
    if k in('pip','ember','olive','hog') :c.scale(1,1+.012*math.sin(t*1.6+ord(name[0])))
    al=a['a']<.99
    if al:c.push_group()
    e,v=a['e'],a['v']
    if k=='pip':pip(c,e,t,v)
    elif k=='olive':olive(c,e,t,v,a.get('fly',0))
    elif k=='ember':ember(c,e,t,v)
    elif k=='bot':bot(c,e,t,v)
    elif k=='starry':starry(c,e,t,v)
    elif k=='moon':moonf(c,e,t,v)
    elif k=='cloud':cloudf(c,e,t,v)
    elif k=='cloudp':cloudf(c,e,t,v,0)
    elif k=='boat':boat(c,e,t,v)
    elif k=='flower':flower(c,e,t,v,'#F08CB4' if name=='fl1' else '#7FB2F0')
    elif k=='hog':hog(c,e,t,v)
    elif k=='puff':puff(c,e,t,v)
    elif k=='mara':maraf(c,e,t,v)
    elif k=='house':house(c,e,t,v)
    elif k=='mist':mist(c,e,t,v)
    if al:c.pop_group_to_source();c.paint_with_alpha(a['a'])
    c.restore()
# places
def hill(c,pts,col):
    c.move_to(0,H);c.line_to(0,pts[0][1])
    for i in range(1,len(pts)):
        x0,y0=pts[i-1];x1,y1=pts[i];m=(x0+x1)/2;c.curve_to(m,y0,m,y1,x1,y1)
    c.line_to(W,H);c.close_path();fill(c,col)
def base(c,top,bot):
    vgrad(c,0,H,top,bot);random.seed(9)
    for _ in range(170):circ(c,random.random()*W,random.random()*760,random.choice((1.6,2,3,3.6)));fill(c,'#B9ACF5',.75)
    for _ in range(9):star(c,random.random()*W,random.random()*420+30,random.choice((12,16,20)))
def tree(c,x,y,s,col):
    for i,(w,h) in enumerate(((150,0),(120,-120),(86,-230))):poly(c,[(x-w*s,y+h*s),(x+w*s,y+h*s),(x,y+(h-210)*s)]);fill(c,col)
    c.rectangle(x-18*s,y,36*s,60*s);fill(c,K)
@lru_cache(None)
def place(n):
    def f(c):
        if n=='bedroom':
            c.rectangle(0,0,W,H);fill(c,'#3B2C8F')
            for x in range(60,W,150):
                for y in range(70,760,150):star(c,x+(75 if (y//150)%2 else 0),y,11,'#5443B0')
            c.rectangle(0,800,W,300);fill(c,'#5A3A6E');c.rectangle(0,800,W,12);fill(c,K)
            rr(c,190,120,420,440,30);both(c,'#17103F',18);random.seed(4)
            for _ in range(30):circ(c,random.uniform(215,585),random.uniform(145,535),random.choice((2,3,4)));fill(c,PALE)
            circ(c,480,235,52);fill(c,Y);c.move_to(400,120);c.line_to(400,560);c.move_to(190,340);c.line_to(610,340);line(c,'#8FA9E8',14);rr(c,160,552,480,34,10);both(c,'#8FA9E8',10)
            rr(c,1330,330,440,30,8);both(c,'#8A5A3C',10)
            for i,(w,h,col) in enumerate(((44,150,'#F0483E'),(36,130,Y),(50,165,'#46C2AE'),(38,140,'#F08CB4'),(46,155,'#8FA9E8'))):rr(c,1370+i*58,330-h,w,h,6);both(c,col,8)
            glow(c,1700,240,330,Y,.45);poly(c,[(1650,240),(1750,240),(1728,160),(1672,160)]);both(c,Y,9);c.move_to(1700,240);c.line_to(1700,328);line(c,K,12)
            ell(c,960,935,900,120);fill(c,'#7A55F2');ell(c,960,935,780,92);fill(c,'#8E6BFA')
        elif n=='sea':base(c,'#1C144C','#4A37A6')
        elif n=='meadow':
            base(c,'#1C144C','#4A37A6');hill(c,[(0,760),(500,650),(1100,760),(1920,620)],'#2E3F86');hill(c,[(0,850),(700,800),(1300,860),(1920,790)],'#2C5A6E');hill(c,[(0,900),(960,870),(1920,900)],'#1F4458');random.seed(2)
            for _ in range(130):
                x,y=random.random()*W,random.uniform(900,1070);c.move_to(x,y);c.line_to(x+random.uniform(-9,9),y-random.uniform(18,44));line(c,'#3B7A7A',5)
        elif n=='snow':
            base(c,'#231A5E','#6A5CC9');hill(c,[(0,640),(420,500),(1000,680),(1500,520),(1920,640)],'#8C85DB')
            for x,y,s in((150,740,.8),(1720,730,.95),(1840,790,.7),(300,770,.6)):tree(c,x,y,s,'#3C4A9A')
            hill(c,[(0,800),(960,760),(1920,810)],'#C3CBF5');hill(c,[(0,880),(960,850),(1920,880)],'#E4EAFF')
        elif n=='forest':
            base(c,'#1A1448','#3D3192')
            for x in range(-40,1960,190):tree(c,x+(x*7)%60,800,1.35+(x%3)*.12,'#2A2F74')
            hill(c,[(0,860),(960,820),(1920,870)],'#1F4458');rr(c,1640,-40,150,1000,30);both(c,'#5B3A2E',14);c.move_to(1700,600);c.curve_to(1560,580,1380,610,1190,590);line(c,K,48);c.move_to(1700,600);c.curve_to(1560,580,1380,610,1190,590);line(c,'#5B3A2E',26)
            for x,y in((1230,560),(1290,625),(1180,606)):ell(c,x,y,34,17);both(c,'#3B7A7A',7)
            hill(c,[(0,870),(960,850),(1920,880)],'#173546')
        elif n=='hills':
            base(c,'#241A60','#7A5AA8');hill(c,[(0,820),(420,640),(900,820),(1400,650),(1920,800)],'#4C5FA8');hill(c,[(0,880),(640,760),(1200,890),(1920,770)],'#3F7A86');hill(c,[(0,980),(960,900),(1920,980)],'#2C5A6E')
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);f(C.Context(s));return s
GL=2.0
def state(i,t):
    title,bg,start,L=STORIES[i];rows=TM[i]['rows'];S={k:dict(v) for k,v in start.items()}
    for (r0,_),(w,g,ch) in zip(rows,L):
        if t<r0:break
        for n,d in ch.items():
            for k,v in d.items():
                if isinstance(v,str):S[n][k]=v
                else:
                    dur=max(GL,min(5.5,abs(v-S[n][k])/170)) if k in'xy' else 2.0
                    if k in'xy' and 'fly' not in S[n] and S[n]['k']=='olive':S[n]['fly']=0
                    u=ease((t-r0)/dur)
                    if S[n]['k']=='olive' and k in 'xy' and abs(v-S[n][k])>60 and u<1:S[n]['fly']=1
                    S[n][k]=S[n][k]+(v-S[n][k])*u
    for n,a in S.items():
        if a['k']=='olive' and STORIES[i][1]=='meadow' and a['y']<700:a['fly']=1
    return S
WHO={'star':'starry','wisp':'cloud'}
def talk(i,S,t):
    for w,a,b in TM[i].get('who',[]):
        if a<=t<b:
            for q in S.values():
                if q['k']==WHO.get(w,w):q['y']-=9*abs(math.sin((t-a)*5.5))*min(1,(t-a)*5,(b-t)*5)
ORD=('moon','cloudp','house','boat','starry','mara','flower','hog','puff')
def frame(c,t):
    i=max(j for j in range(len(TM)) if TM[j]['start']<=t or j==0);st=TM[i];title,bg,_,L=STORIES[i];S=state(i,t);talk(i,S,t)
    c.set_source_surface(place(bg));c.paint();it=list(S.items())
    if bg=='sea':
        for n,a in it:
            if a['k']=='moon':
                draw(c,'moon',n,a,t);m=a
        sea(c,t,560,.6)
        v=max(0,m['v']-.2)
        for k in range(12):
            yy=640+k*34;w=(60+k*16)*(1+.12*math.sin(t*1.3+k));rr(c,m['x']+30*math.sin(t*.7+k)-w/2+k*14,yy,w,9,4);fill(c,PALE,v*.55)
        for n,a in it:
            if a['k'] in('house','boat'):draw(c,a['k'],n,a,t)
        hill(c,[(0,1100),(500,1010),(960,955),(1920,1000)],'#17103F')
        for n,a in it:
            if a['k']=='mara':draw(c,'mara',n,a,t)
    elif bg=='hills':
        for n,a in it:
            if a['k']!='mist':draw(c,a['k'],n,a,t)
        for n,a in it:
            if a['k']=='mist':draw(c,'mist',n,a,t)
    else:
        for n,a in sorted(it,key=lambda q:(q[1]['k']!='moon',q[1]['k']=='starry' or q[1]['k']=='puff')):draw(c,a['k'],n,a,t)
        if bg=='snow':
            for k in range(70):
                x=(k*277+30*math.sin(t*.4+k))%W;y=(k*173+t*(26+k%5*7))%(H+20);circ(c,x,y,3+k%4);fill(c,'#FFFFFF',.85)
        if bg=='meadow':
            for k in range(9):
                x=200+k*190+60*math.sin(t*.35+k*2);y=800+60*math.sin(t*.5+k);glow(c,x,y,36,'#E8F59A',.5+.5*math.sin(t*1.2+k*1.7))
    dim=.30*cl((t-60)/(TM[-1]['end']-120))
    if i==len(STORIES)-1:dim+=.2*cl((t-st['rows'][-6][0])/20)
    c.rectangle(0,0,W,H);fill(c,'#0B0726',dim)
    if st['title']:
        a0,b0=st['title'];al=ease((t-st['start']-.2)/.8)*(1-ease((t-b0-1.0)/.9))
        if al>0:
            c.rectangle(0,0,W,H);fill(c,'#17103F',al);
            if al>.02:
                for x,y,r in((560,400,20),(1390,380,26),(500,690,16),(1440,680,18)):star(c,x,y,r*(1+.15*math.sin(t*1.5+x)),PALE,al)
                txt(c,title,960,575,120,Y,out=0,a=al)
    elif i==0 and t<3:
        pass
    for (r0,r1),(w,g,ch) in zip(st['rows'],L):
        if r0<=t<r1+.7:
            w=clean(w);al=ease((t-r0)/.3)*(1-ease((t-r1-.35)/.35));ws=w.split();ls=[w]
            if len(w)>50:
                j=min(range(1,len(ws)),key=lambda j:abs(len(' '.join(ws[:j]))-len(' '.join(ws[j:]))));ls=[' '.join(ws[:j]),' '.join(ws[j:])]
            for k,l in enumerate(ls):txt(c,l,960,1034-(len(ls)-1-k)*62,52,'#FFFFFF','BalooV700',13,al)
    f=max(0,1-ease(t/1.0),1-ease((t-st['start'])/.7) if i else 0,ease((t-st['end']+.1)/.9) if i<len(TM)-1 else 0)
    if t>TM[-1]['end']-1:f=max(f,ease((t-TM[-1]['end']+1)/6))
    if f>0:c.rectangle(0,0,W,H);fill(c,'#0E0929',f)
