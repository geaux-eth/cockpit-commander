# the new painted wood is Gloomwater's ground everywhere: dogfight, patrol, Night Raid (gloom.webp), its airfield (field5) and where Ground Crew holds it (hold5). gw0 loops on itself
import shutil,sys,runpy
O='/home/claude/cockpit-commander/art/grounds/'; shutil.copy(O+'gw0.webp',O+'gloom.webp'); sys.argv=['grounds.py','NONE_']
src=open('/home/claude/cockpit-commander/tools/grounds/grounds.py').read(); src=src[:src.rindex('for k in (sys.argv')]; g={'__name__':'g','__file__':'/home/claude/cockpit-commander/tools/grounds/grounds.py'}; exec(src,g)
g['KIND'][5]=('slab','gloom',['#5b5a72','#66657e','#727089'],'#434258','#cfc8dc','#23222f'); g['field'](5)
import cv2; w=cv2.imread(O+'gw0.webp').astype('float32'); g['gloom']=lambda: g['out'](w,'gloom'); g['HOLD'][5]=('gloom',['#5d544f','#6d6059','#7c6d61'],'#2a2c3a',.0); g['holdN'](5,{5:int(sys.argv[2]) if len(sys.argv)>2 else 0})
