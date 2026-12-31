from PIL import Image
s=Image.open('/tmp/sky3.png').convert('RGBA'); o=Image.new('RGBA',(1600,1500)); o.paste(s.crop((0,0,800,1500)),(0,0)); o.paste(s.crop((0,1500,800,3000)),(800,0))
for n,x,y in(('i3',290,560),('i5',620,300),('i4',640,900),('i1',180,1240),('i0',1100,500),('i2',1300,1000),('i6',900,1250)): i=Image.open(f'/tmp/isl_{n}.png'); o.alpha_composite(i,(max(0,x-i.width//2),max(0,y-i.height//2)))
o.convert('RGB').save('/tmp/mix.jpg',quality=90)
