
import json,os,datetime
d=json.load(open('/workspace/projects/x-notes/scripts/w1125.json'))
sp='/workspace/projects/x-notes/state.json';s=json.load(open(sp))
for i in d['items']:
    t,projs=d['topic'][i['id']]
    url=i.get('url') or 'https://x.com/%s/status/%s'%(i.get('username') or 'i',i['id'])
    blk='\n### %s (@%s) — %s\n- Type: %s\n- Gist: %s\n- URL: %s\n\n%s\n'%(i.get('username'),i.get('username'),(i.get('date') or '')[:10],i['type'],d['gist'][i['id']],url,'\n'.join('> '+l for l in i['text'].split('\n')))
    open('/workspace/projects/x-notes/by-topic/%s.md'%t,'a').write(blk)
    for p in projs:
        os.makedirs('/workspace/projects/'+p,exist_ok=True)
        open('/workspace/projects/%s/x-notes.md'%p,'a').write(blk)
    s['processed_ids'].append(i['id'])
s['last_run']=datetime.datetime.utcnow().isoformat()+'Z'
json.dump(s,open(sp,'w'),indent=1)
print(len(s['processed_ids']))
