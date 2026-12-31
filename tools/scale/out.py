from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/home/claude/fonts/saira.ttf',58); L={'N':'NOW','A':'A  FLYING LOW','B':'B  MIDDLE','C':'C  FLYING HIGH'}
for k,t in (('a','Canyon scale.jpg'),('b','WARPATH scale.jpg')):
    w,h,b,g=780,1386,92,16; o=Image.new('RGB',(w*2+g,(h+b)*2+g),'#17181c'); d=ImageDraw.Draw(o)
    for i,n in enumerate('NABC'):
        x,y=i%2*(w+g),i//2*(h+b+g); im=Image.open(f'/tmp/S{n}/{k}.png').convert('RGB').resize((w,h),1); o.paste(im,(x,y+b)); d.text((x+w/2,y+b/2),L[n],font=F,fill='#f0b63a' if n!='N' else '#c9c3b4',anchor='mm')
    o.save('/home/claude/'+t,quality=90)
for n in 'ABC':
    i=Image.new('RGB',(608,76),'#17181c'); ImageDraw.Draw(i).text((304,38),L[n],font=F.font_variant(size=46),fill='#f0b63a',anchor='mm'); i.save(f'/tmp/lab{n}.png')
