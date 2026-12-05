import json,datetime,os
items=json.load(open('/workspace/x_new.json'))
items=[i for n,i in enumerate(items) if i['id'] not in [j['id'] for j in items[:n]]]
M={
'2122633959888851130':('grok-bot-and-agents',['ai-adoption'],'Post on unslopping a vibecoded website.'),
'2122884523059036311':('us-politics',[],'DataRepublican disputes the Midas Project on NVIDIA China chips, tying it to Effective Altruism funding.'),
'2122825850076934279':('grok-bot-and-agents',['ai-adoption'],'Prompt to paste into Claude Code to act as a creative strategist.'),
'2123047320929402990':('markets-and-investing',['bitcoin'],'GTA V to GTA VI: Bitcoin $126 to $64,818, Nvidia $0.40 to $155, federal debt $16.7T to $40.7T.'),
'2122906392969232791':('markets-and-investing',[],'Supercut of SpaceX CFO chat with Gavin Baker, for SpaceX investors.'),
'2122769775386579250':('misc',[],'Equinor, Europe\'s largest gas supplier, says it is under cyberattack.'),
'2122932904678355451':('misc',[],'Media-only post with no text context.'),
'2122707848786284962':('markets-and-investing',['gpu-hosting'],'First OTC option on GPU rental prices: Hyperbolic hedges B200 rental revenue with a put (Architect, Luxor, Silicon Data index).'),
'2122891628155474041':('faith-and-religion',[],'Encouragement that God holds your hand when you feel like giving up.'),
'2122854316536967359':('misc',[],'Pitch that Starlink keeps you online when grid, cable and cell fail.'),
'2122912156664692875':('misc',[],'Petition campaign #bringjensenback, asks people to keep signing the letter.'),
'2122188972046590421':('us-politics',[],'Lyn Alden: a good man with power fixes things only ~30 years; durable institutions are needed.'),
'2122747824274084228':('us-politics',[],'Post blaming Hochul and MTA over congestion pricing and fares, mocking an NYC woman.'),
'2122891550266921171':('fraud-and-scams',['fraud-investigation'],'Homeless NGO funding by state (CA 1,219 NGOs, $2.2B/yr) framed as fraud.'),
'1897954924337467555':('misc',[],'Musk (Mar 2025): Starlink not allowed in South Africa because he is not black.'),
'2122771386456551516':('grok-bot-and-agents',['ai-adoption'],'Five Bots now hold full-time roles on an accounting team handling order-to-cash.'),
'2122821904041951490':('bitcoin',['bitcoin'],'Bitcoin is the network still running flawlessly.'),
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
