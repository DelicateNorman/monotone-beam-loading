"""Verify a lower separator and the finite part of an all-frequency upper bound."""
import json
from pathlib import Path
from fractions import Fraction as Q
from flint import arb,ctx

ctx.prec=128
M=16384
N=200
a=Q(977,500)
h=Q(3911,2000)
w=Q(1,800)
def check(ok):
    if not ok:
        raise ValueError("certificate check failed")
def ball(x):
    return arb(x.numerator)/x.denominator

def lower(coefficients):
    check(type(coefficients)==list and len(coefficients)==60)
    check(all(type(x)==int for x in coefficients))
    terms=[(n*n,v) for n,v in enumerate(coefficients,1)]
    bound=sum(abs(v)*k*k for k,v in terms)
    loss=a*a*bound/(8*M*M)
    check(loss<2000)
    mesh=ball(a/M)
    for j in range(M+1):
        x=mesh*j
        value=sum(v*(x*k).cos() for k,v in terms)
        check(value>9000)
    return bound,loss

def upper(U,P):
    check(type(U)==int and U>0 and type(P)==list and len(P)==N)
    check(all(type(t)==list and len(t)==2 for t in P))
    check(all(type(j)==type(m)==int and 0<=j<=M and m>0 for j,m in P))
    mass=U+sum(m for j,m in P)
    check(500*U>mass)
    R=arb(0)
    for n in range(1,N+1):
        t=ball(h)*n*n
        S=U*t.sin()/t+sum(m*(t*j/M).cos() for j,m in P)
        R+=abs(S)/mass
    check(R*10**8<1)
    tail=Q(N,27)*(14/(w*N*N))**14
    check(tail < Q(1,5000000))
    check(50*(tail+Q(1,10**8)) < Q(U,mass)*Q(97,50)/(2*h))
    return U,mass,R,tail

def main():
    data=json.loads(Path(__file__).with_name('certificate.json').read_text())
    check(type(data)==dict and set(data)=={'lower','uniform','pairs'})
    A,U,P=data['lower'],data['uniform'],data['pairs']
    B,loss=lower(A)
    print("grid values > 9000, second derivative bound",B)
    print("linear interpolation loss <=",loss,"< 2000")
    U,mass,R,tail=upper(U,P)
    print("uniform mass",U,"/",mass)
    print("absolute sum of the first 200 moments",R)
    print("tail bound",tail,"< 1/5000000")
    print("time lower and upper",2*a,2*(h+w))
    bad=0
    for f,args in [(lower,([-x for x in A],)),(lower,([0]*60,)),
                   (lower,(A[:-1],)),(upper,(1,P)),(upper,(U,[[0,m] for j,m in P])),
                   (upper,(U,[[M+1,P[0][1]]]+P[1:])),(upper,(U,P[1:]))]:
        try:
            f(*args)
        except ValueError:
            bad+=1
        else:
            raise RuntimeError("bad certificate accepted")
    print("rejected",bad,"invalid examples")

if __name__=="__main__":
    main()
