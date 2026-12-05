import json,datetime,os
items=json.loads("[{\"id\":\"2124039188601307386\",\"u\":\"recreatings\",\"n\":\"recreatings\",\"d\":\"2026-11-21\",\"t\":\"Repost\",\"tx\":\"the uncle i convinced to buy bitcoin at $126,000 (media)\",\"top\":\"bitcoin\",\"ps\":[\"bitcoin\"],\"g\":\"Meme about the uncle talked into buying Bitcoin at $126,000.\"},{\"id\":\"2123973108155466139\",\"u\":\"DeepLeaksHQ\",\"n\":\"DeepLeaksHQ\",\"d\":\"2026-11-21\",\"t\":\"Repost\",\"tx\":\"ELECTION FRAUD IN VIRGINIA⁉️\\n\\nA voter shows that they have Trump spelled incorrectly as Triump.\\n\\nIs that so votes won’t register for Trump?\",\"top\":\"us-politics\",\"ps\":[],\"g\":\"Claim that a Virginia ballot misspelled Trump as 'Triump'.\"},{\"id\":\"2123950603101675569\",\"u\":\"BrianRoemmele\",\"n\":\"Brian Roemmele\",\"d\":\"2026-11-21\",\"t\":\"Repost\",\"tx\":\"FYI:\\n\\nARTEX is open-source code that does not run on its own. It has no language model inside it. Read that 5 times.\\n\\nThe framework sends goals written in plain language to external models and receives the steps those models generate. The FBI advisory lists the models it …\",\"top\":\"grok-bot-and-agents\",\"ps\":[],\"g\":\"Roemmele clarifies ARTEX is open-source orchestration code with no model inside, citing an FBI advisory.\"},{\"id\":\"2123946259329249320\",\"u\":\"higgsfield_ai\",\"n\":\"higgsfield_ai\",\"d\":\"2026-11-21\",\"t\":\"Repost\",\"tx\":\"Claude built a Miami-style town in Blender with 2,538 assets.\\n\\nRendered in Unreal Engine on Higgsfield GPU Harness in 74 minutes.\",\"top\":\"grok-bot-and-agents\",\"ps\":[\"ai-adoption\"],\"g\":\"Claude built a 2,538-asset Blender town, rendered on Higgsfield GPUs in 74 minutes.\"},{\"id\":\"2123915144073785378\",\"u\":\"Jason\",\"n\":\"Jason\",\"d\":\"2026-11-20\",\"t\":\"Repost\",\"tx\":\"(link only) https://t.co/C7hi5bTdsO\",\"top\":\"misc\",\"ps\":[],\"g\":\"Link-only post by Jason, no text context.\"},{\"id\":\"2123414633935520052\",\"u\":\"DerickCarneiro_\",\"n\":\"Derick Carneiro\",\"d\":\"2026-11-19\",\"t\":\"Bookmark\",\"tx\":\"I’m 22, I’ve written ads and VSLs that sold over $300M, and I trained 90% of the copywriters and creative strategists in Brazil.\\n\\nThis is the first time I’ve written an article showing my process for creating ads. Article: how I write ads that make strangers buy\",\"top\":\"marketing-and-ads\",\"ps\":[\"ecommerce\"],\"g\":\"Article on one copywriter's process for writing ads that sell.\"},{\"id\":\"2123789428862660980\",\"u\":\"KobeissiLetter\",\"n\":\"The Kobeissi Letter\",\"d\":\"2026-11-20\",\"t\":\"Bookmark\",\"tx\":\"Article: -$6 Trillion In 45 Days: Is This A \\\"Bubble\\\" Or An Opportunity?\",\"top\":\"markets-and-investing\",\"ps\":[],\"g\":\"Kobeissi article on a $6T market drop in 45 days: bubble or opportunity.\"}]")
b='/workspace/projects/'
now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
proj={}
for o in items:
    url=f"https://x.com/{o['u']}/status/{o['id']}"
    o['url']=url
    e=f"\n### {o['n']} (@{o['u']}) — {o['d']}\n- Type: {o['t']}\n- Gist: {o['g']}\n- URL: {url}\n\n"+'\n'.join('> '+l for l in o['tx'].split('\n'))+"\n"
    open(b+'x-notes/by-topic/'+o['top']+'.md','a').write(e)
    for p in o['ps']: proj.setdefault(p,[]).append(e)
for p,es in proj.items():
    fn=b+p+'/x-notes.md'; os.makedirs(os.path.dirname(fn),exist_ok=True)
    if not os.path.exists(fn): open(fn,'w').write(f"# X notes for {p}\n\nFrom @wdycjohn bookmarks and reposts.\n")
    open(fn,'a').write(f"\n## Daily run {now}\n"+''.join(es))
st=json.load(open(b+'x-notes/state.json'))
for o in items: st['processed_ids'].append(o['id'])
st['last_run']=now
json.dump(st,open(b+'x-notes/state.json','w'),ensure_ascii=False,indent=1)
print(len(items),len(st['processed_ids']))
