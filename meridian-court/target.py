"""Meridian Court. North is +Y. Units are metres."""
from geometry import box as B, drum as D,parts,json
from math import sin,cos,pi,radians
def plane(x,y,z,a):
    c=cos(radians(a)); s=sin(radians(a))
    def panel(u,v,h,w,d,t,m,rot=0):
        B(x+c*u+s*v,y+s*u-c*v,z+h,w,d,t,m,0,rot,a)
    return panel
def arch(p,r,z,v,thick,depth,m='ivory',n=19):
    for j in range(n):
        a=(j+.5)*pi/n
        p(r*cos(a),v,z+r*sin(a),r*pi/n*1.07,depth,thick,m,90-a*180/pi)
def window(x,y,z,a=0,arched=False):
    p=plane(x,y,z,a)
    p(0,.05,0,1.62,.2,2.26,'ivory')
    p(0,.17,0,1.36,.12,2.03,'glass')
    for u in [-.652,0,.652]:p(u,.25,0,.06,.08,2.04,'wood')
    for h in [-.97,.45,.97]:p(0,.24,h,1.34,.08,.068,'ivory')
    p(0,.2,-1.13,1.98,.48,.15,'ivory')
    for u in [-.64,.64]:p(u,.17,-1.34,.21,.36,.28,'stone')
    if arched:
        for i in range(-7,8):
            dz=(.71**2-(i*.09)**2)**.5
            p(i*.09,.135,1+dz/2,.1,.16,dz,'glass')
        arch(p,.79,1,.18,.22,.32,n=13)
        for a1 in [-52,0,52]:p(.33*sin(radians(a1)),.26,1+.33*cos(radians(a1)),.05,.065,.68,'gold',a1)
    else:
        p(0,.19,1.16,1.99,.41,.16,'ivory')
        p(0,.21,1.33,.3,.35,.24,'stone')
def belt(x,y,w,d,h):
    for z,t,r,m in [(.42,.84,.18,'stone'),(.94,.2,.24,'ivory'),(h-.45,.19,.25,'ivory'),(h-.15,.28,.42,'ivory'),(h+.05,.15,.5,'slate')]:
        B(x,y,z,w+2*r,d+2*r,t,m)
    for z in range(4,int(h),4):B(x,y,z+.26,w+.46,d+.46,.22,'ivory')
    for s in [-1,1]:
        for t in [-1,1]:
            for i in range(int(h*1.63)-1):
                B(x+s*(w/2-.18),y+t*(d/2-.18),.5+i*.60,.93 if i%2 else .65,.66 if i%2 else .93,.4,'ivory')
def rails(x,y,z,a,w):
    p=plane(x,y,z,a)
    for h in [.13,.91,1.06]:p(0,0,h,w,.09,.075,'iron')
    n=round(w/.19)
    for i in range(n+1):
        u=-w/2+i*w/n
        p(u,0,.56,.055,.055,1.04,'iron')
        if not i%5:p(u,0,1.14,.13,.13,.14,'gold')
def balcony(x,y,z,a,w):
    p=plane(x,y,z,a)
    p(0,.74,0,w,1.52,.22,'ivory')
    c=cos(radians(a));s=sin(radians(a))
    rails(x+1.45*s,y-1.45*c,z,a,w)
    for side in [-1,1]:
        rails(x+side*(w/2)*c+.75*s,y+side*(w/2)*s-.75*c,z,a+90,1.45)
        B(x+side*(w/2-.35)*c+.63*s,y+side*(w/2-.35)*s-.63*c,z-.45,.19,1.54,.18,'iron',36,0,a)
# Front range, 34 x 8 m. Three genuinely open tunnels under the upper storeys.
for x,w in [(-12.75,8.5),(12.75,8.5),(-2.9,1.0),(2.9,1.0),(-8.1,.8),(8.1,.8)]:
    B(x,-8,3.2,w,8,6.4,'brick')
B(0,-8,9.65,34,8,6.5,'brick')
for x,r in [(-5.55,2.15),(0,2.4),(5.55,2.15)]:
    for i in range(44):
        u=((i+.5)/22-1)*r
        z=3.42+(r*r-u*u)**.5
        B(x+u,-8,(z+6.4)/2,r/22+.003,8,6.4-z,'brick')
    for y,a in [(-12,0),(-4,180)]:
        p=plane(x,y,0,a)
        arch(p,r+.19,3.42,.21,.4,.53,n=27)
        for s in [-1,1]:
            for j in range(7):p(s*(r+.19),.2,.245+j*.49,.39,.48,.46,'ivory')
            p(s*(r+.19),.22,3.42,.62,.59,.23,'stone')
        p(0,.25,3.42+r+.16,.42,.6,.68,'gold')
for z,h,r,m in [(6.32,.29,.35,'ivory'),(9.69,.2,.22,'ivory'),(12.5,.16,.26,'ivory'),(12.88,.35,.47,'ivory')]:
    B(0,-8,z,34+2*r,8+2*r,h,m)
for x in range(-16,17):
    for y in [-12.31,-3.69]:B(x,y,12.68,.34,.47,.29,'stone')
for x in [-15,-12,-9,-6,-3,0,3,6,9,12,15]:
    for y,a in [(-12,0),(-4,180)]:
        window(x,y,7.93,a,True);window(x,y,11.1,a)
    if abs(x)>9:window(x,-12,2.93,0,True)
for s in [-1,1]:
    for y in [-10,-6]:
        for z in [2.7,7.93,11.1]:window(17*s,y,z,s*90,z!=11.1)
    B(0,-8+s*2.24,14.48,35.1,5.59,.23,'slate',-s*34)
    for i in range(-31,32):B(i*.55,-8+s*2.24,14.59,.05,5.56,.065,'iron',-s*34)
    for i in range(36):B(s*16.9,-8,13.07+i*.08,.2,8-.218*i,.09,'brick')
    B(0,-8+s*4.46,13,35.1,.24,.22,'copper')
B(0,-8,16.04,35.1,.26,.22,'copper')
for x in [-6,0,6,12]:
    B(x,-11.2,14.12,2.09,2.53,2.19,'brick')
    B(x,-12.51,14.15,1.69,.19,1.74,'ivory')
    B(x,-12.65,14.15,1.41,.14,1.44,'glass')
    for a in [0,90]:B(x,-12.77,14.15,.08,.07,1.48,'ivory',0,a)
    for s in [-1,1]:
        B(x+s*.62,-11.38,15.48,1.63,3.11,.2,'copper',0,s*35)
        B(x+s*.62,-12.97,15.48,1.63,.14,.2,'ivory',0,s*35)
for x in [-5.55,5.55,12.45]:balcony(x,-12,6.56,0,5.05)
# Western square clock tower with four clock faces, open belfry and octagonal spire
x,y=-12,-12.6
B(x,y,9.75,6.4,6.4,19.5,'brick')
belt(x,y,6.4,6.4,19.5)
for a in (0,90,180,270):
    c=cos(radians(a));s=sin(radians(a))
    p=plane(x+s*3.2,y-c*3.2,0,a)
    for z in (2.23,6.05,10.1,13.94):
        for u in (-1.09,1.09):window(x+u*c+s*3.2,y+u*s-c*3.2,z,a,True)
    for j in range(48):
        t=j*pi/24
        p(.78*cos(t),.18,17.58+.78*sin(t),.17,.26,1.61,'iron',90-7.5*j)
        p(1.57*cos(t),.22,17.58+1.57*sin(t),.23,.38,.18,'gold',90-7.5*j)
        if j%4==0:p(1.28*cos(t),.335,17.58+1.28*sin(t),.083,.12,.26,'ivory',90-7.5*j)
    for b,l in [(-55,1.04),(64,1.26)]:
        p(l*.5*sin(radians(b)),.42,17.58+l*.5*cos(radians(b)),.105,.11,l,'gold',b)
    p(0,.52,17.58,.24,.11,.24,'red')
    for u in [-2.62,0,2.62]:
        B(x+u*c+2.59*s,y+u*s-2.59*c,21.01,.44,.44,3.2,'ivory')
    for u in [-1.31,1.31]:arch(plane(x+u*c+2.59*s,y+u*s-2.59*c,0,a),1.27,21.3,0,.27,.44,n=13)
    rails(x+3.01*s,y-3.01*c,19.61,a,6.02)
for z,r,t,h,m,n in [(20.76,1.13,.48,1.35,'gold',24),(22.8,4.57,4.57,.44,'slate',4),(23.88,4.52,2.4,1.78,'copper',4),(25.25,1.91,1.91,1.29,'ivory',8),(26,2.23,2.23,.27,'iron',8),(29.07,2.2,.14,6,'copper',8),(32.3,.34,.34,.49,'gold',16),(33.11,.064,.064,1.45,'iron',8)]:
    D(x,y,z,r,t,h,n,m,45 if n==4 else 22.5)
B(x+.71,y,33.42,1.41,.08,.67,'red')
# unequal wings facing a courtyard
for x,y,w,d,h in [(-13,5,8,18,12),(13,2,8,12,8)]:
    B(x,y,h/2,w,d,h,'brick');belt(x,y,w,d,h)
    for z in range(2,h,4):
        for s in [-1,1]:
            for j in range(int(d/3)):window(x+4*s,y-d/2+1.5+j*3,z+.2,90*s,z==2)
        for u in [-2.1,0,2.1]:window(x+u,y+d/2,z+.2,180,z==2)
    for s in [-1,1]:
        B(x+s*2.2,y,h+1.28,5.15,d+1,.26,'slate',0,s*30)
        for j in range(int(d*1.6)):
            B(x+s*2.2,y-d*.5+j*.625,h+1.42,5.16,.055,.06,'iron',0,s*30)
        for j in range(25):B(x,y+s*(d/2-.11),h+.1+j*.096,8-.31*j,.23,.1,'brick')
    B(x,y,h+2.59,.29,d+1,.24,'copper')
    for yy in [y-d/3,y+d/3]:
        B(x+1.54,yy,h+2.4,1.04,1.05,3.45,'brick')
        B(x+1.54,yy,h+4.1,1.32,1.32,.27,'ivory')
for yy in [1.1,9.45]:balcony(-9,yy,4.49,90,6.22)
# Corner rotunda, copper dome and lantern
x,y=14,-11.85
for z,r,h,m in [(6.83,3.84,13.66,'brick'),(.46,4,.92,'stone'),(1.02,4.08,.22,'ivory'),(5.08,4,.28,'ivory'),(9.1,4,.28,'ivory'),(13.55,4.18,.41,'ivory'),(13.94,4.33,.34,'iron')]:
    D(x,y,z,r,r,h,16,m,11.25)
for a in range(-4,7):
    deg=a*22.5;t=radians(deg)
    for z in [2.79,6.87,10.98]:
        p=plane(x+3.8*sin(t),y-3.8*cos(t),z,deg)
        p(0,.06,0,1.11,.19,2.45,'ivory');p(0,.19,0,.9,.11,2.19,'glass')
        p(0,.29,0,.06,.06,2.26,'gold');p(0,.29,.44,.99,.07,.065,'ivory')
        arch(p,.51,1.13,.15,.18,.29,n=9)
for j in range(15):
    t=j*pi/30;u=t+pi/30
    D(x,y,14.09+1.84*(sin(t)+sin(u)),4.13*cos(t),max(.04,4.13*cos(u)),3.68*(sin(u)-sin(t)),32,'copper')
for z,r,t,h,m in [(17.86,1,1,.3,'gold'),(18.47,.77,.77,.97,'glass'),(19.4,1.11,.11,1.03,'slate'),(20.12,.12,.12,.6,'gold')]:
    D(x,y,z,r,t,h,12,m)
# Suspended glass passage across courtyard and open rear spiral stair
B(0,4,5.5,18.55,3.25,.42,'iron')
for y in [2.6,5.4]:
    B(0,y,6.91,18,.13,2.5,'glass')
    for j in range(-12,13):B(j*.746,y,6.98,.086,.23,2.76,'copper')
    for z in [5.74,7.48,8.1]:B(0,y,z,18,.29,.09,'gold')
    for j in range(-5,6):
        for s in [-1,1]:B(j*1.59,y,5.03,1.89,.22,.13,'iron',0,s*28)
for j in range(16):
    a=(j+.5)*pi/16
    B(0,4+1.52*cos(a),8.19+1.52*sin(a),18.2,.315,.13,'glass',90-j*11.25-5.625)
    for i in range(-6,7):B(i*1.49,4+1.62*cos(a),8.19+1.62*sin(a),.095,.336,.1,'copper',90-j*11.25-5.625)
for x in [-7,7]:
    for y in [2.75,5.25]:D(x,y,2.68,.22,.22,5.36,12,'iron')
D(7,7.25,3.15,.2,.2,6.3,12,'iron')
for i in range(34):
    a=radians(i*16.5+85)
    B(7+cos(a),7.25+sin(a),.156*i+.12,1.86,.51,.115,'wood',0,0,i*16.5+85)
    B(7+1.83*cos(a),7.25+1.83*sin(a),.156*i+.66,.06,.06,1.04,'iron')
    B(7+1.83*cos(a),7.25+1.83*sin(a),.156*i+1.18,.61,.09,.09,'gold',0,-16,i*16.5+175)
json.dump(parts,open('target.json','w'))
print('reference',len(parts))
