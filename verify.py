"""Integer certificate for the A183452 rational generating function."""
P = [0,1,5,6,-57,-283,-345,1200,5942,7234,-11532,-57080,-67623,52803,259034,285093,-132231,-612804,-600857,181998,753306,607360,-99176,-344072,-182104,-16800,-10592,-288,2048,768,384]
Q = [1,-1,-1,-60,52,58,1393,-980,-1261,-15867,7896,12862,94858,-24304,-65529,-311194,20075,184239,567185,37876,-275562,-537480,-73800,168944,174456,8096,8768,1952,-1664,-384,-384]

def allowed(top, middle, bottom):
    for col in range(5):
        if not ((middle >> col) & 1):
            continue
        window = (7 << col) >> 1
        # The window in the middle row includes the occupied center itself.
        if sum((row & window).bit_count() for row in (top, middle, bottom)) != 4:
            return False
    return True

def verify():
    adj = [[] for _ in range(1024)]
    end = []
    for u in range(32):
        for v in range(32):
            i = 32*u+v
            for w in range(32):
                if allowed(u,v,w):
                    adj[i].append(32*v+w)
            if allowed(u,v,0):
                end.append(i)
    vec = [1]*32+[0]*992
    a = [0]  # The generating series begins at height one.
    bound = 1024+30
    for height in range(1,bound+1):
        a.append(sum(vec[i] for i in end))
        nxt = [0]*1024
        for i, targets in enumerate(adj):
            if vec[i]:
                for j in targets:
                    nxt[j] += vec[i]
        vec=nxt
    for k in range(bound+1):
        actual=sum(Q[j]*a[k-j] for j in range(min(k,30)+1))
        target=P[k] if k<len(P) else 0
        if actual!=target:
            raise ArithmeticError((k,actual,target))
    print("Passed: degrees 0..1054; states =",len(adj),
          "; edges =",sum(map(len,adj)), "; a(1)..a(5) =",a[1:6])

if __name__=="__main__":
    verify()
