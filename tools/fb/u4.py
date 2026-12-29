P='master.html'; s=open(P).read()
a="if (!ART_READY) { const sc = document.createElement('script'); sc.src = 'art.js?v=' + (window.ART_V || 1); sc.async = true; document.head.appendChild(sc) }"
assert s.count(a)==1; s=s.replace(a,"if (!ART_READY) (function ask(n) { const sc = document.createElement('script'); sc.src = 'art.js?v=' + (window.ART_V || 1) + (n ? '&r=' + n : ''); sc.async = true; sc.onerror = () => { sc.remove(); if (n > 1) NETBAD = 1; setTimeout(ask, Math.min(4000, 400 * (n + 1)), n + 1) }; sc.onload = () => { NETBAD = 0 }; document.head.appendChild(sc) })(0)")
open(P,'w').write(s)
