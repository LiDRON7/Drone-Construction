# Huntsman LiDAR bumper: python3 lidar_ring_crush.py first, then python3 lidar_crash.py (numpy).
# Quasi-static crush of half a TPU ring between a rail and a skid: inextensible-ish chain, elastic-plastic fibre hinges
import numpy as np, json, sys
def crush(R,t,b,E=1190.,sy=20.,H=40.,stroke=14.,n=36,nf=10):
    th=np.linspace(np.pi/2,-np.pi/2,n+1); x=np.c_[R*np.cos(th),R*np.sin(th)]; L=np.pi*R/n; x0=x.copy()
    yf=(np.arange(nf)+.5)/nf*t-t/2; dA=b*t/nf; ep=np.zeros((n+1,nf)); a=np.zeros((n+1,nf))
    EA=E*b*t*.05; top0=x[0,1]; v=np.zeros_like(x); out=[]
    m=1.; dt=.3*np.sqrt(m/(4*EA/L+16*E*b*t**3/12/L**3)); steps=320000; kp=EA/L
    kap0=np.zeros(n+1); wl=np.ones(n+1)*L; wl[[0,-1]]=L/2
    def ang(x):
        d=np.diff(x,axis=0); p=np.arctan2(d[:,1],d[:,0]); p=np.unwrap(p); return d,np.r_[0 if False else p[0]-np.pi*0,p]
    d=np.diff(x,axis=0); phi0=np.unwrap(np.arctan2(d[:,1],d[:,0])); ends=(phi0[0]+np.pi/n/2,phi0[-1]-np.pi/n/2)  # tangents held by the fused ends
    def hinge(p): q=np.r_[ends[0],p,ends[1]]; return np.diff(q)
    h0=hinge(phi0)
    for s in range(steps):
        z=stroke*s/steps; topy=top0-z
        d=np.diff(x,axis=0); l=np.hypot(*d.T); u=d/l[:,None]; p=np.unwrap(np.arctan2(d[:,1],d[:,0])); k=(hinge(p)-h0)/wl
        e=k[:,None]*yf; sg=E*(e-ep); xi=sg-H*ep; f=np.abs(xi)-sy; pl=f>0; dg=np.where(pl,f/(E+H),0); ep=ep+dg*np.sign(xi); sg=E*(e-ep)
        M=(sg*yf*dA).sum(1)              # moment at nodes 0..n
        T=EA*(l/L-1); F=np.zeros_like(x); F[:-1]+=T[:,None]*u; F[1:]-=T[:,None]*u
        g=M[1:]-M[:-1]; nrm=np.c_[-u[:,1],u[:,0]]; q=(g/l)[:,None]*nrm   # dE/dphi_i = M_i - M_{i+1}
        F[1:]+=q; F[:-1]-=q
        # rigid plates (the ring cannot pass them)
        pt=np.maximum(x[:,1]-topy,0)*kp; pb=np.maximum(-R-x[:,1],0)*kp; F[:,1]+=pb-pt
        v=(v+dt*F/m)*.9995; 
        v[0]=v[-1]=0; x=x+dt*v; x[0]=[0,topy]; x[-1]=[0,-R]
        if s%2000==1999: out.append((z,2*(F[0,1]+pt[1:].sum())))
    return np.array(out),float(x[:,0].max()-R)
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(2.8,20.,n) for n in (24,36,48)]+[(t,sy,30) for t in (2.4,2.8,3.2) for sy in (14.,20.,26.)]
    def go(j):
        t,sy,n=j; c,w=crush(10.9,t,11.,sy=sy,n=n); return j,[round(float(np.interp(d,c[:,0],c[:,1]))) for d in (1,3,6,9,12)],round(float(np.trapezoid(c[c[:,0]<=12,1],c[c[:,0]<=12,0]))/1000,2),c.tolist()
    with __import__('multiprocessing').get_context('fork').Pool(8) as p: R=p.map(go,J,chunksize=1)
    for j,f,e,c in R: print(j,f,'J',e,'hand',round(4*j[1]*11*j[0]**2/4/10.9))
    json.dump([(j,c) for j,f,e,c in R],open('lidar-ring-crush.json','w'))
