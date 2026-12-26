# Photographs every screen of the live build at phone size and prints every word on it. Usage: all_screens.py <folder with index.html> <out folder>
import asyncio, sys, os, threading, functools, http.server, json
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
SV=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=sys.argv[1])); threading.Thread(target=SV.serve_forever,daemon=True).start(); OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); errs=[]; T={}
        async def fresh():
            c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True); g=await c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); await g.goto(f'http://127.0.0.1:{SV.server_port}/index.html'); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=60000); await g.wait_for_timeout(1200); return g
        async def snap(g,n,full=False):
            await g.wait_for_timeout(700); await g.screenshot(path=f'{OUT}/{n}.png'); T[n]=(await g.evaluate("[...document.querySelectorAll('body *')].filter(e=>e.children.length===0&&e.textContent.trim()&&e.offsetParent&&!['SCRIPT','STYLE'].includes(e.tagName)).map(e=>e.textContent.trim()).join(' | ')"))[:900]
            h=await g.evaluate("(()=>{let m=0;for(const e of document.querySelectorAll('*'))if(e.scrollHeight>e.clientHeight+8&&getComputedStyle(e).overflowY!=='visible'&&e.clientHeight>200)m=Math.max(m,e.scrollHeight-e.clientHeight);return m})()")
            if h: T[n]+=f'   [scrolls {h}px more]'
        async def click(g,s):
            try: await g.click(s,timeout=2500,force=True); return True
            except Exception as e: T['MISSING '+s]=str(e)[:80]; return False
        g=await fresh(); await snap(g,'01_title'); await click(g,'[data-act=titleGo]'); await g.wait_for_timeout(1500); await snap(g,'01b_film'); await click(g,'[data-act=filmSkip]'); await g.wait_for_timeout(3000); await snap(g,'02_brief_room')
        await g.evaluate("window.__game.briefSel('n1189')"); await g.wait_for_timeout(3500); await snap(g,'03_confirm'); await click(g,'[data-act=pickLeader][data-id=n1189]'); await snap(g,'04_names'); await g.fill('#sqn','Eastway Aces'); await click(g,'[data-act=confirmNames]'); await g.wait_for_timeout(1500); await snap(g,'05_hangar_a')
        await g.evaluate("window.__game.goSel(1)"); await g.wait_for_timeout(1800); await snap(g,'06_hangar_b')
        await g.evaluate("(()=>{const e=[...document.querySelectorAll('*')].find(e=>e.scrollHeight>e.clientHeight+20&&getComputedStyle(e).overflowY!=='visible'&&e.clientHeight>150);if(e)e.scrollTop=9999})()"); await snap(g,'07_hangar_scrolled')
        await g.evaluate("window.__game.goSel(2)"); await g.wait_for_timeout(1800); await snap(g,'07b_hangar_c'); await click(g,'#hzB'); await g.wait_for_timeout(900); await snap(g,'07c_hangar_c_far'); await click(g,'[data-act=fileOpen]'); await g.wait_for_timeout(600)
        if await click(g,'[data-act=workshop]'):
            await g.wait_for_timeout(900); await snap(g,'08_workshop')
            if await click(g,'[data-act=wsSlot]'): await g.wait_for_timeout(1300); await snap(g,'09_workshop_slot')
            await g.evaluate("(()=>{const e=document.querySelector('[data-act=hangar]');if(e)e.click()})()"); await g.wait_for_timeout(1000)
        await g.evaluate('window.__game.goSel(-1)'); await g.wait_for_timeout(1500)
        if await click(g,'[data-act=office]'):
            await g.wait_for_timeout(1800); await snap(g,'10_office_wall1')
            await click(g,'[data-act=owNext]'); await g.wait_for_timeout(1400); await snap(g,'11_office_map'); await click(g,'[data-act=owNext]'); await g.wait_for_timeout(1400); await snap(g,'12_office_fame')
            await g.evaluate("(()=>{const e=document.querySelector('[data-act=leaveOffice]');if(e)e.click()})()"); await g.wait_for_timeout(1800)
        await g.evaluate("window.__game.S.deployed=['n1358','n1189','n1654'];window.__game.hangar()"); await g.wait_for_timeout(900)
        await g.evaluate('window.__game.goSel(0)'); await g.wait_for_timeout(1500)
        if await click(g,'[data-act=mc]'): await g.wait_for_timeout(3500); await snap(g,'13_mission_briefing')
        await g.evaluate("window.__game.S.basics=true;window.__game.launch(0)"); await g.wait_for_timeout(2500); await snap(g,'14_takeoff')
        await g.evaluate("()=>{const g=window.__game;for(let i=0;i<60*60;i++){g.F.inv=1;g.step(1/60)}}"); await snap(g,'15_flight')
        await g.evaluate("()=>{const g=window.__game;g.F.trayWant=1;g.tray(true)}"); await snap(g,'16_swap_tray'); await g.evaluate("()=>{const g=window.__game;g.tray(false);g.swapTo((g.F.cur+1)%3)}"); await g.wait_for_timeout(200); await snap(g,'17_swap_callout')
        await g.keyboard.press('Escape'); await g.wait_for_timeout(400); await snap(g,'18_pause'); 
        if await g.evaluate("window.__game.state")!='paused': await g.keyboard.press('p'); await g.wait_for_timeout(400); await snap(g,'18_pause')
        await g.evaluate("(()=>{const e=document.querySelector('[data-act=resume]');if(e)e.click()})()"); await g.wait_for_timeout(300)
        await g.evaluate("()=>{const g=window.__game;for(let i=0;i<60*105&&!(g.boss&&g.boss.t>4);i++){g.F.inv=1;g.step(1/60)}}"); await snap(g,'19_boss')
        await g.evaluate("window.__game.endMission('clear')"); await g.wait_for_timeout(1500); await snap(g,'20_debrief_win')
        await g.evaluate("window.__game.S.basics=true;window.__game.launch(0)"); await g.wait_for_timeout(800); await g.evaluate("()=>{const g=window.__game;for(let i=0;i<60*20;i++){g.F.inv=1;g.step(1/60)}g.endMission('fail')}"); await g.wait_for_timeout(1200); await snap(g,'21_debrief_fail')
        await g.evaluate("window.__game.S.basics=true;window.__game.launch(0)"); await g.wait_for_timeout(500); await g.evaluate("window.__game.endMission('quit')"); await g.wait_for_timeout(900); await snap(g,'22_debrief_quit')
        g=await fresh(); await g.evaluate("window.__game.visitorHome()"); await g.wait_for_timeout(1200); await snap(g,'23_visitor')
        await g.evaluate("window.__game.launchSchool()"); await g.wait_for_timeout(1500); await snap(g,'24_school'); await g.evaluate("window.__game.endMission('clear')"); await g.wait_for_timeout(1000); await snap(g,'25_school_debrief')
        for k,v in T.items(): print(k,'::',v)
        print('ERRORS',errs[:4]); await b.close()
asyncio.run(main())
