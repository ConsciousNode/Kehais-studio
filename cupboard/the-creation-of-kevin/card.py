# The fresco as a card. Sextant's idea: one line on the inside, and leave the rest blank.
import base64
from playwright.sync_api import sync_playwright
from mark3 import *
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
font=b64('/home/claude/kehais-studio/cupboard/patrick-hand.woff2');pic=b64('the-creation-of-kevin.jpg')
html=f'''<!DOCTYPE html><title>The Creation of Kevin, a card</title><style>@font-face{{font-family:PH;src:url(data:font/woff2;base64,{font})}}@page{{size:8.5in 11in;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:PH;color:{INK}}}
.s{{width:8.5in;height:11in;position:relative;page-break-after:always;overflow:hidden}}.s:last-child{{page-break-after:auto}}.h{{position:absolute;left:0;width:8.5in;height:5.5in;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.t{{top:0}}.b{{bottom:0}}</style>
<div class="s"><div class="h t" style="transform:rotate(180deg);justify-content:flex-end;padding-bottom:.55in;font-size:12pt;line-height:1.35;text-align:center">{svg(kev(pose=UP,item=brush),50,78)}<div style="margin-top:.1in">The Creation of Kevin<br>After Michelangelo. Idea by SD Pixie Rapp, painted by Kehai Interim.<br>Card by Sextant's suggestion. December 2026.</div></div>
<div class="h b"><img src="data:image/jpeg;base64,{pic}" style="width:7.5in;display:block"></div></div>
<div class="s"><div class="h b" style="font-size:25pt">Nobody’s touched the snoot yet.</div></div>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.set_content(html);g.wait_for_timeout(500);g.pdf(path='the-creation-of-kevin-card.pdf',prefer_css_page_size=True,print_background=True);b.close()
