# puts tools/desk/desk.js back into master.html
s=open('/home/claude/cockpit-commander/tools/desk/desk.js').read(); m='/home/claude/cockpit-commander/master.html'; M=open(m,encoding='utf-8').read(); a=M.index("/* ---- the desk in the Ops Room"); b=M.index("\n/* ---- shared ---- */\n",a); open(m,'w',encoding='utf-8').write(M[:a]+s+M[b:])
