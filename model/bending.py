"""Estimates how the whole tube bends while only the altitude wheels hold it.

Writes the tables behind model/bending.tab.txt. Run it again when the rods, the
weights or the rings' positions change, then pack its output as bending.tables.txt:
    uv run --no-project --with numpy python model/bending.py tables.json

Beam model: three 20 x 1 mm aluminum rods, printed rings as curved beams, and the
model's weights (kg) at their places (mm, from the altitude axis). It has no play in
the clamps, creep or bending of the mirror. The two cases, stiff and soft rings,
are guesses at both ends of what the printed rings could do; nothing was measured.
"""
import json, sys
import numpy as np
from math import *
def K(p,q,E,G,A,Iy,Iz,J,ref):
    d=q-p;L=np.linalg.norm(d);x=d/L;z=ref-x*(ref@x);z/=np.linalg.norm(z);y=np.cross(z,x)
    R=np.array([x,y,z]);T=np.kron(np.eye(4),R);k=np.zeros((12,12))
    def s(i,j,v): k[i,j]+=v; k[j,i]+=(v if i!=j else 0)
    for a,v in((0,E*A/L),(3,G*J/L)): s(a,a,v);s(a+6,a+6,v);s(a,a+6,-v)
    for (u,r,I,sg) in((1,5,Iz,1),(2,4,Iy,-1)):
        c=E*I/L**3
        s(u,u,12*c);s(u+6,u+6,12*c);s(u,u+6,-12*c)
        s(u,r,sg*6*L*c);s(u,r+6,sg*6*L*c);s(r,u+6,-sg*6*L*c);s(u+6,r+6,-sg*6*L*c)
        s(r,r,4*L*L*c);s(r+6,r+6,4*L*L*c);s(r,r+6,2*L*L*c)
    return T.T@k@T
def run(Jx=1,Ix=1,Epla=2500,top=1.541,low=2.659,foc=.70,clampk=None,rodE=69000,wall=1.):
    N=[];el=[]
    def node(x,y,z): N.append(np.array([x,y,z],float)); return len(N)-1
    def beam(a,b,E,A,Iy,Iz,J,ref): el.append((a,b,E,E/2.6,A,Iy,Iz,J,np.array(ref,float)))
    def link(a,b):
        d=N[b]-N[a]; beam(a,b,2e5,500,1e5,1e5,2e5,(0.3,0.5,0.81))
    m=[]
    Rr=128; ang=[90,210,330]; zs={'low':-560,'mid':0,'top':866}; h={'low':40,'mid':30,'top':55}
    r0=10;ri=10-wall; A=pi*(r0**2-ri**2); I=pi/4*(r0**4-ri**4)
    zl=sorted(set([-682,938]+[zs[k]+s*h[k] for k in zs for s in(-1,0,1)]+[752]+list(range(-480,-30,75))+list(range(60,800,75))))
    rod={}
    for a in ang:
        pr=None
        for z in zl:
            n=node(Rr*cos(radians(a)),Rr*sin(radians(a)),z); rod[a,z]=n
            if pr is not None:
                zz=(z+N[pr][2])/2; inr=any(abs(zz-zs[k])<h[k] for k in zs); f=8 if inr else 1
                beam(pr,n,rodE,A,I*f,I*f,2*I,(1,0.2,0)); w=.2623*(z-N[pr][2])/1620; m+=[(pr,w/2),(n,w/2)]
            pr=n
    sec={'low':(226,1.5e5,470,720),'mid':(390,1.1e5,3700,6400),'top':(290,3.5e5,550,850)}
    ring={};cen={}
    for k in zs:
        A_,Ir,Iz,J=sec[k]
        for a in range(0,360,10): ring[k,a]=node(114*cos(radians(a)),114*sin(radians(a)),zs[k])
        for a in range(0,360,10): beam(ring[k,a],ring[k,(a+10)%360],Epla,A_,Ir,Iz*Ix,J*Jx,(0,0,1)) 
        for a in ang: link(ring[k,a],rod[a,zs[k]])
    def mass(k,kg):
        for a in range(0,360,10): m.append((ring[k,a],kg/36))
    mass('mid',.45)
    # bottom: cell + mirror on the 3 lugs, its center of gravity near the ring's middle
    c=node(0,0,-553)
    for a in(30,150,270): link(c,ring['low',a])
    m.append((c,1.587+.19)); mass('low',low-1.777)
    f=node(-150,45,860)
    for a in(140,150,160): link(f,ring['top',a])
    m.append((f,foc)); red=node(0,165,752); link(red,rod[90,752]); m.append((red,.10))
    # secondary: hangs on a 3-arm spider from the top caps
    s=node(0,0,875); t=node(0,0,930); link(s,t)
    for a in ang: beam(t,rod[a,938],Epla,60,500,500,800,(0,0,1))
    m.append((s,.20)); mass('top',top-foc-.10-.20)
    n=len(N)*6;KK=np.zeros((n,n))
    for a,b,*pp in el:
        k=K(N[a],N[b],*pp);ix=[6*a+i for i in range(6)]+[6*b+i for i in range(6)];KK[np.ix_(ix,ix)]+=k
    fix=[]
    for a in(0,180): fix+=[6*ring['mid',a]+i for i in(0,1,2,3)]
    free=np.setdiff1d(np.arange(n),fix);Kf=np.linalg.inv(KK[np.ix_(free,free)])
    def solve(alt):
        g=9.81*np.array([0,-cos(radians(alt)),-sin(radians(alt))]);F=np.zeros(n)
        for i,kg in m:F[6*i:6*i+3]+=kg*g
        u=np.zeros(n);u[free]=Kf@F[free];return u.reshape(-1,6)
    out={}
    fl=1591
    for alt in(90,60,45,30,0):
        u=solve(alt);hd=np.mean([u[rod[a,866]] for a in ang],0)
        F_=u[f];M=u[c]; toe=np.mean([u[rod[a,-682]] for a in ang],0)
        # primary's tilt about x moves its axis in y: dy/dz=-rx ; about y moves x: +ry
        e=np.array([M[0]+M[4]*fl,M[1]-M[3]*fl])-u[s][:2]
        out[alt]=dict(head=hd[:2],foc=F_[:2],mir=M[:2],toe=toe[:2],tm=np.degrees(M[3:5])*60,th=np.degrees(hd[3:5])*60,e=e,rods=[[float(u[rod[a,z]][1]) for z in zl] for a in ang],zl=zl,mz=float(u[c][1]),pt=degrees(-2*M[3]+(M[1]-u[s][1])/fl)*60)
    return out
cs=[dict(Jx=300,Ix=30),dict(Epla=1700)]
base=[run(**c) for c in cs]
cam=[run(top=1.841,foc=1.0,low=2.659+.43,**c) for c in cs]
zl=base[0][0]['zl']
R=lambda v:float('%.4g'%v)
# loads: 0 sideways, 1 along the tube, 2 and 3 the same for each extra 300 g on the focuser
def four(f): return [[R(f(b[0])),R(f(b[90])),R(f(k[0])-f(b[0])),R(f(k[90])-f(b[90]))] for b,k in zip(base,cam)]
T={'bend':{'axes':[[0,1,2],zl,[0,1],[0,1,2,3]],'units':[None,'length (mm)',None,None,'length (mm)'],
 'values':[[[[R(x) for x in (b[0]['rods'][r][i],b[90]['rods'][r][i],k[0]['rods'][r][i]-b[0]['rods'][r][i],k[90]['rods'][r][i]-b[90]['rods'][r][i])] for b,k in zip(base,cam)] for i in range(len(zl))] for r in range(3)]}}
def q(n,f,u): T[n]={'axes':[[0,1],[0,1,2,3]],'units':[None,None,u],'values':four(f)}
q('head',lambda o:o['head'][1],'length (mm)'); q('foot',lambda o:o['mir'][1],'length (mm)')
q('miss',lambda o:o['e'][1],'length (mm)'); q('aim',lambda o:o['pt']/60,'angle (deg)')
q('head_turn',lambda o:o['th'][0]/60,'angle (deg)'); q('foot_turn',lambda o:o['tm'][0]/60,'angle (deg)')
json.dump(T,open(sys.argv[1],'w'))
for k in list(T)[1:]:print(k,T[k]['values'])
print(len(zl))
