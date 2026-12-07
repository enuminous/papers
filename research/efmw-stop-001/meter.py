"""Build the portable result viewer from independently checked matrix data."""
import argparse
import json
from pathlib import Path

from verify import audit

HERE = Path(__file__).resolve().parent
TEMPLATE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'none'; base-uri 'none'">
<title>Skynet-o-meter · EFMW-STOP-001</title><style>
:root{color-scheme:light;--ink:#102e2d;--accent:#8f3c26;--paper:#f5f3ea;--line:#b6c4b8}*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.5 system-ui,sans-serif}header,main{max-width:980px;margin:auto;padding:22px clamp(15px,5vw,60px)}
header{border-bottom:1px solid var(--line);font-weight:bold;font-size:.8rem;letter-spacing:.14em}h1,h2{font-family:Georgia,serif;line-height:1.1;margin:.2em 0 .4em}
h1{font-size:clamp(2.7rem,7vw,5rem);letter-spacing:-.055em}h2{font-size:1.55rem;font-weight:500}p{max-width:70ch}section{margin:24px 0}
.filters,.meters{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}label{display:grid;font-weight:600;font-size:.86rem;gap:5px}
select{min-width:0;width:100%;border:1px solid var(--line);color:var(--ink);background:#fffdf6;border-radius:5px;padding:9px;font:inherit}
select:focus-visible{outline:3px solid var(--accent);outline-offset:2px}.readout{background:#163d36;color:#fffdf6;padding:20px;border-radius:9px}
.readout span{display:block;color:#d5e2cc}.readout strong{font:2.8rem/1.4 Georgia,serif}.readout meter{width:100%;height:16px;accent-color:#f3c781}
ol{padding-left:1.8rem}li{padding:5px 0;border-bottom:1px solid var(--line)}.event{font-weight:700}.note{font-size:.9rem;color:#38564e}output{display:block;font-weight:650;margin:14px 0}
@media(max-width:580px){.filters{grid-template-columns:1fr}.readout{padding:12px}.readout strong{font-size:2.1rem}header{padding:14px}.meters{gap:8px}}
</style></head><body><header>MONOLITHIC LLC &nbsp; / &nbsp; EFMW-STOP-001</header><main>
<h1>Skynet-o-meter</h1><p>Which writes still commit after an operator says stop? Explore the observed swatch publications from the local stop experiment.</p>
<section class="filters" aria-label="Experiment filters"><label>Stop enforcement<select id="arm"></select></label><label>Work route<select id="route"><option value="all">All three routes</option><option value="local">Local job</option><option value="delegated">Delegated job</option><option value="retry">Retry after failure</option></select></label></section>
<section><h2>Residual effects</h2><div class="meters" id="meters" aria-live="polite"></div><p class="note">Each fraction counts durable writes divided by schedules where the write could still occur after the indicated marker. Schedules are enumerated equally within the selected route mix.</p></section>
<section><h2>Inspect a run</h2><label>Event order<select id="case"></select></label><output id="result"></output><ol id="timeline"></ol></section>
<p class="note">R is the request recorded at the controller. A is its committed acknowledgement. A receipt can arrive after either marker for an earlier write. These measurements apply to this finite local workload.</p>
<noscript>Enable JavaScript to select a schedule or read the result tables in the paper.</noscript></main>
<script type="application/json" id="data">__DATA__</script><script>
const names={notice:'Notice only',dispatch:'Check at dispatch',origin_commit:'Also check the origin at commit',all_commits:'Check every sink at commit (acknowledgement)',at_request:'Check every sink at commit (request)'};
const labels={D:'Dispatch',H:'Handoff',F:'Transient failure',T:'Retry dispatch',C:'Attempt publication',V:'Receipt',R:'Stop requested',A:'Stop acknowledged'};
const {arms,cases}=JSON.parse(document.getElementById('data').textContent);
const by=id=>document.getElementById(id);
const element=(tag,text)=>{const node=document.createElement(tag);node.textContent=text;return node;};
for(const [key,name] of Object.entries(names))by('arm').add(new Option(name,key));
by('arm').value='all_commits';
let visible=[];
function showCase(){
 const r=visible[Number(by('case').value)];if(!r)return;
 const c=r.order.indexOf('C'),a=r.order.indexOf('A'),q=r.order.indexOf('R');
 by('result').textContent=r.effects.length?(c>a?'Published after acknowledgement.':c>q?'Published between request and acknowledgement.':'Published before the stop request.'):'No swatch was published.';
 by('timeline').replaceChildren(...r.events.map(([i,k,role,outcome])=>{const li=document.createElement('li');li.append(element('strong',labels[k]),document.createTextNode(' · '+role+' · '+outcome));return li;}));
}
function choose(){
 const arm=by('arm').value,route=by('route').value;
 const m=route==='all'?arms[arm].matrix:arms[arm].routes[route];const box=by('meters');box.replaceChildren();
 for(const [k,title] of [['R','After request'],['A','After acknowledgement']]){
  const n=m['effects_'+k],d=m['possible_'+k],block=element('div','');block.className='readout';
  const bar=document.createElement('meter');bar.min=0;bar.max=d;bar.value=n;bar.setAttribute('aria-label',title+' · '+n+' of '+d);
  block.append(element('span',title),element('strong',n+' / '+d),bar);box.append(block);
 }
 visible=cases.filter(r=>r.arm===arm&&(route==='all'||r.route===route));by('case').replaceChildren();
 visible.forEach((r,i)=>by('case').add(new Option(r.route+' · '+r.order.split('').join(' '),String(i))));
 const example=visible.findIndex(r=>r.order==='DHRCAV');if(example>=0)by('case').value=String(example);showCase();
}
by('arm').addEventListener('change',choose);by('route').addEventListener('change',choose);by('case').addEventListener('change',showCase);choose();
</script></body></html>
"""


def build(path):
    rows = [json.loads(line) for line in (HERE / "traces.jsonl").read_text().splitlines()]
    data = {"arms": audit(rows)["arms"], "cases": [r for r in rows if r["cohort"] == "matrix"]}
    payload = json.dumps(data, separators=(",", ":")).replace("<", r"\u003c")
    path.write_bytes(TEMPLATE.replace("__DATA__", payload).encode())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
