import json,datetime,os
items=json.load(open('/workspace/x_new.json'))
items=[i for n,i in enumerate(items) if i['id'] not in [j['id'] for j in items[:n]]]
M={
'2121296188972671356':('ecommerce-and-business-ideas',['ecommerce'],'Whop lets you launch an offer, storefront and payments in one place; poster made $693 in 24 hours.'),
'2118696869279023269':('faith-and-religion',[],'Claim Jesus lit up Times Square billboards and Mamdani was furious (viral-bait).'),
'2121406235861995602':('misc',[],'"It\'s true..." (media post, no text context).'),
'2120961996158046574':('markets-and-investing',[],'Claim the Federal Reserve, not billionaires, is why people struggle.'),
'2121296601947705780':('faith-and-religion',[],'Pope Leo XIV reaffirms the Church teaching that God created humanity male and female.'),
'2121369985150832923':('bitcoin',['bitcoin'],'Argues Ethereum is arguably one of the worst things to happen to humanity.'),
'2121310883435749718':('us-politics',[],'Sen. Kennedy: Republicans have 50+ days to pass reconciliation and the SAVE Act.'),
'2121295657239740737':('grok-bot-and-agents',['ai-adoption'],'Nexus: agentic workforce for forward-deployed teams.'),
'2121336108370014266':('ai-video-and-creative',['ai-adoption'],'Experiments with Atlas + Fable 5.2 + three.js.'),
}
now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
base='/workspace/projects'
def entry(o,g):
    who=f"{o['name']} (@{o['username']})" if o.get('username') else 'unknown'
    url=f"https://x.com/{o.get('username') or 'i'}/status/{o['id']}"
    o['url']=url
    q='\n'.join('> '+l for l in o['text'].split('\n'))
    return f"\n### {who} — {o['date'][:10]}\n- Type: {o['type']}\n- Gist: {g}\n- URL: {url}\n\n{q}\n"
report=[]
proj={}
for o in items:
    t,ps,g=M[o['id']]
    e=entry(o,g)
    with open(f"{base}/x-notes/by-topic/{t}.md",'a') as f: f.write(e)
    for p in ps:
        proj.setdefault(p,[]).append(e)
    report.append((o['id'],o['url'],t,ps,g))
for p,es in proj.items():
    fn=f"{base}/{p}/x-notes.md"
    os.makedirs(os.path.dirname(fn),exist_ok=True)
    if not os.path.exists(fn): open(fn,'w').write(f"# X notes for {p}\n\nFrom @wdycjohn bookmarks and reposts.\n")
    with open(fn,'a') as f: f.write(f"\n## Daily run {now}\n"+''.join(es))
st=json.load(open(f'{base}/x-notes/state.json'))
for o in items:
    if o['id'] not in st['processed_ids']: st['processed_ids'].append(o['id'])
st['last_run']=now
json.dump(st,open(f'{base}/x-notes/state.json','w'),ensure_ascii=False,indent=1)
json.dump(report,open('/workspace/x_report.json','w'),ensure_ascii=False,indent=1)
print(len(items),len(st['processed_ids']))
for r in report: print(r)
