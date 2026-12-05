import json,sys
t=open(sys.argv[1]).read();t=t[t.index('{'):t.rindex('}')+1];d=json.loads(t)
print(d['meta'], len(d.get('data',[])), d['data'][-1]['created_at'] if d.get('data') else '')
