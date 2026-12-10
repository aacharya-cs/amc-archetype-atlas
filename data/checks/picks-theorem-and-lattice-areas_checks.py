from fractions import Fraction as F
from math import gcd
from itertools import product

def area(P):
    s=0
    for i in range(len(P)):
        x1,y1=P[i]; x2,y2=P[(i+1)%len(P)]; s+=F(x1)*F(y2)-F(x2)*F(y1)
    return abs(s)/2
def on_seg(p,a,b):
    (x,y),(x1,y1),(x2,y2)=p,a,b
    if (F(x2)-x1)*(F(y)-y1)-(F(y2)-y1)*(F(x)-x1)!=0: return False
    return min(x1,x2)<=x<=max(x1,x2) and min(y1,y2)<=y<=max(y1,y2)
def inside(p,P):  # strict interior via ray casting, assumes not on boundary
    x,y=p; c=False
    for i in range(len(P)):
        (x1,y1),(x2,y2)=P[i],P[(i+1)%len(P)]
        if (y1>y)!=(y2>y):
            xi=F(x1)+(F(y)-y1)*(F(x2)-x1)/(F(y2)-y1)
            if xi>x: c=not c
    return c
def count(P):
    xs=[q[0] for q in P]; ys=[q[1] for q in P]
    I=B=0
    for x in range(int(min(xs))-1,int(max(xs))+2):
        for y in range(int(min(ys))-1,int(max(ys))+2):
            if any(on_seg((x,y),P[i],P[(i+1)%len(P)]) for i in range(len(P))): B+=1
            elif inside((x,y),P): I+=1
    return I,B
def segpts(a,b):
    return sum(1 for x in range(min(a[0],b[0]),max(a[0],b[0])+1) for y in range(min(a[1],b[1]),max(a[1],b[1])+1) if on_seg((x,y),a,b))
def rep(P):
    I,B=count(P); A=area(P); assert A==I+F(B,2)-1, (P,A,I,B); return f"A={A} I={I} B={B}"

print("ex 1:", rep([(0,0),(8,2),(3,7)]))
print("ex 2:", rep([(1,0),(6,2),(4,6),(0,3)]), "box", 36-F(5*2+2*4+4*3+1*3,2))
print("ex 3:", rep([(0,0),(12,0),(0,9)]), "3x+4y<36 pairs:", sum(1 for x in range(1,13) for y in range(1,10) if 3*x+4*y<36))
print("ex 4:", segpts((-7,3),(29,51)))
# ex5 frame: outer 0..4 minus inner 1..3
out=[(0,0),(4,0),(4,4),(0,4)]; inn=[(1,1),(3,1),(3,3),(1,3)]
def bd(p,P): return any(on_seg(p,P[i],P[(i+1)%4]) for i in range(4))
def frame(o,n,N):
    I=B=0
    for x,y in product(range(N+1),repeat=2):
        if bd((x,y),o) or bd((x,y),n): B+=1
        elif inside((x,y),o) and not inside((x,y),n): I+=1
    return area(o)-area(n),I,B
A,I,B=frame(out,inn,4); print("ex 5:", f"A={A} I={I} B={B} Pick-naive={I+F(B,2)-1} one-hole={I+F(B,2)}")

iso={}
iso[1]=segpts((0,0),(12,18))
iso[2]=segpts((-3,5),(17,-10))
iso[3]=5+F(8,2)-1
iso[4]=rep([(0,0),(6,0),(0,4)])
iso[5]=rep([(0,0),(7,0),(7,5),(0,5)])
iso[6]=rep([(0,0),(5,2),(2,5)])
iso[7]=rep([(0,1),(3,0),(4,4),(1,3)])
iso[8]=10-F(6,2)+1
iso[9]=0+F(7,2)-1
iso[10]=("interior pts", count([(0,0),(5,0),(F(5,2),5)])[0], "naive Pick", area([(0,0),(5,0),(F(5,2),5)]))
iso[11]=rep([(0,0),(3,1),(2,4),(-1,3)])
iso[12]=rep([(1,1),(10,4),(3,9)])
iso[13]=rep([(0,0),(20,0),(0,15)])
iso[14]=(rep([(0,5),(5,0),(0,-5),(-5,0)]), sum(1 for x in range(-6,7) for y in range(-6,7) if abs(x)+abs(y)<5))
iso[15]=(rep([(0,0),(4,1),(1,4)]), 16-F(4,2)-F(4,2)-F(9,2))
iso[16]=15-F(12,2)+1
iso[17]=min((count([(0,0),(10,0),(k,6)])[0],k) for k in range(0,11))
iso[18]=segpts((0,0),(1001,429))-2
iso[19]=rep([(0,0),(1,0),(0,1)])
# iso20: equilateral lattice triangle: search small
eq=[(a,b,c,d) for a,b,c,d in product(range(-6,7),repeat=4) if (a,b)!=(0,0) and a*a+b*b==c*c+d*d==(a-c)**2+(b-d)**2]
iso[20]=("equilateral found:",len(eq))
A,I,B=frame([(0,0),(6,0),(6,6),(0,6)],[(2,2),(4,2),(4,4),(2,4)],6); iso[21]=f"A={A} I={I} B={B} naive={I+F(B,2)-1}"
iso[22]=rep([(0,0),(9,0),(9,6)])
iso[23]=rep([(0,0),(6,0),(8,4),(3,7),(-1,3)])
iso[24]=[n for n in range(1,40) if count([(0,0),(n,0),(0,n)])[0]==45]
iso[25]=rep([(0,0),(4,3),(1,7),(-3,4)])
iso[26]=2*(9-6+1)
iso[27]=(rep([(0,0),(20,0),(0,12)]), sum(1 for x in range(1,21) for y in range(1,13) if 3*x+5*y<60))
iso[28]=sum(1 for x in range(1,23) for y in range(1,15) if 7*x+11*y<154)
iso[29]=sorted(set(b for a in range(-12,17) for b in range(1,13) if count([(0,0),(4,0),(a,b)])[0]==1))
iso[30]=rep([(0,0),(6,0),(9,4),(6,8),(0,8),(-3,4)])
for k in sorted(iso): print(f"iso {k}:", iso[k])
