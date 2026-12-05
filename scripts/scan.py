import json,re,sys
def load(f):
  s=open(f).read(); i=s.find('{'); j=s.rfind('}')
  return json.loads(s[i:j+1])
for f in sys.argv[1:]:
  try: d=load(f)
  except Exception as e: print(f,'ERR',e); continue
  inc=d.get('includes',{}); u={x['id']:x['username'] for x in inc.get('users',[])}
  for p in d.get('data',[])+inc.get('tweets',[]):
    t=(p.get('note_tweet') or {}).get('text') or p.get('text','')
    if re.search(r'meeting|会议|开会|colleague|同事|acronym|manager|first principles|work ethic|leave .*meeting',t,re.I):
      print('---',f[:8],u.get(p.get('author_id'),p.get('author_id')),p.get('created_at'),p['id']); print(t[:500].replace('\n',' '))
  print(f[:8],'meta',d.get('meta'))
