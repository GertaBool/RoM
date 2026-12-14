from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-dev-shm-usage','--disable-gpu','--disk-cache-size=1'])
 page=b.new_page()
 e=[]
 page.on('pageerror',lambda err:e.append(str(err)))
 page.set_content(Path("../../output/Earth18.html").read_text())
 print(page.locator('#compare').inner_text()[:170],e)
 assert not e
 print(page.evaluate("""()=>{let n=0;for(let i=0;i<18;i++){el('nation').value=i;for(let t of [0,1,24,103,157,158,199,200]){el('turn').value=t;render();n++; if(document.body.innerText.includes('undefined')) throw Error('undefined');}}return n}"""))
 page.select_option('#nation','1')
 assert 'Out of play' in page.locator('#compare').inner_text()
 page.select_option('#nation','12')
 page.locator('#events tbody tr').first.click()
 assert page.locator('#turn').input_value()=='24'
 print(e)
 assert not e
 b.close()
