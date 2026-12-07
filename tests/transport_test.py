"""Transport and navigation test for the Composition Jungle Gym.
Run: python3 tests/transport_test.py <repo dir>   (needs playwright and Chrome; run tests/run_all once to install the harness)
Every play-type button in every room and climb must: start sound, show the top-bar Stop, turn into a Stop itself,
and leave silence (0 nodes sounding 0.25 s later) when stopped by the same button, by the top-bar Stop, by Esc, or by leaving.
Navigation: Back/Forward/reload must move between rooms, climbs and forms.

Ear Lab transport (register 0.48 EL-1), every drill x rung x width (1440, 390):
  the transport state (elInfo) matches the scheduled audio within 100 ms: it turns 'playing' at the press, its end equals the last
  node's stop time, it is still 'playing' 150 ms before that end and 'idle' 150 ms after it (natural end checked at 1440);
  a double tap (60 ms apart) of Play leaves it playing; Play while playing, and every variant while playing, leaves exactly one
  playback sounding (no node of the old one sounds 100 ms later); and the sound stops on Next, rung change, drill change, room change,
  answering (option or Check), Show me, a solfa-ladder tap (which plays its own note instead), Esc, the top-bar Stop and the Ear Lab Stop.
  The 'beats' variant of a metre item reports its beats and emits them live within 60 ms of their times."""
import sys,asyncio,json,pathlib,mimetypes,os
from playwright.async_api import async_playwright
REPO=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent/'harness'));import cjg
route=cjg.make_route(REPO)
HOOK="""(()=>{window.__N=[];for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start,sp=P.stop;
P.start=function(t=0,...a){this.__r={s:t||0,e:Infinity,born:performance.now()};if(this instanceof AudioBufferSourceNode&&this.buffer&&!this.loop)this.__r.e=(t||0)+this.buffer.duration/(this.playbackRate.value||1);__N.push(this.__r);return st.call(this,t,...a)};
P.stop=function(t=0){if(this.__r)this.__r.e=Math.min(this.__r.e,(t||0)<=this.context.currentTime?this.context.currentTime:t);return sp.call(this,t)}}})()"""
PLAYRE=r'^\s*(▶|⟳)'
VIEWS=[r for r in ['seed','keys','voice','gym','oracle','forms','analysis','ear']]+['climbs/%d'%i for i in range(1,14)]
SOUND="()=>{const n=AC?AC.currentTime:0;return __N.filter(x=>x.e>n+0.25).length}"
async def main():
    fails=[];stats={'trials':0,'silent':0}
    if os.environ.get('GYM_ONLY'):   # run only the audit 050 looper / drone / hidden-page section (development)
        async with async_playwright() as p: gym=await gym_engine(p,fails)
        print(json.dumps({'gym':gym,'fails':fails[:40],'n_fails':len(fails)},ensure_ascii=False,indent=1));sys.exit(1 if fails else 0)
    if os.environ.get('EAR_ONLY'):   # run only the Ear Lab section (development)
        async with async_playwright() as p: ear=await ear_transport(p,fails)
        print(json.dumps({'ear':ear,'fails':fails[:40],'n_fails':len(fails)},ensure_ascii=False,indent=1));sys.exit(1 if fails else 0)
    async with async_playwright() as p:
        b=await cjg.launch(p)
        pg=await b.new_page(viewport={'width':1440,'height':900});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.add_init_script(HOOK);await pg.route('**/*',route);await pg.goto('http://app/index.html');await pg.wait_for_timeout(1500)
        await pg.evaluate("ac();Promise.all(['piano','guitar-steel','guitar-nylon','bass'].map(k=>loadSamples(k)))");await pg.wait_for_timeout(2500)
        # Gym needs a progression to play
        await pg.evaluate("location.hash='gym'");await pg.wait_for_timeout(300)
        await pg.evaluate("for(const r of ['I','vi','IV','V'])document.querySelector(`[data-add=\"${r}\"]`)?.click()");await pg.wait_for_timeout(300)
        await pg.evaluate("stopAll()")
        for v in VIEWS:
            await pg.evaluate(f"location.hash='{v}'");await pg.wait_for_timeout(450)
            n=await pg.evaluate("(re)=>[...document.querySelectorAll('main button')].filter(b=>b.offsetParent&&new RegExp(re).test(b.textContent)).length",PLAYRE)
            for i in range(min(n,10)):
                for how in ['same button','top-bar Stop','Esc','leave']:
                    await pg.evaluate("stopAll()");await pg.wait_for_timeout(120)
                    if (await pg.evaluate("location.hash.slice(1)"))!=v:
                        await pg.evaluate(f"location.hash='{v}'");await pg.wait_for_timeout(400)
                    lab=await pg.evaluate("([re,i])=>{const B=[...document.querySelectorAll('main button')].filter(b=>b.offsetParent&&new RegExp(re).test(b.textContent));const b=B[i];if(!b)return null;b.setAttribute('data-t','1');const l=b.textContent.trim().slice(0,30);b.click();return l}",[PLAYRE,i])
                    if lab is None: continue
                    await pg.wait_for_timeout(500)
                    if await pg.evaluate(SOUND)==0: continue   # nothing playable here (e.g. needs input)
                    stats['trials']+=1
                    shown=await pg.evaluate("!document.getElementById('tStop').hidden")
                    if not shown: fails.append((v,lab,how,'top-bar Stop not shown'))
                    if how=='same button' and lab.strip().endswith('Start'): stats['silent']+=1; await pg.evaluate('stopAll()'); continue   # quiz Start turns into Next, not a toggle; Stop/Esc/leave are tested for it
                    if how=='same button':
                        tog=await pg.evaluate("()=>{const b=[...document.querySelectorAll('main button')].find(x=>x.offsetParent&&(x.dataset.playing||/■/.test(x.textContent)));return b?b.textContent.trim():null}")
                        if not tog or '■' not in tog: fails.append((v,lab,how,'button did not become Stop: '+str(tog)))
                        await pg.evaluate("()=>{const b=[...document.querySelectorAll('main button')].find(x=>x.offsetParent&&(x.dataset.playing||/■/.test(x.textContent)));b&&b.click()}")
                    elif how=='top-bar Stop': await pg.click('#tStop')
                    elif how=='Esc': await pg.keyboard.press('Escape')
                    else: await pg.evaluate("document.querySelector('.rail button[data-room=\"%s\"]').click()"%('keys' if v!='keys' else 'seed'))
                    await pg.wait_for_timeout(300)
                    left=await pg.evaluate(SOUND)
                    if left: fails.append((v,lab,how,f'{left} notes still sounding'))
                    else: stats['silent']+=1
                    await pg.evaluate("document.querySelectorAll('[data-t]').forEach(b=>b.removeAttribute('data-t'))")
        # long loop in the Gym
        await pg.evaluate("location.hash='gym'");await pg.wait_for_timeout(400)
        await pg.evaluate("for(let k=0;k<12;k++)document.querySelector('[data-add=\"ii\"]')?.click()")
        await pg.evaluate("stopAll();G.loop=true;document.getElementById('gLoop')&&(document.getElementById('gLoop').checked=true);document.getElementById('gPlay').click()")
        await pg.wait_for_timeout(25000)
        await pg.click('#tStop');await pg.wait_for_timeout(300)
        loopleft=await pg.evaluate(SOUND)
        if loopleft: fails.append(('gym','loop 25 s','top-bar Stop',f'{loopleft} still sounding'))
        stats['loop_nodes']=await pg.evaluate("__N.length")
        # navigation
        nav=[]
        async def st(): return await pg.evaluate("({room:ROOM,climb:CL.open,form:F.open,hash:location.hash})")
        await pg.click('.rail button[data-room="climbs"]');await pg.wait_for_timeout(300)
        await pg.click('[data-clopen="2"]');await pg.wait_for_timeout(400);a=await st()
        await pg.go_back();await pg.wait_for_timeout(400);b1=await st()
        await pg.go_forward();await pg.wait_for_timeout(400);c=await st()
        await pg.reload();await pg.wait_for_timeout(1500);d=await st()
        await pg.click('.rail button[data-room="forms"]');await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('[data-fopen]').click()");await pg.wait_for_timeout(400);e=await st()
        await pg.go_back();await pg.wait_for_timeout(400);f=await st()
        checks=[('open climb 3',a,'climbs/3'),('Back from climb → list',b1,'climbs'),('Forward → climb 3',c,'climbs/3'),('reload keeps climb 3',d,'climbs/3'),('open a form',e,'forms/'),('Back from form → forms list',f,'forms')]
        for lab,s,exp in checks:
            okk=(s['hash'].lstrip('#')==exp) if not exp.endswith('/') else s['hash'].lstrip('#').startswith(exp)
            nav.append((lab,s['hash'],'ok' if okk else 'FAIL'))
            if not okk: fails.append(('nav',lab,'',str(s)))
        await b.close()
        ear=await ear_transport(p,fails)
        gym=await gym_engine(p,fails)
    print(json.dumps({'stats':stats,'nav':nav,'ear':ear,'gym':gym,'fails':fails[:40],'n_fails':len(fails),'page_errors':errs[:5]},ensure_ascii=False,indent=1))
    sys.exit(1 if fails or errs or stats['silent']!=stats['trials'] else 0)

EARHOOK="""(()=>{window.__N=[];const st0=AudioScheduledSourceNode.prototype.start,sp0=AudioScheduledSourceNode.prototype.stop;
 for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start,sp=P.stop;
 P.start=function(t=0,...a){if(!(this.context instanceof OfflineAudioContext)){this.__r={s:Math.max(t||0,this.context.currentTime),e:Infinity,born:performance.now()};if(this instanceof AudioBufferSourceNode&&this.buffer&&!this.loop)this.__r.e=this.__r.s+this.buffer.duration/(this.playbackRate.value||1);__N.push(this.__r)}return st.call(this,t,...a)};
 P.stop=function(t=0){if(this.__r)this.__r.e=Math.min(this.__r.e,Math.max(t||0,this.context.currentTime));return sp.call(this,t)}}})()"""
# nodes born before `since` (performance.now ms) that still sound at audio time now+lag
OLD="(a)=>{const[since,lag]=a;const n=AC.currentTime;return __N.filter(x=>x.born<since&&x.e>n+lag).length}"
LIVE="()=>{const n=AC.currentTime;return __N.filter(x=>x.e>n+.1).length}"
INFO="()=>({...elInfo(),now:AC?AC.currentTime:0,pnow:performance.now(),last:__N.length?Math.max(...__N.filter(x=>x.born>=ELT.start-1).map(x=>x.e)):null})"

async def ear_transport(p,fails):
    st={'items':0,'state_checks':0,'natural_end':0,'double_tap':0,'play_while_playing':0,'variants':0,'stop_events':0,'beats_live':0}
    worst={'end_diff_ms':0}
    def F(*a): fails.append(('ear',)+a)
    for w,h in ((1440,900),(390,844)):
        b=await cjg.launch(p);pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.add_init_script(EARHOOK);await pg.route('**/*',route);await pg.goto('http://app/index.html#ear');await pg.wait_for_timeout(1200)
        await pg.evaluate("(async()=>{ac();await loadSamples('piano');await earLoadBlind()})()");await pg.wait_for_timeout(500)
        async def click(sel):
            # 0.48 card: with no question open the Play toggle makes the first one (there is no Skip yet), so "[data-earnew]" falls back to it
            await pg.evaluate("(s)=>{const b=document.querySelector(s)||(s==='[data-earnew]'&&document.querySelector('#earStage [data-earplay=\\'all\\']'));if(!b)throw new Error('no '+s);b.click()}",sel)
        async def check_state(tag):
            i=await pg.evaluate(INFO)
            st['state_checks']+=1
            if i['state']!='playing': F(tag,'state not playing after the press',i['state']);return i
            if i['last'] is None or i['last']==float('inf'): F(tag,'no finite scheduled node');return i
            d=abs(i['end']-i['last'])
            worst['end_diff_ms']=max(worst['end_diff_ms'],round(d*1000,1))
            if d>.1: F(tag,f"state end {i['end']:.3f} vs last node stop {i['last']:.3f}")
            if abs(i['end']-i['t0']-i['dur'])>1e-6 or i['t0']>i['now']: F(tag,'dur does not match end')
            return i
        for d in ['metre','rhy','qual','cad','bass','mel','blind']:
            for l in (1,2,3):
                tag=f'{w}px {d} rung {l}'
                await pg.evaluate("stopAll()");await pg.wait_for_timeout(80)
                await click(f'[data-eardr="{d}"]');await pg.wait_for_timeout(60);await click(f'[data-earlv="{l}"]');await pg.wait_for_timeout(60)
                await pg.evaluate("__N.length=0");await click('[data-earnew]');await pg.wait_for_timeout(250)
                st['items']+=1
                i=await check_state(tag)
                if i['state']!='playing': continue
                # natural end (1440 only, to keep the run short)
                if w==1440:
                    a,z=await pg.evaluate("""async()=>{const end=ELT.end,until=t=>new Promise(r=>{const f=()=>AC.currentTime>=t?r():setTimeout(f,5);f()});
                      await until(end-.15);const a=elInfo().state;await until(end+.15);return[a,[elInfo().state]]}""")
                    st['natural_end']+=1
                    if a!='playing' or z[0]!='idle': F(tag,f'natural end: {a} 150 ms before the end, {z[0]} 150 ms after')
                    if await pg.evaluate(LIVE): F(tag,'nodes still sounding after the natural end')
                # double tap on Play (60 ms apart)
                await pg.evaluate("stopAll()");await pg.wait_for_timeout(80)
                await click('[data-earplay="all"]');await pg.wait_for_timeout(60);await click('[data-earplay="all"]')
                await pg.wait_for_timeout(400)
                st['double_tap']+=1
                if await pg.evaluate("elInfo().state")!='playing' or not await pg.evaluate(LIVE): F(tag,'double tap left silence')
                # play while playing: Play again, then every variant
                for v in ['all']+await pg.evaluate("[...document.querySelectorAll('[data-earplay]')].map(b=>b.dataset.earplay).filter(v=>v!=='all')"):
                    since=await pg.evaluate("performance.now()")
                    await pg.evaluate("__N.forEach(x=>x.born=Math.min(x.born,performance.now()-1))")
                    # Play again while playing goes through the API (pressing the playing Play button is the toggle: it stops, tested below)
                    if v=='all': await pg.evaluate("elPlay(EAR.q,'all')")
                    else: await click(f'[data-earplay="{v}"]')
                    await pg.wait_for_timeout(450)
                    st['play_while_playing' if v=='all' else 'variants']+=1
                    if await pg.evaluate(OLD,[since,.0]): F(tag,f'variant {v}: the previous playback still sounds')
                    i=await check_state(tag+' variant '+v)
                    if i['variant']!=v: F(tag,f'variant {v}: state says {i["variant"]}')
                    if v=='all' and l==1 and w==1440:
                        # the global toggle: pressing the playing button within 300 ms is ignored, after that it stops
                        pass
                # stop events
                async def ev(name,fn,expect='idle'):
                    await pg.evaluate("stopAll()");await pg.wait_for_timeout(60)
                    await click('[data-earplay="all"]');await pg.wait_for_timeout(450)
                    if await pg.evaluate("elInfo().state")!='playing': F(tag,f'{name}: did not start');return
                    await pg.evaluate("__N.forEach(x=>x.born=Math.min(x.born,performance.now()-1))")
                    since=await pg.evaluate("performance.now()")
                    await fn();await pg.wait_for_timeout(200)
                    st['stop_events']+=1
                    left=await pg.evaluate(OLD,[since,.0])
                    s2=await pg.evaluate("elInfo().state")
                    if left: F(tag,f'{name}: {left} nodes of the question still sounding')
                    if expect=='idle' and s2!='idle': F(tag,f'{name}: state {s2}, expected idle')
                    if expect=='playing' and s2!='playing': F(tag,f'{name}: state {s2}, expected playing')
                if w==1440 or l==2:
                    await ev('Ear Lab Stop (the toggle)',lambda:click('#earStage [data-earplay="all"]'))
                    await ev('top-bar Stop',lambda:pg.evaluate("document.getElementById('tStop').click()"))
                    await ev('Esc',lambda:pg.keyboard.press('Escape'))
                    await ev('Next',lambda:click('[data-earnew]'),'playing')
                    if await pg.evaluate("!!document.querySelector('[data-earshow]')"):
                        await ev('Show me',lambda:click('[data-earshow]'))
                        await click('[data-earnew]');await pg.wait_for_timeout(250)
                    # answering
                    q=await pg.evaluate("EAR.q.d")
                    if q in ('metre','qual','cad','blind'):
                        await ev('answer (option)',lambda:click('[data-earans]'))
                    else:
                        await pg.evaluate("EAR.ans=EAR.q.d==='rhy'?EAR.q.a.slice():EAR.q.a.slice(1);renderEar()")
                        await ev('answer (Check)',lambda:click('[data-earchk]'))
                    if q=='mel':
                        await click('[data-earnew]');await pg.wait_for_timeout(250)
                        await ev('solfa ladder tap',lambda:click('.earstep[data-earsol]'),'playing')
                        if await pg.evaluate("elInfo().variant")!='tap': F(tag,'ladder tap is not reported as the tap variant')
                    await click('[data-earnew]');await pg.wait_for_timeout(250)
                    other=3 if l!=3 else 1
                    await ev('rung change',lambda:click(f'[data-earlv="{other}"]'))
                    await click(f'[data-earlv="{l}"]');await click('[data-earnew]');await pg.wait_for_timeout(250)
                    await ev('drill change',lambda:click(f'[data-eardr="{"qual" if d!="qual" else "cad"}"]'))
                    await click(f'[data-eardr="{d}"]');await click(f'[data-earlv="{l}"]');await click('[data-earnew]');await pg.wait_for_timeout(250)
                    await ev('room change',lambda:pg.evaluate("location.hash='keys'"))
                    await pg.evaluate("location.hash='ear'");await pg.wait_for_timeout(300)
        # beats reported live (metre 'beats' variant)
        if w==1440:
            r=await pg.evaluate("""async()=>{stopAll();const q=earGen('metre',1);const got=[];const off=elOn(e=>{if(e.type==='beat')got.push([e.i,performance.now()])});
              const info=elPlay(q,'beats');await new Promise(r=>setTimeout(r,(info.beats[2].t+.3)*1000));off();stopAll();
              return{beats:info.beats.slice(0,3),got:got.map(([i,t])=>[i,(t-info.start)/1000])}}""")
            for i,t in r['got']:
                st['beats_live']+=1
                if abs(t-r['beats'][i]['t'])>.06: F('beats variant',f'beat {i} emitted at {t:.3f} s, scheduled {r["beats"][i]["t"]:.3f} s')
            if len(r['got'])<3: F('beats variant',f'only {len(r["got"])} beat events in the first three beats')
        # the global toggle: a second tap on the playing ▶ button within 300 ms is ignored; after 300 ms it stops
        if w==1440:
            await pg.evaluate("stopAll()");await click('[data-eardr="cad"]');await click('[data-earlv="1"]');await click('[data-earnew]');await pg.wait_for_timeout(500)
            await pg.evaluate("stopAll()");await pg.wait_for_timeout(100)
            await click('[data-earplay="all"]');await pg.wait_for_timeout(120);await click('[data-earplay="all"]');await pg.wait_for_timeout(200)
            if await pg.evaluate("elInfo().state")!='playing': F('toggle','a second tap 120 ms after Play stopped it')
            await pg.wait_for_timeout(300);await pg.evaluate("()=>{const b=document.querySelector('[data-earplay=\"all\"]');b.click()}");await pg.wait_for_timeout(250)
            if await pg.evaluate("elInfo().state")!='idle' or await pg.evaluate(LIVE): F('toggle','the playing Play button did not stop the sound')
        if errs: F(f'{w}px','page errors',errs[:3])
        await b.close()
    st.update(worst);return st

# ---- audit 050 (fix A1/A2, engine): the Gym looper R1, R21-R25 and the climb 1 drone button R2 ----
GYMHOOK="""(()=>{window.__T=[];window.__SC=[];window.__STOPS=0})()"""
GYMWRAP="""()=>{const t0=tone,s0=sched,a0=stopAll;tone=function(m,t,...r){__T.push([m,t]);return t0.call(this,m,t,...r)};
 sched=function(v,t,beats,spb,bi,from,to){__SC.push({t,i:typeof GYM!=='undefined'?GYM.i:__SC.length%P.length,pcs:[v.bass.midi,...v.rh.map(n=>n.midi)].map(x=>((x%12)+12)%12)});return s0.apply(this,arguments)};
 stopAll=function(){__STOPS++;return a0.apply(this,arguments)}}"""
async def gym_engine(p,fails):
    st={'R1 chords checked':0,'R21 beats':0,'R22 seams':0,'R23':0,'R24':0,'R25':0,'R2':0}
    def F(*a): fails.append(('gym engine',)+a)
    b=await cjg.launch(p);pg=await b.new_page(viewport={'width':1440,'height':900});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    await pg.add_init_script(HOOK);await pg.route('**/*',route);await pg.goto('http://app/index.html#gym');await pg.wait_for_timeout(1500)
    await pg.evaluate("ac()");await pg.evaluate(GYMHOOK);await pg.evaluate(GYMWRAP)
    async def setup(rn,beats,tempo,pat,key=(0,'maj'),loop=True):
        await pg.evaluate("""([rn,beats,tempo,pat,k,md,loop])=>{stopAll();K.k=k;K.mode=md;P=[];addRomans(rn);P.forEach(c=>c.beats=beats);G.tempo=tempo;G.pat=pat;G.metre='4/4';G.loop=loop;saveP();renderGym();__T.length=0;__SC.length=0;__STOPS=0;__N.length=0}""",[rn,beats,tempo,pat,key[0],key[1],loop])
    disp="()=>P.map(c=>[...new Set(chordOf(c.root,c.q,c.inv||0).tones.map(t=>((t.midi%12)+12)%12))].sort((a,b)=>a-b))"
    # R1: replace the progression while the loop plays (key, famous loop, undo); from the next beat on, every chord sounds as displayed
    for how,js in [('key change',"setKey(7,'maj')"),('famous loop',"document.querySelector('[data-fam=\"0\"]').click()"),('undo',"HIST.gym.undo()")]:
        await setup('I IV V I',1,120,'block')
        if how=='undo': await pg.evaluate("P=[];addRomans('ii V I vi');P.forEach(c=>c.beats=1);saveP();renderGym();HIST.gym.u.length=0;P=[];addRomans('I IV V I');P.forEach(c=>c.beats=1);saveP();renderGym()")
        await pg.evaluate("document.getElementById('gPlay').click()");await pg.wait_for_timeout(1300)
        tc=await pg.evaluate(f"()=>{{{js};if(P.some(c=>c.beats!==1)){{P.forEach(c=>c.beats=1)}};return AC.currentTime}}")
        await pg.wait_for_timeout(3500)
        r=await pg.evaluate(f"()=>{{const D=({disp})();return{{D,sc:__SC.map(x=>({{...x}})),T:__T.slice(),on:PLAY.on}}}}")
        await pg.evaluate("stopAll()")
        if not r['on']: F('R1',how,'the loop stopped')
        late=[x for x in r['sc'] if x['t']>tc+.6]
        if len(late)<4: F('R1',how,f'only {len(late)} chords after the change')
        for x in late:
            st['R1 chords checked']+=1
            want=r['D'][x['i']] if x['i']<len(r['D']) else None
            got=sorted(set(x['pcs']))
            if want is None or not set(got)<=set(want) or len(set(got))<len(want)-1:
                F('R1',how,f"chord {x['i']+1} at {x['t']:.2f} s plays pitch classes {got}, the screen shows {want}");break
            # the tones actually started at that time are those pitch classes
            tp=sorted({m%12 for m,t in r['T'] if abs(t-x['t'])<.002})
            if tp!=got: F('R1',how,f"tones at {x['t']:.2f} s are {tp}, chord scheduled {got}");break
    # R21: a tempo change mid-pass lands within one bar (4 chords x 4 beats; pulse plays every beat)
    await setup('I vi IV V',4,90,'pulse')
    await pg.evaluate("document.getElementById('gPlay').click()");await pg.wait_for_timeout(2000)
    tc=await pg.evaluate("()=>{const e=document.getElementById('gBpm');e.value=150;e.dispatchEvent(new Event('input'));return AC.currentTime}")
    await pg.wait_for_timeout(3500)
    sc=await pg.evaluate("__SC.map(x=>x.t)");await pg.evaluate("stopAll()")
    after=[t for t in sc if t>tc]
    gaps=[round(b2-a2,4) for a2,b2 in zip(after,after[1:])]
    st['R21 beats']=len(gaps)
    first=next((i for i,g in enumerate(gaps) if abs(g-.4)<.002),None)
    if first is None or after[first]-tc>60/90*4: F('R21',f'new beat spacing (0.4 s) not heard within one bar of the change: gaps {gaps[:8]}')
    elif any(abs(g-.4)>.002 for g in gaps[first:]): F('R21',f'beat spacing not steady after the change: {gaps[first:first+8]}')
    # R21: a groove change (block -> pulse) is heard within one bar: chord hits on beats that are not chord starts
    await setup('I vi IV V',4,90,'block')
    await pg.evaluate("document.getElementById('gPlay').click()");await pg.wait_for_timeout(1500)
    tc=await pg.evaluate("()=>{const e=document.getElementById('gPat');e.value='pulse';e.dispatchEvent(new Event('change',{bubbles:true}));return AC.currentTime}")
    await pg.wait_for_timeout(3200)
    r=await pg.evaluate("()=>({sc:__SC.map(x=>[x.t,x.i]),T:__T.map(x=>x[1])})");await pg.evaluate("stopAll()")
    starts=[]
    for k,(t,i) in enumerate(r['sc']):
        if k==0 or r['sc'][k-1][1]!=i: starts.append(t)
    mid=sorted(t for t in set(round(x,4) for x in r['T']) if t>tc and all(abs(t-s0)>.02 for s0 in starts))
    st['R21 beats']+=len(mid)
    if not mid or mid[0]-tc>60/90*4: F('R21',f'groove change: first off-chord-start hit {mid[:1]} s after {tc:.2f} (one bar = {60/90*4:.2f} s)')
    # R21: a metre change (4/4 -> 3/4) is heard within one bar: the chords change every 3 beats from the next chord on
    await setup('I vi IV V',4,120,'pulse')
    await pg.evaluate("document.getElementById('gPlay').click()");await pg.wait_for_timeout(700)
    tc=await pg.evaluate("()=>{const e=document.getElementById('gMet');e.value='3/4';e.dispatchEvent(new Event('change',{bubbles:true}));return AC.currentTime}")
    await pg.wait_for_timeout(4500)
    r=await pg.evaluate("()=>__SC.map(x=>[x.t,x.i])");await pg.evaluate("stopAll()")
    starts=[t for k,(t,i) in enumerate(r) if k==0 or r[k-1][1]!=i]
    gaps=[round(b2-a2,3) for a2,b2 in zip(starts,starts[1:]) if a2>tc]
    st['R21 beats']+=len(gaps)
    if not gaps or abs(gaps[1 if len(gaps)>1 else 0]-1.5)>.01: F('R21',f'metre change: chord lengths after the change {gaps} s (3 beats = 1.5 s)')
    # R22: 10 passes, every beat gap (seams included) equals the beat within 5 ms; nothing stops between passes; the last chord rings over the seam
    await setup('I vi IV V',1,200,'pulse')
    t0=await pg.evaluate("()=>{document.getElementById('gPlay').click();return AC.currentTime}")
    await pg.evaluate("(t)=>new Promise(r=>{const f=()=>AC.currentTime>=t?r():setTimeout(f,20);f()})",t0+10*1.2+.3)
    r=await pg.evaluate("()=>({sc:__SC.map(x=>[x.t,x.i]),stops:__STOPS,on:PLAY.on,N:__N.filter(n=>n.e<n.s+.25).length})");await pg.evaluate("stopAll()")
    ts=[t for t,i in r['sc']]
    seams=[k for k,(t,i) in enumerate(r['sc']) if i==0 and k>0]
    st['R22 seams']=len(seams)
    if len(seams)<9: F('R22',f'only {len(seams)} seams in 12 s')
    bad=[(round(ts[k]-ts[k-1],4)) for k in range(1,len(ts)) if abs(ts[k]-ts[k-1]-.3)>.005]
    if bad: F('R22',f'beat gaps off the beat (0.3 s): {bad[:5]}')
    if r['stops']!=1 or not r['on']: F('R22',f'stopAll ran {r["stops"]-1} times during the loop (playing: {r["on"]})')   # 1 = the stop that starts every player
    if r['N']: F('R22',f'{r["N"]} notes were cut short (sounding < 0.25 s)')
    # R23: Loop off while playing ends playback at the end of the pass; Loop on during a single pass keeps it going
    await setup('I IV V I',1,120,'block',loop=True)
    t0=await pg.evaluate("()=>{document.getElementById('gPlay').click();return AC.currentTime}")
    await pg.wait_for_timeout(600);await pg.evaluate("document.getElementById('gLoop').click()")
    await pg.evaluate("(t)=>new Promise(r=>{const f=()=>AC.currentTime>=t?r():setTimeout(f,20);f()})",t0+.08+2+.4)
    r=await pg.evaluate("()=>({on:PLAY.on,sc:__SC.map(x=>x.t),lab:document.getElementById('gPlay').textContent})");st['R23']+=1
    if r['on'] or len(r['sc'])!=4: F('R23','Loop off',f"still playing {r['on']}, {len(r['sc'])} chords scheduled (4 expected), button {r['lab']}")
    await setup('I IV V I',1,120,'block',loop=False)
    await pg.evaluate("document.getElementById('gPlay').click()");await pg.wait_for_timeout(600);await pg.evaluate("document.getElementById('gLoop').click()")
    await pg.wait_for_timeout(3000);r=await pg.evaluate("()=>({on:PLAY.on,n:__SC.length})");st['R23']+=1
    if not r['on'] or r['n']<=4: F('R23','Loop on during a single pass',f"playing {r['on']}, {r['n']} chords")
    await pg.evaluate("stopAll()")
    # R24: an audition (card tap, palette chord) while the loop plays leaves the master level alone
    await setup('I vi IV V',2,100,'pulse')
    await pg.evaluate("document.getElementById('gPlay').click()");await pg.wait_for_timeout(500)
    g0=await pg.evaluate("MAST.gain.value")
    await pg.evaluate("document.querySelector('#prog [data-pi=\"1\"]').click()");await pg.wait_for_timeout(200)
    g1=await pg.evaluate("MAST.gain.value")
    await pg.evaluate("document.querySelector('#prog [data-pi=\"1\"] [data-pa=\"inv\"]').click()");await pg.wait_for_timeout(200)
    g2=await pg.evaluate("MAST.gain.value");st['R24']=3
    if not (abs(g1-g0)<1e-6 and abs(g2-g0)<1e-6): F('R24',f'master level {g0} -> {g1} (card) -> {g2} (inv)')
    if not await pg.evaluate("PLAY.on&&PLAY.src==='gym'"): F('R24','the audition stopped the loop')
    # R25: hidden page / pagehide: the Gym loop keeps going and schedules GYMLA.hid ahead; any other sound stops
    hide="(h)=>{Object.defineProperty(document,'hidden',{get:()=>h,configurable:true});Object.defineProperty(document,'visibilityState',{get:()=>h?'hidden':'visible',configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"
    await pg.evaluate(hide,True);await pg.wait_for_timeout(150)
    r=await pg.evaluate("()=>({on:PLAY.on&&PLAY.src==='gym',ahead:typeof GYM!=='undefined'?GYM.t-AC.currentTime:0})")
    if not r['on'] or r['ahead']<GYMLA_MIN: F('R25','hidden: Gym loop',f"playing {r['on']}, scheduled {r['ahead']:.2f} s ahead")
    await pg.evaluate("dispatchEvent(new Event('pagehide'))");await pg.wait_for_timeout(100)
    if not await pg.evaluate("PLAY.on&&PLAY.src==='gym'"): F('R25','pagehide stopped the Gym loop')
    await pg.evaluate(hide,False);await pg.evaluate("stopAll()");st['R25']+=2
    for lab,js in [('Library ▶ Hear it',"location.hash='seed';setTimeout(()=>document.getElementById('playBlock').click(),300)"),('Oracle hand',"location.hash='oracle';setTimeout(()=>{oDraw();document.getElementById('oHear').click()},300)")]:
        await pg.evaluate(js);await pg.wait_for_timeout(700)
        if not await pg.evaluate(SOUND): F('R25',lab,'did not start');continue
        await pg.evaluate(hide,True);await pg.wait_for_timeout(200)
        left=await pg.evaluate(SOUND);await pg.evaluate(hide,False);st['R25']+=1
        if left: F('R25',lab,f'{left} notes still sounding after the page was hidden')
    await pg.evaluate("stopAll();location.hash='gym'")
    # R2: climb 1 drone button after Esc, Space, the top-bar Stop and a room change: reads "▶ Drone on", and one press starts it
    for how in ['Esc','Space','top-bar Stop','room change']:
        await pg.evaluate("location.hash='climbs/1'");await pg.wait_for_timeout(500)
        await pg.evaluate("document.querySelector('[data-c1d]').click()");await pg.wait_for_timeout(400)
        if not await pg.evaluate("C1.droneOn"): F('R2',how,'drone did not start');continue
        if how=='Esc': await pg.keyboard.press('Escape')
        elif how=='Space': await pg.evaluate("document.activeElement&&document.activeElement.blur()");await pg.keyboard.press(' ')
        elif how=='top-bar Stop': await pg.click('#tStop')
        else: await pg.evaluate("location.hash='keys'");await pg.wait_for_timeout(300);await pg.evaluate("location.hash='climbs/1'")
        await pg.wait_for_timeout(400)
        labs=await pg.evaluate("[...document.querySelectorAll('[data-c1d]')].map(b=>b.textContent.trim())")
        st['R2']+=1
        if not labs or any(l!='▶ Drone on' for l in labs): F('R2',how,f'drone buttons read {labs}')
        await pg.evaluate("document.querySelector('[data-c1d]').click()");await pg.wait_for_timeout(400)
        if not await pg.evaluate("C1.droneOn&&"+SOUND.replace('()=>','(()=>')+")()>0"): F('R2',how,'one press did not start the drone')
        await pg.evaluate("stopAll()")
    if errs: F('page errors',errs[:3])
    await b.close();return st
GYMLA_MIN=2.5

asyncio.run(main())
