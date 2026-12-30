# Dec 29, late: (1) pictures shown a second time on a page were blank since the loading change (their files were let go after the first draw)
# (2) ranks: how to earn it moves up beside the name, so three lines fit in the box
P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep("im.onload = im.onerror = null; URL.revokeObjectURL(u); if (++ART_DONE","im.onload = im.onerror = null; if (++ART_DONE")
rep("${at(98, y + 31, 232, 11.5, `color:${got ? '#5c7a34' : '#a32a1e'}`)}","${at(238, y + 12, 90, 11.5, `text-align:right;color:${got ? '#5c7a34' : '#a32a1e'}`)}")
rep("${at(98, y + 47, 232, 12, 'white-space:normal;line-height:1.25')}>${G[i]}","${at(98, y + 34, 230, 12, 'white-space:normal;line-height:1.25')}>${G[i]}")
open(P,'w').write(s)
