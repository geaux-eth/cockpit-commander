import g_lib as G, base64
u=lambda t:'data:video/mp4;base64,'+base64.b64encode(open(f'/home/claude/cockpit-commander/art/clips/fly_{t}.mp4','rb').read()).decode()
i=G.s.index('const FLY = {'); j=G.s.index('\n',i); G.s=G.s[:i]+'const FLY = {'+', '.join(f'{t}: "{u(t)}"' for t in('cock','bear','rac'))+'};'+G.s[j:]; G.save()
