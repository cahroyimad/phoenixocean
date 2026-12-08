import sys, os, asyncio, time
from playwright.async_api import async_playwright
# usage: render2.py page.html outdir stills t1 t2 ... | render2.py page.html outdir full SECONDS [png]
async def main():
    html=os.path.abspath(sys.argv[1]); out=sys.argv[2]; mode=sys.argv[3]
    png = sys.argv[-1]=='png'
    ts=[float(x) for x in sys.argv[4:] if x!='png'] if mode=='stills' else [i/30 for i in range(int(float(sys.argv[4])*30))]
    os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        pg.on('console',lambda m:print('console:',m.text))
        pg.on('pageerror',lambda e:print('err:',e))
        await pg.goto('file://'+html); await pg.wait_for_function('window.ready===true')
        t0=time.time()
        for i,t in enumerate(ts):
            await pg.evaluate(f'render({t})')
            if png: await pg.screenshot(path=f'{out}/{i:04d}.png',omit_background=True)
            else: await pg.screenshot(path=f'{out}/{i:04d}.jpg',type='jpeg',quality=92)
        print('sec/frame',(time.time()-t0)/len(ts))
        await b.close()
asyncio.run(main())
