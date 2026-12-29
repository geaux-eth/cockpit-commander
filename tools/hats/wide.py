import base64,hats4 as H
from draw import svg
D=H.D4.replace
b=base64.b64encode(open('wide.png','rb').read()).decode(); o=f'<image xlink:href="data:image/png;base64,{b}" width="1500" height="1160"/>'
for (x,y),k in (((257,751),'light'),((387.7,751),'dark')):
    G=f'translate({x*2},{(y-414)*2+2}) scale(.5)'
    o+=f'<g transform="translate(9,12)" opacity=".28"><g transform="{G}"><path d="{H.cr(H.BODY)}"/><path d="{H.cr(H.BAND)}"/></g></g><g transform="{G}" filter="url(#hand)">{H.hat4(k)}</g>'
svg('wide_out',1500,1160,o,H.D4)
