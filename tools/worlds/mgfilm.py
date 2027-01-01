# mgfilm.py <world> <seconds> <out.mp4> <w x h> : one shot of Prodesta's opening, 30 a second
import asyncio,base64,sys,subprocess; from playwright.async_api import async_playwright; import pvshoot as S
n,d,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]
async def m():
    async with async_playwright() as p:
        B,g=await S.page(p,1.5); f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(round(d*30)): q=await g.evaluate('a=>shot(...a)',[n,i/30,.94]); f.stdin.write(base64.b64decode(q.split(',')[1]))
        f.stdin.close(); print(f.wait(),out); await B.close()
asyncio.run(m())
