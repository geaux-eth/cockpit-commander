import asyncio,base64,sys,subprocess; from playwright.async_api import async_playwright; import pvshoot as S
a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
async def m():
    async with async_playwright() as p:
        B,g=await S.page(p,1.5); f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=720:1280:flags=lanczos,format=yuv420p','-c:v','libx264','-crf','17','-preset','fast','/tmp/tmp_'+out],stdin=subprocess.PIPE)
        for i in range(a,b): d=await g.evaluate('a=>shot(...a)',['pvClip',i/30,.93]); f.stdin.write(base64.b64decode(d.split(',')[1]))
        f.stdin.close(); print(f.wait(),out); await B.close()
asyncio.run(m())
