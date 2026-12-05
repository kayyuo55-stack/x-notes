import json,sys
lines=open(sys.argv[1]).read().splitlines()
d=json.loads([l for l in lines if l.startswith('{')][0])
s=set(json.load(open('/workspace/projects/x-notes/state.json'))['processed_ids'])
print(d.get('meta'))
for p in d['data']:
    refs=p.get('referenced_tweets',[])
    r=[x for x in refs if x['type']=='retweeted']
    q=[x for x in refs if x['type']=='quoted']
    if r: tid=r[0]['id'];kind='repost'
    elif q: tid=p['id'];kind='quote'
    else: tid=p['id'];kind='own/reply' if refs else 'own'
    print(p['created_at'],kind,p['id'],tid,'NEW' if tid not in s and p['id'] not in s else 'old', p['text'][:70].replace('\n',' '))
