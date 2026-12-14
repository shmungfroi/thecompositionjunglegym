"""Step 2 screenshots. Run: python3 shots.py <repo> <outdir> [other]
default: the Intervals tab states; 'other': other rooms (for the before/after no-change comparison)."""
import sys, asyncio, pathlib
REPO = pathlib.Path(sys.argv[1]).resolve(); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
MODE = sys.argv[3] if len(sys.argv) > 3 else 'iv'
sys.path.insert(0, str(REPO / 'tests' / 'harness'))
import cjg
from playwright.async_api import async_playwright
OPEN = "KS.tab='intervals';location.hash='keys';room('keys');renderKeysRoom()"
IV = [('A4', 1280, "KS.iv={start:'C',k:'A4',dir:'up'}"), ('m3', 1280, "KS.iv={start:'C',k:'m3',dir:'up'}"), ('P5', 1280, "KS.iv={start:'C',k:'P5',dir:'up'}"),
      ('Db_P5_triple', 1280, "KS.iv={start:'Db',k:'P5',dir:'up'}"), ('Fs_M6_down', 1280, "KS.iv={start:'F#',k:'M6',dir:'down'}"), ('Gs_M6_d7', 1280, "KS.iv={start:'G#',k:'M6',dir:'up'}"),
      ('A4_gym_answered', 1280, "KS.iv={start:'C',k:'A4',dir:'harm'};lvlSet(3);KS.gym.q={iv:IVS.find(x=>x.k==='A4'),dir:'up',m0:60,m1:66,ans:'A4'};KS.gym.st.name={n:10,ok:7,streak:3,best:5}"),
      ('gym_wrong_L7', 1280, "KS.iv={start:'C',k:'M3',dir:'up'};lvlSet(7);KS.gym.q={iv:IVS.find(x=>x.k==='m6'),dir:'down',m0:60,m1:52,ans:'M6'};KS.gym.st.name={n:10,ok:7,streak:0,best:5}"),
      ('gym_sing', 1280, "KS.iv={start:'C',k:'M3',dir:'up'};KS.gym.mode='sing';KS.gym.q={iv:IVS.find(x=>x.k==='M3'),dir:'up',m0:60,m1:64,ans:null}"),
      ('A4_1100', 1100, "KS.iv={start:'C',k:'A4',dir:'up'}"), ('A4_1440', 1440, "KS.iv={start:'C',k:'A4',dir:'up'}"), ('A4_768', 768, "KS.iv={start:'C',k:'A4',dir:'up'}"),
      ('A4_phone', 390, "KS.iv={start:'C',k:'A4',dir:'up'}"), ('Db_P5_phone', 390, "KS.iv={start:'Db',k:'P5',dir:'up'};KS.gym.q={iv:IVS.find(x=>x.k==='M2'),dir:'up',m0:60,m1:62,ans:'M2'}")]
OTHER = [('scales', "KS.tab='scales';location.hash='keys';room('keys');renderKeysRoom()"), ('circle', "KS.tab='circle';location.hash='keys';room('keys');renderKeysRoom()"),
         ('seed', "location.hash='seed';room('seed')"), ('ear', "location.hash='ear';room('ear')"), ('voice', "location.hash='voice';room('voice')")]
async def main():
    async with async_playwright() as p:
        b = await cjg.launch(p)
        if MODE == 'other':
            for w in (1280, 390):
                for n, js in OTHER:
                    pg = await b.new_page(viewport={'width': w, 'height': 900}); await pg.route('**/*', cjg.make_route(REPO))
                    await pg.goto('http://app/index.html'); await pg.wait_for_timeout(900)
                    await pg.evaluate('()=>{' + js + '}'); await pg.wait_for_timeout(700)
                    await pg.screenshot(path=str(OUT / f'{n}_{w}.png'), full_page=True); await pg.close()
        else:
            for n, w, js in IV:
                pg = await b.new_page(viewport={'width': w, 'height': 900}); await pg.route('**/*', cjg.make_route(REPO))
                errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                await pg.goto('http://app/index.html'); await pg.wait_for_timeout(900)
                await pg.evaluate('()=>{' + js + ';' + OPEN + '}'); await pg.wait_for_timeout(700)
                await pg.screenshot(path=str(OUT / f'{n}.png'), full_page=True)
                over = await pg.evaluate('()=>document.documentElement.scrollWidth-document.documentElement.clientWidth')
                print(n, w, 'overflow', over, 'errors', errs[:3]); await pg.close()
        await b.close()
asyncio.run(main())
