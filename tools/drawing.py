# The two drawings. Deterministic. python3 tools/drawing.py top | end
# top: 30 loose lines settle into a two-strand helix. end: the helix settles into one line.
import math,random,sys
def ease(t): t=max(0,min(1,t)); return t*t*t*(t*(6*t-15)+10)
def top(W=1440,H=420,N=30,STEP=12):
    random.seed(11); out=[]
    for i in range(N):
        strand=i%2; j=i//2; off=(j-(N//2-1)/2)/((N//2-1)/2)
        ph=[random.uniform(0,6.28) for _ in range(3)]; am=[random.uniform(28,70),random.uniform(12,34),random.uniform(4,12)]
        fr=[random.uniform(.6,1.4),random.uniform(1.8,3.2),random.uniform(4,6.5)]
        base=random.uniform(.12,.88)*H; delay=random.uniform(-.04,.05); p=[]
        for x in range(-12,W+13,STEP):
            u=x/W
            loose=base+sum(a*math.sin(2*math.pi*f*u*1.6+q) for a,f,q in zip(am,fr,ph))
            loose=H/2+(H/2-8)*math.tanh((loose-H/2)/(H/2-8))
            th=2*math.pi*(u-.5)*3.1+strand*math.pi
            helix=H/2+132*math.sin(th)+off*30*math.cos(th+.5)
            k=ease((u-.16-delay)/.42)
            p.append(f"{x} {loose*(1-k)+helix*k:.1f}")
        out.append(f'<path d="M{p[0]}L{" ".join(p[1:])}"/>')
    return "\n".join(out)
def end(W=1440,H=200,N=30,STEP=12):
    out=[]
    for i in range(N):
        strand=i%2; j=i//2; off=(j-(N//2-1)/2)/((N//2-1)/2); p=[]
        for x in range(-12,W+13,STEP):
            u=x/W; a=1-ease((u-.08)/.62)
            th=2*math.pi*(u-.5)*3.1+strand*math.pi+math.pi*.55
            p.append(f"{x} {H/2+a*(74*math.sin(th)+off*17*math.cos(th+.5)):.1f}")
        out.append(f'<path d="M{p[0]}L{" ".join(p[1:])}"/>')
    return "\n".join(out)
print({'top':top,'end':end}[sys.argv[1]]())
