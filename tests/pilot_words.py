# our pilots are pilots, never he, him, his, she or her (GEAUX, Dec 28). Lists every such word inside the game's own strings, less the ones that are about somebody else. pilot_words.py [file]
import re,sys
s=re.sub(r"data:[a-z]+/[a-z0-9.+-]+;(?:anim=1;)?base64,[A-Za-z0-9+/=]+","D",open(sys.argv[1] if len(sys.argv)>1 else "/home/claude/cockpit-commander/master.html").read()); s=s[s.index("const TEST_SQUAD"):]
OK=("The Robot Gnome. He transforms","Here he comes","the Mage himself. His shield","The Dark Mage! Watch his shield","His shield only breaks","He's a jet","He's walking on the ground","Everything he's got","Earn his wings","His wings go in your cabinet","His words are","Dodge him until","His wings\"")   # the Mage, the Robot Gnome and the clans' aces, in GEAUX's words
W=re.compile(r"\b(he|him|his|himself|he's|he'll|he'd|she|she's|her|hers|guys?|man|men|boys?|sir|airman|gunman)\b",re.I); n=0
for l in s.split("\n"):
    if l.strip().startswith("//"): continue
    l=re.sub(r"(?<=[;})\s])\s*//\s.*$","",re.sub(r"/\*.*?\*/","",l))
    for m in re.finditer(r"'(?:[^'\\\n]|\\.)*'|\"(?:[^\"\\\n]|\\.)*\"|>[^<>{}`]*<",l):
        for w in W.finditer(m[0]):
            c=m[0][max(0,w.start()-60):w.end()+50]
            if not any(o in m[0] for o in OK) and (" " in m[0].strip("'\"<> ")): print("PILOT WORD:",c); n+=1
print("pilot words:",n)
