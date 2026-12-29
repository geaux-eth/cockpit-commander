import sys,io,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *; from PIL import Image,ImageDraw,ImageFont
N={'A':'A: The card talks','B':'B: Slides out from behind','C':'C: Plugged in by a cord','D':'D: One big radio'}; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',38); OUT='/home/claude/r8/send/'
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,'/home/claude/rad/b',lead='n1358',w=390,h=693,dpr=2); await g.evaluate(open('/home/claude/rad/rv2.js').read())
        await g.evaluate("""()=>{const G=window.__game,S=G.S;S.stage=0;S.basics=1;window.requestAnimationFrame=()=>0;G.hangar();G.launch(0);for(let i=0;i<60*12;i++){G.F.crew.forEach(c=>c.hp=c.max*.7);G.step(1/60)}}""")
        ff=subprocess.Popen(('ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -movflags +faststart '+OUT+'_t.mp4').split(),stdin=subprocess.PIPE)
        for M in 'ABCD':
            await g.evaluate("M=>{window.__MODE=M;window.__game.clearRadio();for(let i=0;i<60;i++)window.__game.step(1/60)}",M)
            for f in range(200):
                await g.evaluate("""f=>{const G=window.__game;if(f===24)G.say("They're coming in fast. Keep moving and stay off their noses.");for(let i=0;i<2;i++){G.F.crew.forEach(c=>c.hp=c.max*.7);G.step(1/60)}G.draw()}""",f)
                im=Image.open(io.BytesIO(await g.screenshot(type='jpeg',quality=92))).convert('RGB'); o=Image.new('RGB',(780,1460),(247,235,205)); o.paste(im,(0,74)); ImageDraw.Draw(o).text((390,37),N[M],fill=(43,26,16),font=F,anchor='mm'); q=io.BytesIO(); o.save(q,'JPEG',quality=92); ff.stdin.write(q.getvalue())
                if f in (30,34,38,40,46,130,196): o.crop((0,900,780,1460)).save(f'/home/claude/rad/f_{M}_{f}.png')
        ff.stdin.close(); print('ff',ff.wait(),g.errs[:2]); await b.close()
asyncio.run(main())
import os; os.replace(OUT+'_t.mp4',OUT+'radio-message-ideas.mp4')
fs=(34,38,46,196); o=Image.new('RGB',(390*4,280*4))
for y,M in enumerate('ABCD'):
    for x,f in enumerate(fs): o.paste(Image.open(f'/home/claude/rad/f_{M}_{f}.png').resize((390,280)),(x*390,y*280))
o.save('/home/claude/rad/motion.png')
ims=[Image.open(f'/home/claude/rad/{M}.png').convert('RGB') for M in 'ABCD']; w=ims[0].width; h0=int(ims[0].height*.68); ch=ims[0].height-h0; f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',46); o=Image.new('RGB',(w,(ch+92)*4),(247,235,205)); d=ImageDraw.Draw(o)
for i,(M,im) in enumerate(zip('ABCD',ims)): y=i*(ch+92); d.text((30,y+46),N[M],fill=(43,26,16),font=f2,anchor='lm'); o.paste(im.crop((0,h0,w,im.height)),(0,y+92))
o.save(OUT+'radio-message-ideas.png')
