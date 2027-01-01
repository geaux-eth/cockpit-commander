L=[('dreadnought','DREADNOUGHT','Agarica','A heavy march. Low brass, timpani, slow and sure of itself.'),
('timberwatch','THE FORTRESS','Timberwatch','Log drums and galloping strings.'),
('drakken','DRAKKEN','The Frozen Daggers','The beat is an oar stroke. Horns over big, deep drums.'),
('warpath','WARPATH','Crying Sun Canyon','A train at full speed, whistle included.'),
('tonitrus','TONITRUS','Aetheris','A huge pipe organ, in three.'),
('doomtooth','DOOMTOOTH','Gloomwater','Low and patient, then it lets go.'),
('secretweapon','THE SECRET WEAPON','Prodesta','The Dark Mage&rsquo;s own tune from his opening, turned into a war machine.')]
rows=''.join(f'<li><button data-k="{k}" aria-label="Play {n}"><img src="a/{k}.jpg" alt="" width="96" height="96"><span class="t"><b>{n}</b><i>{p}</i><small>{d}</small><span class="bar"><span></span></span></span><span class="k">PLAY</span></button></li>' for k,n,p,d in L)
open('/home/claude/mus/page/index.html','w').write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Squad Leader boss music</title><style>
@font-face{font-family:T;src:url(a/typed.woff2)}@font-face{font-family:B;src:url(a/body.woff2)}@font-face{font-family:S;src:url(a/panel.woff2)}
:root{color-scheme:light}*{box-sizing:border-box}body{margin:0;background:#4b5a58;color:#2c241b;font:17px/1.4 B,system-ui,sans-serif;padding:28px 14px 60px}
main{max-width:620px;margin:0 auto}h1{font:400 34px/1.1 T,serif;color:#f1e6cb;margin:0 0 8px}p{color:#e3dcc8;margin:0 0 20px}
ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}button{all:unset;box-sizing:border-box;width:100%;display:grid;grid-template-columns:96px 1fr auto;gap:14px;align-items:center;background:#f1e6cb;border:3px solid #2c241b;border-radius:8px;padding:10px;cursor:pointer;-webkit-tap-highlight-color:transparent}
button:focus-visible{outline:3px solid #e9b949;outline-offset:3px}img{display:block;border:2px solid #2c241b;border-radius:4px;object-fit:cover}
.t{min-width:0;display:block}b{display:block;font:400 21px/1.15 T,serif}i{display:block;font-style:normal;color:#8c3a2b;font-size:15px}small{display:block;font-size:15px;color:#54493a;margin-top:3px}
.bar{display:block;height:7px;margin-top:7px;background:#2c241b;border-radius:4px;overflow:hidden;visibility:hidden}.bar span{display:block;height:100%;width:0;background:#d9a036}
.on .bar{visibility:visible}.k{font:400 16px/1 S,sans-serif;background:#e9b949;border:2px solid #2c241b;border-radius:6px;padding:12px 0;width:66px;text-align:center}.on .k{background:#e6dabb}
@media(max-width:430px){button{grid-template-columns:72px 1fr}img{width:72px;height:72px}.k{grid-column:1/-1;width:100%}}
</style></head><body><main><h1>Boss music</h1><p>One for each boss. In the game, each one repeats for as long as the fight lasts.</p><ul>'''+rows+'''</ul></main><script>
const au=new Audio();au.preload='none';let on=null;const off=()=>{if(on){on.classList.remove('on');on.querySelector('.k').textContent='PLAY';on=null}};
document.querySelectorAll('button').forEach(b=>b.onclick=()=>{const same=on===b;au.pause();off();if(same)return;on=b;b.classList.add('on');b.querySelector('.k').textContent='STOP';au.src='a/'+b.dataset.k+'.mp3';au.play().catch(off)});
au.onended=off;au.ontimeupdate=()=>{if(on&&au.duration)on.querySelector('.bar span').style.width=100*au.currentTime/au.duration+'%'};
</script></body></html>''')
