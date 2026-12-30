# the Warden titles against a stand-in for Nibble This (its page, its address, its rules): titles.py <build> <out folder>
import asyncio,sys,json,os,mimetypes; from playwright.async_api import async_playwright
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); NT='https://www.nibblethis.wtf'; GH='https://geaux-eth.github.io/cockpit-commander/test/'
HOST='''<!doctype html><body style="margin:0;background:#222"><iframe id=f style="border:0;width:100vw;height:100vh"></iframe><script>
const IDS=['agarica','timberwatch','frozen-daggers','crying-sun-canyon','aetheris','gloomwater','prodesta','vortex'],DAY=864e5,NOW=Date.now();window.H={};window.log=[];window.mute=false;window.declared=true;window.last=0;window.fast=0;
const face=n=>'https://www.nibblethis.wtf/api/asset?kind=pfp&id='+n+'&w=320';
H['agarica']={name:'Player One',face:face(118),score:21400,at:NOW-3.2*DAY};H['timberwatch']={name:'A_Really_Long_Player_Name_Here',face:face(339),score:148250,at:NOW-12*DAY};H['gloomwater']={name:null,face:null,score:9100,at:NOW-3e6};
const out=()=>({type:'nibbles-titles',titles:declared?IDS.map(id=>{const h=H[id];return{id,label:id,order:'high',holder:h?{name:h.name||'A player',face:h.face,you:!!h.you,score:h.score,since:new Date(h.at).toISOString(),days:Math.floor((Date.now()-h.at)/DAY)}:null,longest:id==='timberwatch'?{name:'Player Two',face:face(573),days:41}:h?{name:h.name||'A player',days:Math.floor((Date.now()-h.at)/DAY)}:null}}):[]});
const say=m=>f.contentWindow.postMessage(m,'*');
addEventListener('message',e=>{const d=e.data;if(!d||!d.type)return;if(d.type==='nibbles-titles?')say(out());if(d.type!=='nibbles-event')return;log.push(d.ev);const t=performance.now();if(t-last<1000)fast++;last=t;if(mute)return;
 if(d.ev.type==='title'){const v=d.ev,h=H[v.id];let r;if(!h||(!h.you&&v.score>h.score)){H[v.id]={name:'GEAUX',you:true,face:face(1358),score:v.score,at:Date.now()};r='took'}else if(h.you){if(v.score>h.score)h.score=v.score;r='kept'}else r='short';const q=H[v.id];setTimeout(()=>{say({type:'title',...{type:'nibbles-event-ok'},id:d.id,result:r,holder:{name:q.name||'A player',score:q.score,you:!!q.you,since:new Date(q.at).toISOString()}});say(out())},window.slow||150)}else setTimeout(()=>say({type:'nibbles-event-ok',id:d.id,score:d.ev.score}),100)});
f.src='%s';</script>'''%(GH+'index.html')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=await b.new_context(viewport={'width':390,'height':693},device_scale_factor=2,has_touch=True); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200]))
        async def h(r):
            u=r.request.url
            if u.startswith(GH):
                f=D+'/'+u[len(GH):].split('?')[0]; await r.fulfill(path=f,content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if os.path.isfile(f) else await r.fulfill(status=404)
            elif u.startswith(NT+'/api/asset'): await r.fulfill(path='/tmp/faces/'+u.split('id=')[1].split('&')[0]+'.webp',content_type='image/webp')
            elif u.startswith(NT): await r.fulfill(body=HOST,content_type='text/html')
            else: await r.abort()
        await c.route('**/*',h); await g.goto(NT+'/arcade'); 
        while len(g.frames)<2: await g.wait_for_timeout(200)
        fr=g.frames[1]; await fr.wait_for_function('window.__game&&window.__game.artReady',timeout=120000); await g.wait_for_timeout(1500)
        lead="n1358"; J=lambda js:fr.evaluate("(()=>{const G=window.__game,S=G.S;"+js+"})()"); n=[0]
        await fr.wait_for_selector('[data-act=titleGo]',timeout=60000); await fr.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(1500)
        if await fr.query_selector('[data-act=filmSkip]'): await fr.click('[data-act=filmSkip]',force=True); await g.wait_for_timeout(2500)
        print('state',await J("return [G.state,!!S&&S.pilots.map(p=>p.id).slice(0,4)]"))
        await g.wait_for_timeout(9000)
        await fr.evaluate(f"window.__game.briefSel('{lead}')"); await g.wait_for_timeout(1500); await fr.click(f'[data-act=pickLeader][data-id={lead}]',force=True); await fr.fill('#sqn','Eastway Aces'); await fr.click('[data-act=confirmNames]',force=True); await g.wait_for_timeout(1000)
        async def snap(k,w=700):
            n[0]+=1; await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{n[0]:02d}_{k}.png'); [print('LAYOUT',k,q) for q in await fr.evaluate(open('/home/claude/cockpit-commander/tests/strays.js').read().split('\n',1)[1])]
        text=lambda:fr.evaluate("(document.querySelector('[data-pg]')||{innerText:'?'}).innerText.replace(/\\s*\\n\\s*/g,' | ').slice(0,330)")
        await J("S.pilots=S.pilots.filter(p=>['n1358','n1189','n1654'].includes(p.id));S.basics=true;S.cleared={0:true,1:true,2:true,3:true,4:true,5:true};S.stage=6;G.boardGo('patrol')"); await snap('wardens'); print('LIST',await text())
        async def pat(si,sc,k,w=1500): await J(f"G.hangar();G.launch({si},false,true);const F=G.F;F.score={sc};F.downed=61;F.t=247;G.endMission('quit')"); await snap(k,w); print(k.upper(),'->',await text())
        await pat(0,9000,'short'); await g.evaluate('window.slow=1500'); await pat(0,26750,'asking',500); await snap('took',1600); print('TOOK ->',await text()); await g.evaluate('window.slow=150')
        await pat(0,20000,'kept_lower'); await pat(0,30100,'kept_better'); await pat(2,4000,'open_place'); await g.evaluate('window.mute=true'); await pat(1,200000,'no_answer',9500); await pat(0,40000,'mine_no_answer',7200); await g.evaluate('window.mute=false')
        await g.evaluate('window.mute=true;setTimeout(()=>window.mute=false,2500)'); await pat(4,5000,'second_try',6000)
        await J("G.boardGo('patrol')"); await snap('wardens_after'); print('LIST',await text()); await J("G.openMap();G.pickPlace(0)"); await snap('map',1400)
        await J("G.hangar();G.launch(3,false,true);G.F.score=777"); await fr.evaluate("0"); await g.evaluate("f.contentWindow.postMessage({type:'nibbles-closing'},'*')"); await g.wait_for_timeout(1500)
        print('sent',json.dumps(await g.evaluate('log'))); print('sent faster than one a second:',await g.evaluate('fast'),'errors',er[:4]); await b.close()
asyncio.run(main())
