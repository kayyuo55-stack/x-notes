
import json,os,datetime
items=json.load(open('/workspace/projects/x-notes/scripts/new_1120.json'))
base='/workspace/projects';now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
proj={}
for o in items:
    t,ps,g=o['m'];url=f"https://x.com/{o['username']}/status/{o['id']}"
    q='\n'.join('> '+l for l in o['text'].split('\n'))
    e=f"\n### {o['author']} (@{o['username']}) — {o['date'][:10]}\n- Type: repost\n- Gist: {g}\n- URL: {url}\n\n{q}\n"
    open(f"{base}/x-notes/by-topic/{t}.md",'a').write(e)
    for p in ps: proj.setdefault(p,[]).append(e)
for p,es in proj.items():
    fn=f"{base}/{p}/x-notes.md";os.makedirs(os.path.dirname(fn),exist_ok=True)
    if not os.path.exists(fn): open(fn,'w').write(f"# X notes for {p}\n\nFrom @wdycjohn bookmarks and reposts.\n")
    open(fn,'a').write(f"\n## Daily run {now}\n"+''.join(es))
st=json.load(open(f'{base}/x-notes/state.json'))
for o in items:
    if o['id'] not in st['processed_ids']: st['processed_ids'].append(o['id'])
st['last_run']=now
json.dump(st,open(f'{base}/x-notes/state.json','w'),ensure_ascii=False,indent=1)
print(len(items),len(st['processed_ids']))
