P='master.html'; s=open(P).read(); a="cx.rect(bx + 7, top - 40, 80, hh + 40 - 7); cx.clip(); cx.drawImage(orpImg, bx + 8, top + hh - 7 - ph, 64, ph)"
assert s.count(a)==1; s=s.replace(a,"cx.rect(bx + 4.5, top - 40, 80, hh + 40 - 4.2); cx.clip(); cx.drawImage(orpImg, bx + 7, top + hh - 4.2 - ph, 64, ph)"); open(P,'w').write(s)
