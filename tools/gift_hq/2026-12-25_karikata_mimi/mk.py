import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1]
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page()
  pg.goto('file://'+d+'/sheet.html'); pg.wait_for_timeout(500)
  pg.pdf(path=d+'/karikata_mimi_v1.pdf',width='210mm',height='297mm',scale=0.32,print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'})
  b.close()
