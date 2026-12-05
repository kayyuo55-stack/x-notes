import json
def load(f):
    lines=open(f).read().splitlines()
    return json.loads([l for l in lines if l.startswith('{')][0])
s=set(json.load(open('/workspace/projects/x-notes/state.json'))['processed_ids'])
b=load('/cursor/stores/user/grok-bot/agents/68809eff-1fde-4763-8ae0-29939acafce7/assets/76c9cf0425cfaf0d598cff9664d23c825a50da8c32747009f627f088b975c8b6.txt')
r=load('/cursor/stores/user/grok-bot/agents/68809eff-1fde-4763-8ae0-29939acafce7/assets/1ff2a40b446525d3230976c746887504920b6ae9fdd84095a9c8269648593978.txt')
users={}
for d in (b,r):
    for u in d.get('includes',{}).get('users',[]): users[u['id']]=u
inc={t['id']:t for t in r.get('includes',{}).get('tweets',[])}
def full(t): return (t.get('note_tweet') or {}).get('text') or t['text']
out=[]
for p in b['data']:
    if p['id'] not in s: out.append(dict(id=p['id'],type='bookmark',author_id=p['author_id'],date=p['created_at'],text=full(p)))
for p in r['data']:
    refs=p.get('referenced_tweets',[])
    rt=[x for x in refs if x['type']=='retweeted']
    q=[x for x in refs if x['type']=='quoted']
    if rt:
        t=inc.get(rt[0]['id'])
        if rt[0]['id'] in s: continue
        out.append(dict(id=rt[0]['id'],type='repost',author_id=t['author_id'] if t else None,date=t['created_at'] if t else p['created_at'],text=full(t) if t else full(p)))
    elif q and p['id'] not in s:
        t=inc.get(q[0]['id'])
        txt=full(p)
        if t: txt+="\n\n[Quoted @%s]: %s"%(users.get(t['author_id'],{}).get('username','?'),full(t))
        out.append(dict(id=p['id'],type='quote post',author_id=p['author_id'],date=p['created_at'],text=txt,quoted_id=q[0]['id']))
for o in out:
    u=users.get(o['author_id'],{}); o['name']=u.get('name'); o['username']=u.get('username')
json.dump(out,open('/workspace/x_new.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['id'],o['type'],o['username'],o['date'][:10],'\n   ',o['text'][:400].replace('\n',' '))
