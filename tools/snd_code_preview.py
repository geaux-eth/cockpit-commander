# render the code-made sounds with the browser's own oscillators, same numbers as the game's tone()/noise()
import asyncio, base64, subprocess
from playwright.async_api import async_playwright
JS='''async(k)=>{const SR=44100,ac=new OfflineAudioContext(1,SR*(k.len),SR);
const tone=(at,f1,f2,d,ty,v)=>{const o=ac.createOscillator(),g=ac.createGain();o.type=ty;o.frequency.setValueAtTime(f1,at);o.frequency.exponentialRampToValueAtTime(Math.max(20,f2),at+d);g.gain.setValueAtTime(v,at);g.gain.exponentialRampToValueAtTime(.001,at+d);o.connect(g);g.connect(ac.destination);o.start(at);o.stop(at+d)};
const noise=(at,d,v)=>{const n=ac.createBuffer(1,SR*d,SR),x=n.getChannelData(0);for(let i=0;i<x.length;i++)x[i]=(Math.random()*2-1)*(1-i/x.length)**2;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=n;g.gain.value=v;s.connect(g);g.connect(ac.destination);s.start(at)};
if(k.n==='level-up')[0,.09,.18].forEach((d,i)=>tone(.02+d,700+i*250,900+i*250,.12,'triangle',.22));
if(k.n==='brief-chime'){tone(.02,600,1200,.12,'triangle',.25);tone(.09,900,1800,.1,'triangle',.2)}
if(k.n==='typing')for(let i=0;i<34;i++)if(i%6!==5)tone(.02+i*2/46,1400+Math.random()*120-60,900,.018,'square',.025);
if(k.n==='revs')[0,1,2].forEach(g=>{const f=[72,60,48][g],v=[.12,.15,.19][g];[0,.38,.8].forEach((d,i)=>{const at=.02+g*2+d;tone(at,f*(i===2?.9:1),f*1.7,i===2?.55:.22,'sawtooth',v);noise(at,i===2?.45:.16,v*.5)})});
const b=await ac.startRendering();return btoa(String.fromCharCode(...[]))+Array.from(new Uint8Array(b.getChannelData(0).buffer)).reduce((s,c)=>s+String.fromCharCode(c),'').replace(/[^]*/,m=>btoa(m))}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page()
        for n,l in [('level-up',.6),('brief-chime',.5),('typing',1.7),('revs',5.8)]:
            raw=base64.b64decode(await pg.evaluate(JS,{'n':n,'len':l}))
            subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar','44100','-i','-','-af','volume=2.5' if n!='typing' else 'volume=14','-b:a','96k',f'snd/{n}.mp3'],input=raw); print(n,len(raw)//4/44100)
        await b.close()
asyncio.run(main())
