import json,glob,re,datetime
def load(f):
    t=open(f).read();t=t[t.index('{'):t.rindex('}')+1];return json.loads(t)
items={}
b=load('3cdfa43a-b623-49cd-9157-3c790e196321.txt')
users={u['id']:u for u in b['includes']['users']}
folder={'2006265928187625642'}
for p in b['data']:
    u=users.get(p['author_id'],{})
    items[p['id']]=dict(id=p['id'],kind='bookmark',folder='LLM' if p['id'] in folder else '',author=f"{u.get('name','?')} (@{u.get('username','?')})",date=p['created_at'],text=(p.get('note_tweet') or {}).get('text',p['text']),url=f"https://x.com/{u.get('username','i')}/status/{p['id']}")
pages=['57b9faf3-b0d2-4ce5-8eac-05303c5f93ec.txt','fc40f27f-634a-4d07-8b92-940cea24c110.txt','ee91baec-adfa-4e48-a46a-298bcfb2f2e4.txt','df3f95c5-8bc7-4534-b410-7ba7c3cf7b30.txt','c3b15601-8930-4141-8087-ce58678f0938.txt','b2793aad-b2b3-4336-b79a-5bdad643e7ac.txt','72585bef-471f-4bb8-9b67-2b3de0b12e12.txt','5df156ba-f16f-4373-b34e-bad803b5a4f5.txt']
quotes=0;missing=0
for f in pages:
    d=load(f);inc=d.get('includes',{});tw={t['id']:t for t in inc.get('tweets',[])};us={u['id']:u for u in inc.get('users',[])}
    for p in d['data']:
        for r in p.get('referenced_tweets',[]):
            if r['type'] not in('retweeted','quoted'):continue
            if r['type']=='quoted':quotes+=1
            o=tw.get(r['id'])
            if not o: missing+=1;continue
            u=us.get(o.get('author_id'),{})
            k=o['id']
            if k in items: items[k]['kind']+='+repost';continue
            items[k]=dict(id=k,kind='repost' if r['type']=='retweeted' else 'quote',repost_id=p['id'],repost_date=p['created_at'],folder='',author=f"{u.get('name','?')} (@{u.get('username','?')})",date=o.get('created_at',''),text=(o.get('note_tweet') or {}).get('text',o.get('text','')),url=f"https://x.com/{u.get('username','i')}/status/{k}")
json.dump(dict(items=list(items.values()),quotes=quotes,missing=missing),open('/workspace/xn_items.json','w'))
print(len(items),quotes,missing,sum('bookmark' in i['kind'] for i in items.values()))
