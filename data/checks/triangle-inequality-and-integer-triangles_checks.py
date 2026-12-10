from fractions import Fraction as F
from itertools import product
import math

def tri(a,b,c):
    a,b,c=sorted((a,b,c)); return a>0 and a+b>c
def kind(a,b,c):
    a,b,c=sorted((a,b,c)); d=a*a+b*b-c*c
    return 'acute' if d>0 else ('right' if d==0 else 'obtuse')
def perim(p):
    return [(a,b,p-a-b) for a in range(1,p) for b in range(a,p) if p-a-b>=b and tri(a,b,p-a-b)]
def longest(c):
    return [(a,b,c) for b in range(1,c+1) for a in range(1,b+1) if a+b>c]
def third(x,y): return [c for c in range(1,x+y+5) if tri(x,y,c)]

# examples
T=perim(19); print("ex 1:", len(T), "isosceles", sum(1 for t in T if len(set(t))<3), "scalene", sum(1 for t in T if len(set(t))==3), T)
C=third(7,11); print("ex 2:", len(C), "obtuse", [c for c in C if kind(7,11,c)=='obtuse'], "acute", [c for c in C if kind(7,11,c)=='acute'])
print("ex 3:", len(longest(10)), (11**2)//4)
# ex4: ordered 4-tuples positive sum 20 forming quadrilateral (max < sum others)
print("ex 4:", sum(1 for t in product(range(1,18),repeat=4) if sum(t)==20 and 2*max(t)<20))
# ex5: min PA+PB+PC+PD; grid search plus formula
A,B,Cc,D=(0,0),(9,-3),(12,5),(3,5)
def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
pts=[A,B,Cc,D]; print("ex 5: convex signs", [cross(pts[i],pts[(i+1)%4],pts[(i+2)%4]) for i in range(4)], "AC+BD", math.dist(A,Cc)+math.dist(B,D))
best=min(sum(math.dist((x/50,y/50),q) for q in pts) for x in range(0,600) for y in range(-150,260))
print("      grid min", round(best,4))

iso={}
iso[1]=len(third(6,13))
iso[2]=tri(4,9,14)
iso[3]=len([b for b in range(1,30) if tri(7,7,b)])
iso[4]=kind(7,8,11)
iso[5]=kind(9,12,14)
iso[6]=len(perim(12))
iso[7]=len(longest(8))
iso[8]=len(perim(20))
iso[9]=[x for x in range(1,100) if tri(x,2*x,15)]
iso[10]=[k for k in range(0,10) if tri(5,8,2**k)]
# PA=3, AB=10, PB integer with degenerate allowed: |10-3|<=PB<=13
iso[11]=[d for d in range(0,30) if 7<=d<=13]
iso[12]=math.isqrt(9*9+40*40)
iso[13]=len([t for t in perim(24) if len(set(t))<3])
iso[14]=len([t for t in perim(21) if len(set(t))==3])
iso[15]=[c for c in third(8,15) if kind(8,15,c)=='acute']
iso[16]=[c for c in third(5,12) if kind(5,12,c)=='obtuse']
iso[17]=[x for x in range(1,40) if 2*max(2,5,11,x)<2+5+11+x]
iso[18]=[n for n in range(1,100) if tri(n,n+1,n+2) and kind(n,n+1,n+2)=='obtuse']
iso[19]=len([t for t in longest(12) if len(set(t))==3])
iso[20]=max(0.5*6*8*math.sin(math.radians(t/10)) for t in range(1,1800))
r=[t for t in perim(30) if kind(*t)=='right']; iso[22]=(r,[t[0]*t[1]//2 for t in r])
iso[21]=sum(1 for a in range(1,16) for b in range(1,16) if 16-a-b>=1 and tri(a,b,16-a-b))
iso[23]=len([t for t in perim(24) if kind(*t)=='acute'])
# frog: jumps 4,6,13 in any directions; distances achievable = [3,23]; verify extremes numerically
import random
mn,mx=1e9,0
for i in range(200000):
    t1,t2=random.random()*2*math.pi,random.random()*2*math.pi
    x=4+6*math.cos(t1)+13*math.cos(t2); y=6*math.sin(t1)+13*math.sin(t2)
    d=math.hypot(x,y); mn=min(mn,d); mx=max(mx,d)
iso[24]=(round(mn,2),round(mx,2),len(range(3,24)))
iso[25]=len([t for t in perim(30) if len(set(t))==3 and kind(*t)=='obtuse'])
iso[26]=2*math.dist((0,0),(6,8))
iso[27]=sum(len(longest(c)) for c in range(1,11))
from itertools import combinations_with_replacement as cwr
iso[28]=sum(1 for t in cwr(range(1,15),4) if sum(t)==14 and 2*max(t)<14)
iso[29]=F(sum(1 for t in product(range(1,7),repeat=3) if tri(*t)),216)
p=1
while len(perim(p))<10: p+=1
iso[30]=(p,len(perim(p)),len(perim(p-1)))
for k in sorted(iso): print(f"iso {k}:", iso[k])
