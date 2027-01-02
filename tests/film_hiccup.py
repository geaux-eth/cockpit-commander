# a device that hiccups in the middle of a boss's movie: the sound must run straight through, and the picture catch up. film_hiccup.py <build> <boss>
import sys; src=open('/home/claude/cockpit-commander/tests/boss_arrival.py').read(); i=src.index('        for n in (1,2):'); B2=sys.argv[2]; sys.argv=[sys.argv[0],sys.argv[1],'/tmp/hic',B2]
code=src[:i]+'''        await g.add_init_script("(()=>{const s=AudioBufferSourceNode.prototype.start;window.__st=[];AudioBufferSourceNode.prototype.start=function(...a){if(this.buffer&&this.buffer.duration>12&&this.buffer.duration<45&&!this.loop)__st.push([+this.buffer.duration.toFixed(1),+(a[1]||0).toFixed(2)]);return s.apply(this,a)}})()")
        await g.goto(f'http://127.0.0.1:{sv.server_port}/test/index.html?job={WHO}&who=rac'); await g.wait_for_selector('[data-act=loadGo]',timeout=90000); await g.click('[data-act=loadGo]')
        await g.wait_for_selector('#film video',timeout=90000)
        for k in range(26):
            await asyncio.sleep(.5)
            if k in (4,9,14): await g.evaluate("()=>{const v=document.querySelector('#film video');v.pause=v.pause;const t=performance.now();while(performance.now()-t<500);v.currentTime=Math.max(0,v.currentTime-.35)}")
            q=await st(); print(q[7:9],await g.evaluate("()=>{const v=document.querySelector('#film video');return v?+v.playbackRate.toFixed(2):0}"),await g.evaluate('__st'))
        print('errors',er[:3]); await b.close()
asyncio.run(main())
'''
exec(compile(code,'x','exec'))
