"""The test computes the full noisy terminal likelihood for short examples, verifies the overlap formula for repeated masks and checks the depth-dependent truncation order."""
from itertools import product
from math import log

q = .16
A = 1+(1-2*q)**2/(q*(1-q))
masks = [{0,1}, {1,2}, {2}, set()]
def prob(x,s):
    p = 1.
    for j,b in enumerate(x):
        p *= q if b != (j in s) else 1-q
    return p
observed = 0.
for x in product((0,1),repeat=3):
    p = prob(x,set())
    alt = sum(prob(x,s) for s in masks)/len(masks)
    observed += (alt-p)**2/p
expected = sum(A**len(a&b)-1 for a in masks for b in masks)/len(masks)**2
assert abs(observed-expected)<1e-12
assert expected > 0
for n in (8,64,1024):
    for d in range(1,n+1):
        r = n/d
        k = int(log(r)/(2*log(A)))
        assert A**k <= r**.5+1e-12
        assert (k+1)*(2*log(A)+log(2)) >= log(1+r)
print("OK")
