from math import sqrt
def walk(p,q,t):
    if t==8 or not .25<=q/p<=4:
        return sqrt(p*q),0.,(p+q if not .25<=q/p<=4 else 0.)
    a,b=(.3,.6) if q>=p else (.5,.2)
    l=walk(p*a,q*b,t+1)
    r=walk(p*(1-a),q*(1-b),t+1)
    loss=sqrt(p*q)*(1-sqrt(a*b)-sqrt((1-a)*(1-b)))
    return l[0]+r[0],l[1]+r[1]+loss,l[2]+r[2]
aff,loss,cross=walk(1.,1.,0)
assert abs(1-aff-loss)<1e-12 and 0<cross<=10*loss
print("Stopped affinity and crossing bound passed")
