from fractions import Fraction as F
from math import comb


def informed(k):
    return F((k+1)//2+1, 2**k*comb(k,k//2))


def main():
    # Trace out one qubit of (01-10)/sqrt(2).
    coeff = [[0,1],[-1,0]]
    reduced = [[F(sum(coeff[i][a]*coeff[j][a] for a in range(2)),2)
                for j in range(2)] for i in range(2)]
    assert reduced == [[F(1,2),0],[0,F(1,2)]]
    assert [informed(k) for k in range(3)] == [1,1,F(1,4)]
    assert sum(comb(2,k)*informed(k)/4 for k in range(3)) == F(13,16)
    for n in range(2,21,2):
        r = comb(n,n//2)//(n//2+1)
        for p in (F(0),F(1,7),F(1,2),F(9,10)):
            a = (1+3*p)/4
            w = [comb(n,k)*(1-p)**k*p**(n-k) for k in range(n+1)]
            lo = sum(prob*informed(k) for k,prob in enumerate(w))
            hi = sum(prob*min(1,F(2**(n-k),r*2**k)) for k,prob in enumerate(w))
            assert sum(prob/F(4**k) for k,prob in enumerate(w)) == a**n
            assert lo <= hi <= F(2**n,r)*a**n
            if p == 0:
                assert lo == hi
    print("Singlet marginal, tilted binomial and finite bounds verified")


if __name__ == "__main__":
    main()
