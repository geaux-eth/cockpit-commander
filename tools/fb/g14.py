import g_lib as G; from g_lib import rep
rep("class=\"dlg${B && B.step === 'who' ? ' who' : ''}\"","class=\"dlg${B && B.step === 'who' && seatPilot(KINDS[B.ti]) ? ' who' : ''}\"")
rep("${B && B.step === 'who' ? `<b class=\"nm\">","${B && B.step === 'who' && seatPilot(KINDS[B.ti]) ? `<b class=\"nm\">")
rep("B.step === 'who' ? 482 :","B.step === 'who' ? (ps && ps.length ? 482 : 396) :")
G.save()
