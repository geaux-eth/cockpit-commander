cd /home/claude/nt3d; export W=640
(python3 -c "
import sys;sys.argv=['x','none'];src=open('audit.py').read().split(\"if __name__\")[0];exec(src);asyncio.run(m(['Bear','Cock','Ghost','Raccoon']))" > a1.log 2>&1) &
(python3 -c "
import sys;sys.argv=['x','none'];src=open('audit.py').read().split(\"if __name__\")[0];exec(src);asyncio.run(m(['Beaver','Gecko','Gnome','Wolf']))" > a2.log 2>&1) & wait; echo ALLDONE
