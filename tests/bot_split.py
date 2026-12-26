import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/deploytest/index.html'); await pg.wait_for_timeout(400); await pg.click('[data-act=titleGo]', force=True); await pg.wait_for_timeout(300); await pg.click('[data-act=filmSkip]', force=True); await pg.wait_for_timeout(500)
        await pg.wait_for_function('window.__game && window.__game.artReady', timeout=60000); await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(300)
        print(await pg.evaluate('''()=>{const g=window.__game;g.S.basics=true;g.launch(0);g.F.t=155;for(let i=0;i<60*6;i++){g.F.inv=1;g.step(1/60)}
          const out={};for(const [frac,secs] of [[1,4],[.55,7],[.2,7]]){const bs=g.boss;bs.hp=bs.maxhp*frac;const seen={};
           for(let i=0;i<60*secs;i++){g.F.inv=1;g.F.fireT=9;g.F.form=0;g.step(1/60);for(const x of g.eb)seen[x.kind]=(seen[x.kind]||0)+1}
           out[frac]=seen} return out}'''), errs)
        await b.close()
asyncio.run(main())
