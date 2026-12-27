P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:110]); s=s.replace(a,b)
def cut(a,b,new):   # replace everything from a up to (not including) b
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+new+s[j:]
def save(): open(P,'w').write(s)
