from look import *
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto(f'http://127.0.0.1:{sv.server_port}/t.html'); await g.wait_for_function('window.ready')
        A=['Cock','p/1358.png','p/3590.png',[90],560,json.dumps('Cock Pilot Hat'),dict(Eyes='Cock Angry',Mouth='Frown',Outfit='Cock T-Shirt Green')]
        async def save(n,yaw,pre=''):
            u=await g.evaluate("([y,pre])=>{ const F=f; if(pre) (new Function('f',pre))(F); F.draw(y); return c.toDataURL() }",[yaw,pre]); Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').save(f'/home/claude/cockpit-commander/how-it-works/i/{n}.webp',quality=88)
        await g.evaluate('a=>shot(...a)',A)
        await save('f_side',90); await save('f_back',180); await save('f_q',135)
        await save('f_paint',90,"f._lw=f.lw; f.lw=0.001; f.q.uniforms.lw.value=0.001;")
        await save('f_parts',90,"f.lw=f._lw; const P=[[.93,.42,.38],[.98,.78,.3],[.42,.72,.46],[.36,.62,.9],[.72,.5,.86],[.95,.6,.76],[.5,.82,.82],[.86,.86,.5],[.62,.62,.68]]; let i=0; for(const m of f.parts){ if(m.userData.p.card) continue; const u=m.userData.fm.uniforms; u.plain.value=1; u.bands.value.forEach(b=>b.set(0,0,0,0)); u.base.value.set(...P[i++%P.length]) }")
        await save('f_clay',90,"for(const m of f.parts){ if(m.userData.p.card) continue; m.userData.fm.uniforms.base.value.set(.9,.89,.86) }")
        await b.close()
asyncio.run(m())
