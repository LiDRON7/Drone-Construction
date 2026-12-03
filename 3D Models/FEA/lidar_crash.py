# 1D crash chain: ground - skids - frame - rod dampers - carrier - mount - LiDAR; all SI. Monte Carlo over the EST numbers.
import numpy as np, json
rng=np.random.default_rng(1); G=9.81
ML,MP,MB=.59,1.11,2.61          # LiDAR, rest of payload, rest of drone (4.305 kg total)
LIM=500.                        # m/s2, VLP-16 datasheet (11 ms half sine); the LITE sheet does not give one
def sim(v,s,mount,cushion=None,direct=False,hoop=None,dt=2e-6,T=.06):
    """mount=(k,c,stroke,kbot). cushion=(F,d,kbot) on the LiDAR itself. hoop=(F,d) the same cushion fixed to the carrier.
    direct: skids gone, the belly hits first."""
    n=len(v); x=np.zeros((3,n)); u=np.tile(v,(3,1)).astype(float); pk=np.zeros(n); gk=np.zeros(n); dm=np.zeros(n)
    k,c,st,kb=mount; cush_gap=0.
    for _ in range(int(T/dt)):
        xb,xp,xl=x; ub,up,ul=u
        Fs=0*v if direct else np.where(xb>0,np.minimum(s['kl']*xb,s['Fl']),0)+np.where((xb>0)&(ub>0),s['cl']*ub,0)   # skids yield at Fl
        r=xb-xp; Fd=s['kd']*r+s['cd']*(ub-up)+s['kbd']*(np.sign(r)*np.maximum(abs(r)-s['dd'],0))
        q=xp-xl; Fm=k*q+c*(up-ul)+kb*np.sign(q)*np.maximum(abs(q)-st,0)
        # ground under the LiDAR (and the hoop) : belly clearance h (0 if direct)
        h=0. if direct else .088
        def con(y,w,C):
            p=y-h
            if C is None: return np.where(p>0,s['kc']*p*(1+.3*np.clip(w,-3,3)),0).clip(0)
            F,d=C; load=np.minimum(F*p/(.15*d),F)+np.maximum(p-.65*d,0)*s['kc']   # plateau to 65 % of its height, then solid
            return np.where(p>0,np.where(w>0,load,.4*load),0)
        if hoop is None: Fg=con(xl,ul,cushion); Fh=0*v
        else:
            F,d=hoop; Fh=con(xp,up,(F,d)); Fg=np.where(xl-h-d>0,s['kc']*(xl-h-d),0)   # LiDAR sits d above the hoop's foot
        a=np.array([(-Fs-Fd)/MB+G,(Fd-Fm-Fh)/MP+G,(Fm-Fg)/ML+G])
        u=u+a*dt; x=x+u*dt
        pk=np.maximum(pk,abs(a[2]-G)); gk=np.maximum(gk,Fg); dm=np.maximum(dm,abs(q))
    return pk,gk,dm
def est(n):
    U=lambda a,b:np.exp(rng.uniform(np.log(a),np.log(b),n))
    kd=U(8e3,30e3)                                            # EST 4 damper balls: payload at 11-21 Hz
    return dict(kl=U(15e3,60e3),Fl=U(300,900),cl=U(20,80),kd=kd,cd=2*.1*np.sqrt(kd*1.7),dd=U(2e-3,5e-3),kbd=U(3e5,1e6),kc=U(5e5,3e6))
N=200; s=est(N)
def km(k,z): return (k,2*z*np.sqrt(k*ML*MP/(ML+MP)),1.,0.)
M={'rigid, wall only (FEA 131 N/mm)':km(131e3,.03),'stiff bound (3000 N/mm)':km(3e6,.03)}
def pad(k,z,st): return (k,2*z*np.sqrt(k*ML*MP/(ML+MP)),st,2e6)
M['floating 40 Hz 95A-type mount, 2 mm travel']=pad(ML*(2*np.pi*40)**2,.12,2e-3)
M['floating 40 Hz mount, 6 mm travel']=pad(ML*(2*np.pi*40)**2,.12,6e-3)

# --- belly hits (skids folded) with the real ring curves
import json, types
S = types.SimpleNamespace(**globals())
s=S.s; m=S.M['stiff bound (3000 N/mm)']; G=9.81
C={(j[0],j[1]):np.array(c) for j,c in json.load(open('lidar-ring-crush.json')) if j[2]==30}
def run(v,rings,t,dt=2e-6,T=.06):
    n=N; x=np.zeros((3,n)); u=np.full((3,n),float(v)); pk=np.zeros(n); gk=np.zeros(n); cr=np.zeros(n)
    c={y:C[(t,y)] for y in (14.,20.,26.)} if rings else None; pick=np.arange(n)%3; hi=np.zeros(n)
    for _ in range(int(T/dt)):
        xb,xp,xl=x; ub,up,ul=u; r=xb-xp
        Fd=s['kd']*r+s['cd']*(ub-up)+s['kbd']*np.sign(r)*np.maximum(abs(r)-s['dd'],0)
        Fm=m[0]*(xp-xl)+m[1]*(up-ul); Fh=0.
        if rings:
            z=np.maximum(xp,0); hi=np.maximum(hi,z)
            Fh=sum(np.where(pick==i,np.interp(z*1e3,c[y][:,0],c[y][:,1],left=0),0) for i,y in enumerate(c))*rings
            Fh=np.where(z<hi-1e-5,np.maximum(Fh*(1-(hi-z)/(.25*hi+1e-9)),0),Fh)+np.maximum(z-15e-3,0)*s['kc']   # springs back 25 %
            p=xl-12e-3
        else: p=xl
        Fg=np.where(p>0,s['kc']*p*(1+.3*np.clip(ul,-3,3)),0).clip(0)
        a=np.array([-Fd/S.MB+G,(Fd-Fm-Fh)/S.MP+G,(Fm-Fg)/S.ML+G]); u=u+a*dt; x=x+u*dt
        pk=np.maximum(pk,abs(a[2]-G)); gk=np.maximum(gk,Fg); cr=np.maximum(cr,xp)
    return pk/G,gk,cr*1e3
for v in (1.,2.,3.):
    for nm,r,t in [('none',0,0)]+[(f'{b} bumper(s)',3*b,t) for t in (2.4,2.8,3.2) for b in (1,2)]:
        p,g,c=run(v,r,t); print(v,nm,t,'g med',round(np.median(p)),'p90',round(np.percentile(p,90)),'| ground on LiDAR: hit in',round(100*float((g>0).mean())),'% p90 N',round(np.percentile(g,90)),'| crush p90 mm',round(np.percentile(c,90),1),flush=True)
