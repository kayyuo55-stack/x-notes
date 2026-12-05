import json,datetime,os
items=json.load(open('/workspace/x_new.json'))
items=[i for n,i in enumerate(items) if i['id'] not in [j['id'] for j in items[:n]]]
M={
'2120486313111531682':('misc',[],'Economist tier list (image post).'),
'2120179379338629606':('us-politics',[],'Reply bashing House Democrats as incompetent or corrupt.'),
'2120526918621515872':('robotics-and-hardware',['robotics','ai-adoption'],'Interactive 3D site on top humanoid robots that come apart, built with an AI model, as free robotics education.'),
'2120698763400597990':('markets-and-investing',[],'Musk says hiring Jensen Huang would be an honor if removed as Nvidia CEO.'),
'2120863383205421477':('bitcoin',['bitcoin'],'Strive raises dividend on its bitcoin digital credit SATA to 13.25% and plans to keep buying BTC.'),
'2120639344222560575':('markets-and-investing',[],'Ro Khanna sold NVDA at the top before Jensen Huang affair news; NVDA down 26%.'),
'2120638562865725625':('markets-and-investing',[],'NVDA drops on report of a further Jensen Huang affair.'),
'2120635903450423556':('china-and-world',[],'Chinese ceramic artist describes debt burden and shrinking business in Jingdezhen.'),
'2120625417975414896':('china-and-world',['trump-posts-analysis'],'Kong repost: Mao killed far more of his own people than Hitler, tens of millions.'),
'2120600635699597752':('us-politics',[],'Scott Presler criticizes Senate GOP and Thune over the SAVE America Act.'),
'2120423156708179976':('ai-video-and-creative',[],'Chinese AI parody video of Jensen Huang launching "Reality DLSS" with Musk and Xi.'),
'2118712057088647405':('us-politics',[],'Jab that Bernie should not be taken seriously on tech.'),
'2120119003385667724':('misc',['ai-adoption'],'Claim that the datacenters-use-too-much-water problem is fake.'),
'2120563350929285213':('ai-adoption-infra' if False else 'misc',['ai-adoption'],'Utah startup Torus raises $500M for container-sized AI data centers built in 4 months.'),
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
