import numpy as np
def wilson_interval(successes,n,z=1.96):
    if n<=0: raise ValueError('n must be positive')
    p=successes/n; den=1+z*z/n; center=(p+z*z/(2*n))/den; half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return max(0,center-half),min(1,center+half)
