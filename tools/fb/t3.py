# Dec 29, 10:39 am: the three lines after the practice strike, GEAUX's pick (set A) with his own Bear line
P='master.html'; s=open(P).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
R('{ cock: "Well done! After every strike, our guns fire faster.", bear: "Well done! Our ground crew always fires twice.", rac: "Well done! Every strike patches up your aircraft, too." }','{ cock: "With a Cock in the lead, your guns fire faster after every strike.", bear: "With a Bear in the lead, you get extra ground crew support.", rac: "With a Raccoon in the lead, every strike repairs your aircraft." }')
R("Waiting for GEAUX's OK on the words","GEAUX approved the words Dec 29, 10:39 am: don't change them")
open(P,'w').write(s)
