import json,os,datetime
d=json.load(open('/workspace/projects/x-notes/scripts/w1201.json'))
sp='/workspace/projects/x-notes/state.json';s=json.load(open(sp))
for i in d:
    blk='\n### %s (@%s) — %s\n- Type: %s\n- Gist: %s\n- URL: %s\n\n%s\n'%(i['author'],i['username'],i['date'],i['kind'],i['gist'],i['url'],'\n'.join('> '+l for l in i['text'].split('\n')))
    open('/workspace/projects/x-notes/by-topic/%s.md'%i['t'],'a').write(blk)
    for p in i['projs']:
        os.makedirs('/workspace/projects/'+p,exist_ok=True)
        open('/workspace/projects/%s/x-notes.md'%p,'a').write(blk)
    s['processed_ids'].append(i['id'])
s['last_run']=datetime.datetime.utcnow().isoformat()+'Z'
json.dump(s,open(sp,'w'),indent=1)
print(len(s['processed_ids']))
