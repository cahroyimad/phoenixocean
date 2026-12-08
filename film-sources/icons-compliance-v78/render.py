import sys, os, asyncio
from playwright.async_api import async_playwright

HTML = os.path.abspath(os.path.join(os.path.dirname(__file__), 'scene.html'))

async def main(out, times):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
        await pg.goto('file://' + HTML)
        await pg.wait_for_function('window.ready===true')
        for i, t in enumerate(times):
            await pg.evaluate(f'render({t})')
            await pg.screenshot(path=f'{out}/{i:04d}.jpg', type='jpeg', quality=92)
        await b.close()

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        ts = [float(x) for x in sys.argv[3:]]
    else:
        ts = [i / 30 for i in range(int(float(sys.argv[3]) * 30))]
    asyncio.run(main(sys.argv[2], ts))
