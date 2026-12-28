# GEAUX, Dec 28 (11:00 am): Raid is STRIKE BASE, Theft is NIGHT RAID. In the code they stay 'raid' and 'theft' (saves use them).
p='master.html'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("raid: 'Raid', theft: 'Theft' }","raid: 'Strike Base', theft: 'Night Raid' }")
r("raid: 'RAID', theft: 'THEFT' }","raid: 'STRIKE BASE', theft: 'NIGHT RAID' }")
r("'Bomb: capture the bomber in a raid.'","'Bomb: capture the bomber in Strike Base.'")
r("'Rotor: steal the helicopter.'","'Rotor: steal the helicopter in Night Raid.'")
r("   RAID: bomb the whole airfield","   STRIKE BASE (k 'raid'): bomb the whole airfield")
r("THEFT: slip past the searchlights","NIGHT RAID (k 'theft'): slip past the searchlights")
r("/* ---- the theft ---- */","/* ---- Night Raid (k 'theft') ---- */")
r("(rescue|convoy|duel|dogfight|gold|raid|theft|patrol)\\b/) || [])[1]?.replace('dogfight', 'duel')","(rescue|convoy|duel|dogfight|gold|raid|theft|strikebase|nightraid|patrol)\\b/) || [])[1]?.replace('dogfight', 'duel').replace('strikebase', 'raid').replace('nightraid', 'theft')")
open(p,'w',encoding='utf-8').write(s)
