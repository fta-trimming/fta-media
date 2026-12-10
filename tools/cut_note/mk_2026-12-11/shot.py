import json, urllib.parse, asyncio, os
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__))
C2, C6, C13, C25 = '#ef4f86', '#4b3ff0', '#f39a1e', '#8f5fe0'
ring = lambda r, ss: [f'b{r}_{s}' for s in ss]
STEPS = {
 's1': ({**{k: C2 for k in ring(2, [0, 1, 7]) + ['c_3', 'c_4', 'c_5']}}, '', [2.0, -0.6, 7.6], [0, -0.35, 0.2]),
 's2': ({**{k: C25 for k in ['top'] + ring(0, range(8))}}, '', [1.8, 4.6, 6.8], [0, 0.0, 0]),
 's3': ({}, C13, [4.6, -0.8, 6.4], [0, -0.7, 0]),
 's4': ({k: C6 for k in ['m_3', 'm_4', 'm_5']}, '', [1.4, -4.6, 5.6], [0, -0.6, 0.4]),
 's5': ({k: C13 for k in ['m_1', 'm_2', 'm_6', 'm_7', 'c_1', 'c_2', 'c_6', 'c_7'] + ring(4, [0, 1, 7])}, '', [6.2, -1.0, 4.4], [0, -0.45, 0.3]),
 's6': ({k: C6 for k in ring(1, [0, 1, 7])}, '', [2.0, 1.4, 7.6], [0, -0.2, 0.2]),
}
ALL = {}
for k in ['s2', 's5', 's6', 's4', 's1']: ALL.update(STEPS[k][0])
STEPS['all'] = (ALL, C13, [3.4, -2.2, 7.2], [0, -0.5, 0.2])

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width': 900, 'height': 900}, device_scale_factor=2)
        for n, (lit, neck, cam, tgt) in STEPS.items():
            q = 'lit=' + urllib.parse.quote(json.dumps(lit)) + '&neck=' + urllib.parse.quote(neck) + '&cam=' + json.dumps(cam) + '&tgt=' + json.dumps(tgt)
            await pg.goto(f'file://{D}/bell.html?{q}')
            await pg.wait_for_function('window.DONE===true', timeout=20000)
            await pg.wait_for_timeout(200)
            await pg.locator('canvas').screenshot(path=f'{D}/{n}.png')
            print(n)
        await b.close()
asyncio.run(main())
