import asyncio,json; from playwright.async_api import async_playwright; import pvshoot as S
async def m():
    async with async_playwright() as p:
        B,g=await S.page(p,.3); await g.evaluate("shot('walk',5)"); print(json.dumps(await g.evaluate("(async()=>{const m=await import('./worlds.js');const S=m.WORLDS.walk();return S.steps.map(e=>[+e[0].toFixed(3),e[3]])})()"))); await B.close()
asyncio.run(m())
