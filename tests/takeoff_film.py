# films the real game's takeoffs, frame by frame: takeoff_film.py <build> <out.mp4> cock:0 bear:3 rac:rescue ...   (kind : mission number from 0, or rescue / convoy)
import sys,subprocess,base64,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
async def main():
    D,out,L=sys.argv[1],sys.argv[2],sys.argv[3:]; F=int(os.environ.get('FPS',30)); q=float(os.environ.get('Q',2))
    async with async_playwright() as p:
        b,g=await opened(p,D,lead='n1358',w=360,h=640,dpr=2); (await g.evaluate("__game.S.acc=Object.fromEntries([0,1,2,3,4,5,6,7].map(i=>[i,true]))") if os.environ.get('GOLD') else 0); await g.evaluate("window.__game.hangar()"); await g.wait_for_function("window.__game.FL.st===2",timeout=90000); print('3D ok',await g.evaluate("window.__game.FL.ok"))
        await g.evaluate("window.requestAnimationFrame=()=>0"); await g.wait_for_timeout(300); ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r {F} -i - -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -movflags +faststart {out}'.split(),stdin=subprocess.PIPE); T=[]
        for a in L:
            k,to=a.split(':'); pid={'cock':'n1358','bear':'n1189','rac':'n1654'}[k]
            u=os.environ.get('UP'); up=f'G.pilot(`{pid}`).up={{{{armor:{u[0]},engine:{u[1]},guns:{u[2]}}}}};'.replace('{{','{').replace('}}','}') if u else ''
            await g.evaluate(f"(()=>{{const G=window.__game;G.S.lead='{pid}';{up}G.FL.q={q};G.depart({to if to.isdigit() else 0},false,{'null' if to.isdigit() else f'G.jobMake(`{to}`,[G.pilot(`n1358`)])'})}})()"); n=0
            while True:
                r=await g.evaluate(f"(()=>{{const G=window.__game;if(!G.DEP)return null;G.draw();const u=document.querySelector('canvas').toDataURL('image/jpeg',.93).slice(23);const D=G.DEP,t=D.t+1/{F};if(t>=D.T-.03)return u+'|'+D.T;D.t=t;return u}})()")
                u=r.split('|'); ff.stdin.write(base64.b64decode(u[0])); n+=1
                if len(u)>1: T.append((k,round(n/F,3))); await g.evaluate("window.__game.stepDepart(1)"); break
        ff.stdin.close(); ff.wait(); print(T,g.errs); await b.close()
asyncio.run(main())
