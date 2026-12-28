"""CC0. Controlled exact-reconstruction failure boundary probe."""
import hex_gradient_probe as base
from math import isclose
def frame(scene,t):
    n=int(scene)
    p=[]
    for y in range(base.H):
        for x in range(base.W):
            tile=(y//4)*8+x//4
            v=(x*31+y*17+(t*29 if tile<n else 0))%256
            p.append((v,(v+53)%256,(v+121)%256))
    return p
base.frame=frame
print('active_tiles | update_fraction | adaptive_bytes | fixed_bytes | overhead_or_reduction_percent | MAE | formula_matches')
for n in (0,1,8,16,32,48,60,62,63,64):
    a=base.run(str(n),'adaptive',1,8,1,0,0,0)
    f=base.run(str(n),'fixed',1,8,1)
    total=64*base.T; updates=64+(base.T-1)*n
    expected=(total+updates*(2+16*3*8))/8
    match=isclose(a[0],expected); assert match and a[1]==0 and f[1]==0
    print(n,round(updates/total,6),a[0],f[0],round(100*(a[0]/f[0]-1),4),a[1],match,sep=' | ')
