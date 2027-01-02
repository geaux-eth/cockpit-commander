# track.py <world>:<seconds> ... : where our plane flies in a video's first shot, for the game to draw the player's own aircraft there
import asyncio,json,sys; from playwright.async_api import async_playwright; import pvshoot as S
async def m():
    async with async_playwright() as p:
        B,g=await S.page(p,.5); o={}
        for a in sys.argv[1:]:
            n,d,*r=a.split(':'); o[n]=await g.evaluate('a=>track(...a)',[n,float(d),int(r[0]) if r else 15]); print(n,len(o[n]['at']),o[n]['fov'],o[n]['at'][0],o[n]['at'][-1])
        json.dump(o,open('tracks.json','w'),separators=(',',':')); await B.close()
asyncio.run(m())
