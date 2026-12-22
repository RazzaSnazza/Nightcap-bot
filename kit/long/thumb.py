from cast import *
import sys
def thumb(big,small,out='thumb.png'):
    s=C.ImageSurface(C.FORMAT_ARGB32,1280,720);c=C.Context(s);c.scale(2/3,2/3);c.set_source_surface(place('meadow'));c.paint()
    D=lambda k,x,y,sc,e:draw(c,k,k,dict(k=k,x=x,y=y,s=sc,a=1,e=e,v=.6,fly=0),1)
    D('moon',1640,230,1.25,'closed');D('bot',1330,945,1.28,'happy');D('ember',1690,985,1.0,'closed');D('pip',960,985,1.05,'happy')
    y=290
    for l in big:txt(c,l,600,y,205,Y,out=40);y+=195
    txt(c,small,600,y-30,92,'#FFFFFF',out=26);s.write_to_png(out)
if __name__=='__main__':thumb(['6 Sleepy','Stories'],'Calm bedtime tales')
