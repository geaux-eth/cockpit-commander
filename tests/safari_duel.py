s=open('/home/claude/w3/safari3.py').read()
s=s.replace("?job=convoy","?job=duel"); i=s.index("print(d.execute_script(")
s=s[:i]+'''print(d.execute_script("""window.requestAnimationFrame=()=>0;const G=__game;G.job('duel',3);const J=G.F.job;J.how=1.1;const t=performance.now();for(let i=0;i<60*5;i++){G.F.crew[0].hp=11;G.step(1/60)}G.bomb();for(let i=0;i<34;i++)G.step(1/60);G.draw();return [!!J.lp,J.A.st,J.A.hp,Math.round(performance.now()-t)]""")); d.save_screenshot('/tmp/sfd.png'); d.quit()
'''
exec(compile(s,'sf','exec'))
