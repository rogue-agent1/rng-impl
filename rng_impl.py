#!/usr/bin/env python3
"""RNG implementations — LCG, Xorshift32, LFSR."""
import sys, time
class LCG:
    def __init__(self, seed=None): self.state=seed or int(time.time())&0xFFFFFFFF
    def next(self): self.state=(1103515245*self.state+12345)&0x7FFFFFFF; return self.state
    def rand(self): return self.next()/0x7FFFFFFF
class Xorshift32:
    def __init__(self, seed=None): self.state=seed or int(time.time())&0xFFFFFFFF or 1
    def next(self):
        x=self.state; x^=(x<<13)&0xFFFFFFFF; x^=x>>17; x^=(x<<5)&0xFFFFFFFF
        self.state=x; return x
    def rand(self): return self.next()/0xFFFFFFFF
class LFSR:
    def __init__(self, seed=0xACE1, taps=(16,14,13,11)):
        self.state=seed; self.taps=taps
    def next(self):
        bit=0
        for t in self.taps: bit^=(self.state>>t-1)&1
        self.state=((self.state>>1)|(bit<<15))&0xFFFF; return self.state
def chi_square(rng, n=10000, bins=10):
    counts=[0]*bins
    for _ in range(n): counts[int(rng.rand()*bins)%bins]+=1
    expected=n/bins
    return sum((c-expected)**2/expected for c in counts)
def cli():
    for name, rng in [("LCG",LCG(42)),("Xorshift32",Xorshift32(42))]:
        vals=[rng.rand() for _ in range(10)]
        chi=chi_square(type(rng)(42))
        print(f"  {name}: first 5 = {[round(v,4) for v in vals[:5]]}, χ²={chi:.2f}")
if __name__=="__main__": cli()
