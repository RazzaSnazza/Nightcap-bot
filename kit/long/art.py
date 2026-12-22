import cairocffi as C,math,random,json,re
from functools import lru_cache
import cairosvg,io
W,H=1080,1920;TAU=math.tau
def hx(h,a=1):return tuple(int(h[i:i+2],16)/255 for i in(1,3,5))+(a,)
NIGHT,NIGHT2='#2A1F6B','#17103F';K='#17103F';Y='#FFC83D';PALE='#FFF3CC';CY='#5CF2E3'
def cl(x,a=0,b=1):return max(a,min(b,x))
def ease(x):x=cl(x);return x*x*(3-2*x)
def pulse(t,ts,d=.38):
    v=0
    for a in ts:
        u=t-a
        if 0<=u<d+.25:v=max(v,cl(u/.06)*cl((d+.25-u)/.25))
    return v
import os
cues=json.load(open('cues.json')) if os.path.exists('cues.json') else [];END=67.4;DUR=72.6
def fill(c,col,a=1):c.set_source_rgba(*hx(col,a));c.fill()
def both(c,col,lw=10):
    c.set_source_rgba(*hx(col));c.fill_preserve();c.set_source_rgba(*hx(K));c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def line(c,col,lw,a=1):
    c.set_source_rgba(*hx(col,a));c.set_line_width(lw);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
def circ(c,x,y,r):c.new_sub_path();c.arc(x,y,r,0,TAU)
def ell(c,x,y,rx,ry):c.save();c.translate(x,y);c.scale(rx,ry);c.new_sub_path();c.arc(0,0,1,0,TAU);c.restore()
def poly(c,p):
    c.move_to(*p[0])
    for q in p[1:]:c.line_to(*q)
    c.close_path()
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def glow(c,x,y,r,col,a):
    if a<=0.01:return
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*hx(col,a));g.add_color_stop_rgba(.35,*hx(col,a*.35));g.add_color_stop_rgba(1,*hx(col,0));c.set_source(g);circ(c,x,y,r);c.fill()
def star(c,x,y,r,col=PALE,a=1):
    q=r*.29;c.move_to(x,y-r)
    for dx,dy in((q,r-q),(r-q,q),(q-r,q),(-q,r-q),(-q,q-r),(q-r,-q),(r-q,-q)):c.rel_line_to(dx,dy)
    c.close_path();fill(c,col,a)
def surf(fn):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s);fn(c);return s
def vgrad(c,y0,y1,a,b):
    g=C.LinearGradient(0,y0,0,y1);g.add_color_stop_rgb(0,*hx(a)[:3]);g.add_color_stop_rgb(1,*hx(b)[:3]);c.set_source(g);c.rectangle(0,y0,W,y1-y0);c.fill()
@lru_cache(None)
def sky(dawn=0,hor=1010):
    def f(c):
        if dawn:vgrad(c,0,hor,'#3A2C86','#FF9E6B')
        else:vgrad(c,0,hor,'#1C144C','#3B2C8F')
        random.seed(5)
        for _ in range(130):circ(c,random.random()*W,random.random()*(hor-60),random.choice((2,2,3,4)));fill(c,'#8E7DE0',.35 if dawn else 1)
        c.rectangle(0,hor,W,H-hor);fill(c,'#5A3F8F' if dawn else '#20164F')
    return surf(f)
def sea(c,t,hor,amp=1,dawn=0,lo=0):
    cols=('#7A4F96','#643F88','#4C2F78','#38225F') if dawn else('#2C2170','#251B60','#1D1450','#160F3F')
    for i,col in enumerate(cols):
        if i<lo:continue
        y=hor+40+i*150+i*i*22;a=(9+i*7)*amp
        c.move_to(0,H);c.line_to(0,y)
        for x in range(0,W+30,30):c.line_to(x,y+a*math.sin(x/(95+i*45)+t*(1.1-.15*i)+i*2)+a*.4*math.sin(x/47-t*.9))
        c.line_to(W,H);c.close_path();fill(c,col)
def moon(c,x,y,r):
    circ(c,x,y,r);fill(c,Y);circ(c,x-r*.35,y-r*.2,r*.16);fill(c,'#F2B21F');circ(c,x+r*.3,y+r*.35,r*.12);fill(c,'#F2B21F')
def farlight(c,t,x,y,v,s=1,tower=1,col=PALE):
    if tower:poly(c,[(x-7*s,y),(x+7*s,y),(x+11*s,y+58*s),(x-11*s,y+58*s)]);fill(c,'#17103F')
    if v>0:
        glow(c,x,y,330*s,Y,.75*v);glow(c,x,y,90*s,'#FFFFFF',v);star(c,x,y,58*s*(.6+.4*v),'#FFFFFF',v)
        for k in range(7):
            yy=y+(75+k*34)*s;w=(46-k*4)*s;c.rectangle(x-w/2+8*math.sin(t*3+k),yy,w,7*s);fill(c,Y,v*.6*(1-k/8))
def lighthouse(c,x,y,s,v,ang):
    c.save();c.translate(x,y);c.scale(s,s)
    if v>0:
        for d in(0,math.pi):
            L=1500;wd=.085;k=math.cos(ang+d);c.save();c.translate(0,-640);c.rotate(-.06 if k>0 else .06)
            g=C.LinearGradient(0,0,L*k,0) if abs(k)>.02 else None
            if g:
                g.add_color_stop_rgba(0,*hx(PALE,.75*v*abs(k)**.5));g.add_color_stop_rgba(1,*hx(Y,0));c.set_source(g)
                poly(c,[(0,-14),(L*k,-L*wd-60),(L*k,L*wd+60),(0,14)]);c.fill()
            c.restore()
    c.move_to(-330,190);c.curve_to(-280,20,-170,-30,-90,-26);c.line_to(110,-26);c.curve_to(220,0,300,60,360,190);c.close_path();both(c,'#4A3B9C',12)
    P=lambda q:(105-45*q,-20-540*q)
    for i in range(5):
        a,ya=P(i/5);b,yb=P((i+1)/5);poly(c,[(-a,ya),(a,ya),(b,yb),(-b,yb)]);fill(c,'#F0483E' if i%2 else '#EEF3FF')
    poly(c,[(-105,-20),(105,-20),(60,-560),(-60,-560)]);line(c,K,12)
    rr(c,-26,-110,52,90,24);both(c,'#7A55F2')
    for yy in(-250,-410):rr(c,-15,yy,30,42,13);both(c,Y,8)
    rr(c,-86,-588,172,34,10);both(c,'#8FA9E8')
    c.rectangle(-46,-690,92,102);both(c,Y if v>.3 else '#6B5A9E')
    c.move_to(0,-690);c.line_to(0,-588);line(c,K,7)
    c.move_to(-68,-690);c.curve_to(-50,-770,50,-770,68,-690);c.close_path();both(c,'#F0483E');circ(c,0,-762,13);both(c,Y,8)
    glow(c,0,-640,260,Y,.6*v);c.restore()
def mara(c,x,y,s,expr='calm',t=0,old=0,look=0,hand=None):
    c.save();c.translate(x,y);c.scale(s,s);hair='#C9CBE6' if old else '#B5432F';skin='#F2B88C'
    if not old:circ(c,40,-262,62);both(c,hair,11)
    c.move_to(-160,-110);c.curve_to(-190,-300,190,-300,160,-110)
    c.curve_to(175,-10,150,40,120,70);c.line_to(-120,70);c.curve_to(-150,40,-175,-10,-160,-110);c.close_path();both(c,hair,11)
    c.move_to(-230,460);c.curve_to(-235,200,-150,110,-60,96);c.line_to(60,96);c.curve_to(150,110,235,200,230,460);c.close_path();both(c,'#3FA7D6' if old else Y,12)
    c.move_to(-88,100);c.curve_to(-60,170,60,170,88,100);c.curve_to(60,70,-60,70,-88,100);c.close_path();both(c,'#2D7FA8' if old else '#E5A81F',10)
    c.move_to(0,152);c.line_to(0,460);line(c,K,8)
    for yy in(215,300,385):circ(c,26,yy,11);both(c,PALE,6)
    c.move_to(-126,-90);c.curve_to(-126,40,-70,112,0,112);c.curve_to(70,112,126,40,126,-90);c.curve_to(110,-190,-110,-190,-126,-90);c.close_path();both(c,skin,11)
    c.move_to(-140,-60);c.curve_to(-120,-150,-40,-150,60,-178);c.curve_to(110,-150,130,-110,140,-60);c.curve_to(190,-250,20,-275,-60,-240);c.curve_to(-150,-215,-160,-130,-140,-60);c.close_path();both(c,hair,10)
    bl=.12 if (t%3.3)<.12 and expr!='scared' else 1;e={'scared':1.35}.get(expr,1)
    for sx in(-52,52):
        if expr=='happy':
            c.new_sub_path();c.arc(sx+look*6,-24,22,math.pi*1.12,math.pi*1.88);line(c,K,10)
        elif expr=='scared':
            ell(c,sx,-32,27,34);both(c,'#FFFFFF',8);circ(c,sx+look*8,-30,11);fill(c,K)
        else:ell(c,sx+look*10,-30,14*e,20*bl*e);fill(c,K);circ(c,sx+look*10+5,-37,5*bl);fill(c,'#FFFFFF')
        circ(c,sx*1.5,18,20);fill(c,'#EE8F78',.55)
        b=-88 if expr=='scared' else -72;c.move_to(sx-22,b+(6 if sx<0 else 0));c.line_to(sx+22,b+(0 if sx<0 else 6));line(c,'#8E90B8' if old else '#7E2B1E',9)
    if old:
        for sx in(-52,52):circ(c,sx,-28,40);line(c,K,8)
        c.move_to(-12,-30);c.line_to(12,-30);line(c,K,8)
        for sx in(-1,1):c.move_to(sx*92,-2);c.line_to(sx*106,8);line(c,'#C98A62',6)
    c.move_to(-4,6);c.curve_to(10,10,10,20,-4,20);line(c,'#C98A62',7)
    if expr=='scared':ell(c,0,58,15,20);both(c,'#7E2B1E',7)
    elif expr=='happy':c.move_to(-36,42);c.curve_to(-26,88,26,88,36,42);c.close_path();both(c,'#7E2B1E',8)
    else:
        d={'calm':10,'smile':26}.get(expr,10);c.move_to(-28,50);c.curve_to(-12,50+d,12,50+d,28,50);line(c,K,9)
    if hand:
        hx_,hy=hand;c.move_to(165,300);c.curve_to(230,330,hx_-60,hy+90,hx_,hy);c.set_line_cap(C.LINE_CAP_ROUND)
        c.set_source_rgba(*hx(K));c.set_line_width(96);c.stroke_preserve();c.set_source_rgba(*hx('#3FA7D6' if old else Y));c.set_line_width(74);c.stroke();circ(c,hx_,hy,38);both(c,skin,10)
    c.restore()
def lamp(c,x,y,s,v):
    c.save();c.translate(x,y);c.scale(s,s);glow(c,0,0,760,Y,.85*v)
    c.rectangle(-46,150,92,700);both(c,'#6B5A9E',12);rr(c,-120,140,240,44,14);both(c,'#8FA9E8',12)
    c.move_to(-90,140);c.curve_to(-150,40,-150,-60,-90,-150);c.line_to(90,-150);c.curve_to(150,-60,150,40,90,140);c.close_path();both(c,'#FFE9A8' if v>.35 else '#7C6BB5',12)
    for k in(-95,-50,0,50,95):
        w=128-abs(k)*.27;c.move_to(-w,k);c.line_to(w,k);line(c,K,7,.55)
    circ(c,0,0,34);fill(c,'#FFFFFF' if v>.35 else '#4A3B9C');rr(c,-104,-190,208,44,14);both(c,'#8FA9E8',12)
    glow(c,0,0,300,'#FFFFFF',.8*v);c.restore()
def lever(c,x,y,s,q):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(-.5+q*.55);c.move_to(0,0);c.line_to(0,-130);line(c,K,34);c.move_to(0,0);c.line_to(0,-130);line(c,'#CDBDFF',16);circ(c,0,-136,30);both(c,'#F0483E',9);c.restore();rr(c,x-62,y-22,124,44,14);both(c,'#8FA9E8',11)
def room(c,t,far,v,expr,dawn=0,look=.7,old=0,q=0,s=1.0,mx=390,sm=1.12):
    c.set_source_surface(sky(1 if dawn>.5 else 0,860));c.paint()
    if 0<dawn<.999 and dawn<=.5 or .5<dawn<1:
        c.set_source_surface(sky(0,860));c.paint();c.set_source_surface(sky(1,860));c.paint_with_alpha(dawn)
    sea(c,t,860,.6,dawn>.6);farlight(c,t,610,820,far,.95)
    c.rectangle(0,0,W,190);c.rectangle(0,1130,W,H-1130);fill(c,'#3A2A78')
    c.rectangle(0,190,W,26);c.rectangle(0,1110,W,40);fill(c,K)
    for x in(18,540,1062):c.rectangle(x-15,190,30,940);fill(c,K)
    for x in range(0,W,135):c.rectangle(x,1150,6,H);fill(c,'#2A1F6B')
    glow(c,860,640,900,Y,.3*v);lamp(c,870,650,1.0,v)
    mara(c,mx,900,sm,expr,t,old,look)
    c.rectangle(-60,1300,W+120,H);fill(c,'#1F1553');rr(c,-60,1262,W+120,52,8);both(c,'#5A47B0',12);lever(c,650,1262,.95,q if q else v)
    if v>0:c.rectangle(-60,0,W+120,H+60);fill(c,Y,.07*v)
def txt(c,s,x,y,size,col='#FFFFFF',font='BalooV800',out=16,a=1):
    c.select_font_face(font);c.set_font_size(size);e=c.text_extents(s);c.move_to(x-e[4]/2,y);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND)
    if out:c.set_source_rgba(*hx(K,a));c.set_line_width(out);c.stroke_preserve()
    c.set_source_rgba(*hx(col,a));c.fill()
def chunks():
    o=[]
    for s,a,b in cues:
        if len(s)==2:continue
        parts=[]
        for snt in re.findall(r'[^.?!,]+[.?!,]+',s):
            w=snt.split();n=max(1,math.ceil(len(w)/5));k=math.ceil(len(w)/n)
            parts+=[' '.join(w[i:i+k]) for i in range(0,len(w),k)]
        m=[]
        for p in parts:
            if m and len(m[-1])+len(p)<17 and m[-1][-1]==',':m[-1]+=' '+p
            else:m.append(p)
        tot=sum(len(p)+4 for p in m);u=a
        for p in m:
            d=(b-a)*(len(p)+4)/tot;o.append((p,u,u+d));u+=d
    return o
CH=chunks()
def caption(c,t):
    for i,(p,a,b) in enumerate(CH):
        nx=CH[i+1][1] if i+1<len(CH) else 99
        if a<=t<min(b+.3,nx):
            w=p.split();ls=[p]
            if len(p)>17:
                j=min(range(1,len(w)),key=lambda j:abs(len(' '.join(w[:j]))-len(' '.join(w[j:]))));ls=[' '.join(w[:j]),' '.join(w[j:])]
            z=.9+.1*ease((t-a)/.12);c.save();c.translate(520,1390);c.scale(z,z)
            for k,l in enumerate(ls):txt(c,l,0,k*104-(len(ls)-1)*30,92,out=22)
            c.restore()
robot=None
def getrobot():
    global robot
    if robot is None:
        s=open('robot.svg').read();i=s.index('<g stroke=');h='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800">'
        robot=C.ImageSurface.create_from_png(io.BytesIO(cairosvg.svg2png(bytestring=(h+s[i:]).encode(),output_width=800,output_height=800)))
    return robot
def zoom(c,t,a,b,z0,z1,cx=540,cy=800):
    z=z0+(z1-z0)*cl((t-a)/(b-a));c.translate(cx,cy);c.scale(z,z);c.translate(-cx,-cy)
FAR=[5.9,6.6,7.3, 12.85,13.85, 23.55,24.05,24.55]
def wide(c,t,a,b,v,far,amp=1,z=(1,1.07)):
    zoom(c,t,a,b,*z);c.set_source_surface(sky());c.paint();moon(c,250,420,105)
    for x,y,r in((820,300,24),(600,520,18),(960,620,20),(120,700,16),(450,250,16)):star(c,x,y,r*(1+.15*math.sin(t*2+x)))
    farlight(c,t,190,960,far,.95);sea(c,t,1010,amp);
    if far>0:glow(c,190,960,230,Y,.4*far)
    lighthouse(c,760,1130,1.0,v,t*1.35+.6);sea(c,t,1010,amp,0,1)
def horizon(c,t,a,b,far,near=0,amp=1,dawn=0,z=(1,1.12)):
    zoom(c,t,a,b,*z,540,900);c.set_source_surface(sky(dawn));c.paint()
    if not dawn:
        for x,y,r in((200,330,22),(860,420,26),(700,240,16),(330,620,16)):star(c,x,y,r*(1+.15*math.sin(t*2+x)))
    else:circ(c,540,1010,150);fill(c,'#FFD98A')
    farlight(c,t,540,940,0,1.5);sea(c,t,1010,amp,dawn);farlight(c,t,540,940,far,1.5,0)
    if near:glow(c,1000,1750,1500,Y,.55*near)
def mapp(c,t,a,b):
    zoom(c,t,a,b,1,1.06);c.rectangle(0,0,W,H);fill(c,'#5B3A2E')
    for y in range(0,H,240):c.rectangle(0,y,W,8);fill(c,'#46291F')
    c.save();c.translate(540,760);c.rotate(-.035);rr(c,-440,-520,880,1040,18);both(c,'#FFF1CF',14)
    c.set_line_width(4);c.set_source_rgba(*hx('#D9A441',.45))
    for k in range(-3,4):c.move_to(k*120,-490);c.line_to(k*120,490);c.move_to(-410,k*140);c.line_to(410,k*140)
    c.stroke()
    c.move_to(-440,250);c.curve_to(-300,230,-280,330,-170,350);c.curve_to(-90,370,-110,470,-60,520);c.line_to(-440,520);c.close_path();both(c,'#9CCB86',10)
    c.save();c.translate(-255,400);c.scale(.17,.17);lighthouse(c,0,60,1,0,0);c.restore()
    c.save();c.translate(300,-370);circ(c,0,0,72);both(c,'#FFFFFF',8);poly(c,[(0,-58),(15,0),(0,58),(-15,0)]);fill(c,'#F0483E');poly(c,[(-58,0),(0,-13),(58,0),(0,13)]);fill(c,'#8FA9E8');c.restore()
    q=ease((t-a)/1.6);c.set_dash([22,20]);c.move_to(-230,300);c.curve_to(-160,120,-60,20,-230+330*q+0*q,300-390*q);line(c,'#F0483E',9);c.set_dash([])
    p=1+.07*math.sin(t*5);circ(c,110,-110,86*p*ease((t-a-.9)/.4));line(c,'#F0483E',12)
    al=ease((t-a-1.2)/.3)
    if al:txt(c,'?',110,-62,150,'#F0483E',out=0,a=al)
    c.restore()
S=[('A',0,8.05),('B',8.05,12.02),('C',12.02,15.0),('D',15.0,20.9),('E',20.9,26.0),('D2',26.0,31.2),('E2',31.2,33.75),('D3',33.75,37.3),('F',37.3,46.4),('G',46.4,50.9),('H',50.9,58.85),('D4',58.85,62.6),('I',62.6,67.4),('J',67.4,DUR)]
def frame(c,t):
    n,a,b=next(s for s in S if s[1]<=t<s[2] or s[0]=='J');c.save()
    if n=='A':
        wide(c,t,a,b,1,pulse(t,FAR))
    elif n=='B':mapp(c,t,a,b)
    elif n=='C':horizon(c,t,a,b,pulse(t,FAR),pulse(t,[12.35,13.35]))
    elif n=='D':
        v=pulse(t,[18.05,18.5,18.95],.28);zoom(c,t,a,b,1,1.06);room(c,t,0,v,'calm' if t<19.4 else 'smile')
    elif n=='E':horizon(c,t,a,b,pulse(t,FAR),0,1-.85*ease((t-21.1)/1.3))
    elif n=='D2':zoom(c,t,a,b,1.06,1);room(c,t,0,pulse(t,[26.6,27.1,27.6,28.1],.25),'calm',ease((t-28.7)/2.1))
    elif n=='E2':horizon(c,t,a,b,pulse(t,[31.4,31.75,32.1,32.45,32.8,33.15],.15),0,.5,1)
    elif n=='D3':
        c.translate(0,6*math.sin(t*16)*(t<35.1));room(c,t,0,pulse(t,[35.4,35.85,36.3,36.75],.2),'happy' if t<35.6 else 'smile')
    elif n=='F':
        LT=[41.42,42.67,43.88,45.13];horizon(c,t,a,b,pulse(t,LT,.5),0,.2,0,(1.1,1.3));c.restore();c.save()
        c.rectangle(0,0,W,H);fill(c,'#0B0726',.45*ease((t-37.3)/2))
        for i,x in enumerate(LT):
            if t>=x:
                z=1+.5*(1-ease((t-x)/.25));c.save();c.translate(195+i*230,620);c.scale(z,z);glow(c,0,-70,230,Y,.5*cl(1.3-(t-x)));txt(c,'MARA'[i],0,0,270,Y,out=26);c.restore()
    elif n=='G':
        v=pulse(t,[47.2,48.7,49.2,49.7,50.2],.25);sh=3*math.sin(t*47);zoom(c,t,a,b,1.25,1.5,390,820);c.translate(sh,0);room(c,t,0,v,'scared',look=1)
    elif n=='H':
        c.set_source_surface(sky());c.paint();zoom(c,t,a,b,1,1.05);v=.62+.2*math.sin(t*2.2)
        room(c,t,.55+.3*math.sin(t*2.2+2),v,'smile',old=1,look=.3)
    elif n=='D4':zoom(c,t,a,b,1.05,1.12,390,800);room(c,t,.8,1-.88*ease((t-60.6)/1.5),'smile' if t<61.7 else 'happy',look=.5)
    elif n=='I':wide(c,t,a,b,.0,max(pulse(t,[64.6,65.2,65.8],.3),0) if t<66.5 else 0,.5,(1.07,1))
    elif n=='J':
        c.set_source_surface(sky(0,1920));c.paint();e=ease((t-a)/.7);bob=8*math.sin(t*1.8);c.save();c.translate(540,720+60*(1-e));circ(c,0,0,330);fill(c,Y);c.translate(0,bob*.5);c.scale(1.03,1.03);c.translate(-411,-408);c.set_source_surface(getrobot());c.paint();c.restore()
        for x,y,r in((140,360,26),(930,300,30),(960,980,22),(110,1010,22)):star(c,x,y,r*(1+.2*math.sin(t*2+x)))
        e=ease((t-a-.5)/.5);txt(c,'Sleep tight.',540,1230,120,a=e,out=0);txt(c,'More stories every night' if 0 else 'Follow for the next story',540,1330,62,Y,'BalooV700',0,ease((t-a-1.2)/.5))
    c.restore()
    if t<3.4:
        a2=cl((3.4-t)/.3);txt(c,'The Lighthouse',540,235,104,Y,out=22,a=a2);txt(c,'That Blinked Back',540,335,104,Y,out=22,a=a2)
    caption(c,t)
    f=0
    if n not in('A',):f=1-ease((t-a)/.22)
    if t>DUR-.6:f=ease((t-DUR+.6)/.5)
    if f>0:c.rectangle(0,0,W,H);fill(c,'#120C33',f)
