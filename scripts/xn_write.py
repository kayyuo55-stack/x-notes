import json,re,os,datetime
d=json.load(open('xn_items.json'));items=d['items']
R=lambda p:re.compile(p,re.I)
topics=[
('bitcoin',R(r'bitcoin|btc|\$sats|21m|bitkey|比特币|satoshi|strike')),
('fraud-and-scams',R(r'fraud|scam|骗|whistleblower|racketeer|indicted')),
('texas-senate-race',R(r'talarico|paxton|texas|texans')),
('faith-and-religion',R(r'bible|god|jesus|church|christian|圣经|上帝|基督|prayer|worship|ecclesiastes|religion|archbishop|islam')),
('us-politics',R(r'trump|vance|republican|democrat|vote|voting|socialis|communis|omar|pelosi|hochul|charlie kirk|ice |election|press secretary|white house|graham|obama|jacobin|nyc|minnesota|riot|lindsey|mike lee|press sec|kirk|felon')),
('china-and-world',R(r'xi jinping|习近平|china|ccp|中共|共产|台灣|光化門|jimmy lai|france|paris|dhs|工卡')),
('robotics-and-hardware',R(r'robot|hardware|esp32|muse gadget|pcb|电路板|drone|kindle|apple watch|ipod|btclock|neuralink|simready|机械臂|amd|rtx|显卡|gpu|webgpu')),
('ai-video-and-creative',R(r'video|视频|suno|music|manga|3d|blender|动画|短剧|数字人|声音克隆|voice|emoji|midjourney|photograph|motion design|splat|课件|image')),
('ecommerce-and-business-ideas',R(r'ecommerce|电商|带货|shop|sell|aliexpress|poshmark|出海|创业|startup|founder|商机|赚钱|money|revenue|business|摆摊|leads|cold email|advertis|小红书|a16z|speedrun|directory')),
('grok-bot-and-agents',R(r'grok ?bot|grokbot|@bot|grok|agent|skill|jev|haggle|claude|codex|cursor|opus|gpt|gemini|llm|rag|obsidian|karpathy|mcp|github|open.?source|开源|ai')),
]
def topic(t):
    for n,r in topics:
        if r.search(t): return n
    return 'misc'
proj={'bitcoin':['bitcoin'],'fraud-and-scams':['fraud-investigation'],'texas-senate-race':[],'us-politics':[],'robotics-and-hardware':['robotics'],'ai-video-and-creative':['spiral-ai-videos'],'ecommerce-and-business-ideas':['ecommerce'],'grok-bot-and-agents':['ai-adoption']}
extra=[('elder-scam',R(r'scam|骗')),('gpu-hosting',R(r'gpu|rtx|显卡|nvidia|nebius')),('trump-posts-analysis',R(r'trump|realdonaldtrump')),('hvac-marketing',R(r'plumb|hvac|home service|small business')),('therapy-book',R(r'gendlin|focusing|therap|内心感受')),('data-brokerage',R(r'data broker|\bdata\b.*(sell|privacy)|privacy|copyright law')),('ai-adoption',R(r'small business|muse for small')),('ecommerce',R(r'ecommerce|电商|带货|poshmark|aliexpress'))]
counts={};pc={};by={}
for i in items:
    t=i['text'];i['topic']=topic(t+' '+i['author']);by.setdefault(i['topic'],[]).append(i)
    ps=set(proj.get(i['topic'],[]))
    for s,r in extra:
        if r.search(t):ps.add(s)
    if i['topic']=='us-politics' and 'realDonaldTrump' in i['author']:ps.add('trump-posts-analysis')
    i['projects']=sorted(ps)
def gist(t):
    s=re.sub(r'https?://\S+','',t).strip().split('\n')[0]
    return (s[:140]+'…') if len(s)>140 else (s or '(media/link only)')
def block(i):
    f=f" · folder: {i['folder']}" if i['folder'] else ''
    return f"### {i['author']} — {i['date'][:10]}\n- Type: {i['kind']}{f}\n- Gist: {gist(i['text'])}\n- URL: {i['url']}\n\n> "+i['text'].replace('\n','\n> ')+"\n\n"
base='/workspace/projects/x-notes';os.makedirs(base+'/by-topic',exist_ok=True)
for n,L in by.items():
    L.sort(key=lambda x:x['date'],reverse=True)
    open(f'{base}/by-topic/{n}.md','w').write(f"# {n}\n\n{len(L)} items from @wdycjohn bookmarks and reposts.\n\n"+''.join(block(i) for i in L))
now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
for i in items:
    for s in i['projects']:
        pc.setdefault(s,[]).append(i)
for s,L in pc.items():
    assert s!='thought-patterns'
    os.makedirs(f'/workspace/projects/{s}',exist_ok=True)
    p=f'/workspace/projects/{s}/x-notes.md';new=not os.path.exists(p)
    with open(p,'a') as fh:
        if new: fh.write(f"# X notes for {s}\n\nFrom @wdycjohn bookmarks and reposts.\n\n")
        fh.write(f"## Backfill {now}\n\n"+''.join(block(i) for i in sorted(L,key=lambda x:x['date'],reverse=True)))
nb=sum('bookmark' in i['kind'] for i in items);nr=sum('repost' in i['kind'] for i in items)
idx=f"# X notes index\n\nLast run: {now}. {len(items)} unique items: {nb} bookmarks, {nr} reposts ({d['quotes']} quote posts seen). Bookmark folder: LLM (1 item).\n\n| Topic | Count |\n|---|---|\n"+''.join(f"| [{n}](by-topic/{n}.md) | {len(L)} |\n" for n,L in sorted(by.items(),key=lambda x:-len(x[1])))
idx+="\n## Projects\n\n| Project | Items |\n|---|---|\n"+''.join(f"| {s} | {len(L)} |\n" for s,L in sorted(pc.items(),key=lambda x:-len(x[1])))
idx+="\nReposts backfilled only back to Sept 2026 (8 pages); older history not yet read.\n"
open(base+'/index.md','w').write(idx)
json.dump({'processed_ids':[i['id'] for i in items],'last_run':now,'repost_oldest_cursor_token':'see notes','reposts_backfilled_to':'2026-09-10'},open(base+'/state.json','w'),indent=1)
print(idx)
for i in by.get('misc',[]): print('MISC',i['url'],gist(i['text'])[:60])
