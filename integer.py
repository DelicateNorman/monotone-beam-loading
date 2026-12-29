"""An integer recalculation independent of the ball arithmetic implementation."""
import json
from pathlib import Path
from math import factorial
from fractions import Fraction as F

D=1<<128
def check(ok):
    if not ok:
        raise ArithmeticError("failed")

def root(x):
    check(0<=x<=5)
    re,im=F(0),F(0)
    term=F(1)
    for j in range(97):
        if j%2:
            im+=term
            term=-term
        else:
            re+=term
        term*=x/(j+1)
    return int(D*re),int(D*im)

def twiddles(x,count):
    check(count<=32768)
    r,s=root(x)
    a,b=D,0
    yield a,b
    for j in range(count):
        a,b=(a*r-b*s)//D,(a*s+b*r)//D
        yield a,b

def lower(A):
    n=32768
    h=F(977,500)
    sums=[0]*(n+1)
    for k,c in enumerate(A,1):
        for j,(a,_) in enumerate(twiddles(h*k*k/n,n)):
            sums[j]+=a*c
    margin=F(min(sums)-10*n*sum(map(abs,A)),D)
    error=(h/n)**2*sum(abs(v)*k**4 for k,v in enumerate(A,1))/8
    check(margin-error>8500)
    print('lower bound by second mesh',int(margin-error))

def upper(U,P):
    n=16384
    h=F(3911,2000)
    total=U+sum(m for _,m in P)
    check(all(0<=j<=n and m>0 for j,m in P) and 500*U>total)
    B=F(0)
    for k in range(1,201):
        y=h*k*k
        vec=list(twiddles(y/n,n))
        S=U*vec[n][1]/y+sum(vec[j][0]*m for j,m in P)
        B+=abs(S)/(D*total)+F(10*n,D)
    check(B<F(15,10**12))
    print('absolute sum of the first 200 moments < 1.5e-11')

if __name__=='__main__':
    check(5**97*D<factorial(97) and 10*32768<D)
    data=json.loads(Path(__file__).with_name("certificate.json").read_text())
    lower(data['lower'])
    upper(data['uniform'],data['pairs'])
