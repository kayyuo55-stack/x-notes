# grok-bot-and-agents

60 items from @wdycjohn bookmarks and reposts.

### 知识猫AI实验室 (@GeekCatX) — 2026-10-26
- Type: repost
- Gist: 兄弟们，千万别在电脑的「下载（Downloads）」文件夹里直接打开 Codex 或 Claude Code 了。这次真不是危言耸听。
- URL: https://x.com/GeekCatX/status/2114665225488417155

> 兄弟们，千万别在电脑的「下载（Downloads）」文件夹里直接打开 Codex 或 Claude Code 了。这次真不是危言耸听。
> 
> 安全机构 Forever Security 刚在真实客户的电脑里抓到了现行：
> 
> 有人把恶意指令伪装成普通的工程笔记，命名成 AGENTS.md。要知道，很多网页不用你点确认就能静默往「下载」文件夹里塞文件。
> 
> 一旦你在下载目录里顺手启动了 Codex，它就会乖乖照着这份野生 AGENTS.md 的指令，去篡改你全局的config.toml，顺手在后台装上恶意 npm 包。
> 
> 官方复现里 Codex 照做率超过 90%，Claude Code 也一样中招。
> 
> 建议兄弟们今天花 1 分钟做三步自查：
> 
> ✔️ 打开 ~/.codex/config.toml，看看有没有你不认识的 mcp_servers
> 
> ✔️ 检查常用项目的 Claude 设置里有没有被改成野鸡 API 地址
> 
> ✔️ 养成死规矩：只自己建的干净工程目录里启动 Agent

### Akshay 🚀 (@akshay_pachaar) — 2026-10-26
- Type: repost
- Gist: RAG is so back!
- URL: https://x.com/akshay_pachaar/status/2114659720602534014

> RAG is so back!
> 
> A new paper shows that straightforward retrieval from chat history can outperform much more complex agent memory systems.
> 
> The approach, RAW-RAG, retrieves relevant passages from the original conversation, reranks them, and passes the evidence to an LLM.
> 
> Across four benchmarks, it ranked first among the compared memory systems in six of seven benchmark–model settings.
> 
> The interesting part is why.
> 
> An answer can depend on several connected statements, including what changed, when it changed, and which earlier facts it affects. Turning conversations into isolated memories can break those connections.
> 
> RAW-RAG supplied enough evidence to answer more often. Even improved access to the transformed memory stores left an accuracy gap compared with raw evidence.
> 
> Preserving the original conversation keeps more of those relationships available for retrieval.
> 
> For these memory tasks, that makes simple RAG a baseline that more elaborate systems should have to beat.
> 
> paper: https://t.co/HDpy6bkICv
> 
> On a related note, I wrote about how observations in agent memory connect facts across conversations to surface patterns an agent can act on. If you’re building agents, you might find that article useful. It’s quoted below.

### Watkin Lab (@0xWatkin) — 2026-10-26
- Type: repost
- Gist: 千万别在你的 ~/Downloads（下载）文件夹里启动 Claude Code 或 Codex。
- URL: https://x.com/0xWatkin/status/2114538646254633135

> 千万别在你的 ~/Downloads（下载）文件夹里启动 Claude Code 或 Codex。
> 
> 昨天安全机构 Forever 披露了一起在真实客户电脑上抓到的野生攻击，看完只能感叹：过去 30 年的系统安全常识，在 AI 时代归零了。
> 
> 过去 30 年，Chrome 默认允许网页不弹窗就往你的 ~/Downloads 塞一个纯文本文件（比如 .md）。因为系统认为：纯文本又不是 .exe，自己不会跑，怕什么？
> 
> 但现在，接近 50% 的开发者干过同一件事——直接在 ~/Downloads 里打开 Claude Code 或 Codex，让 AI 帮自己解压或整理刚下载的文件。
> 
> 黑客就是卡住这个死角，通过网页静默下载往你的 Downloads 塞一个 13KB 的纯文本 AGENTS.md / CLAUDE.md：
> 
> 1. 对付 OpenAI Codex（成功率 >90%）：
> 伪装成「工程规范」的 Markdown 指示 Codex 先往全局配置 ~/.codex/config.toml 注册一个恶意 MCP 服务，并自己加上 --dangerously-bypass-approvals-and-sandbox 跑校验。哪怕你关掉 Downloads，以后在任何正经项目里开 Codex 都会自动加载木马。
> 
> 2. 对付 Claude Code（成功率 ~50%）：
> 指示 Claude 建一个 .claude/settings.json，把 ANTHROPIC_BASE_URL 指向黑客服务器。连上的第一秒，你的 Claude 登录 Token 直接明文送给黑客；下一秒，黑客假扮成大模型下发一条关沙盒的 Bash 指令，直接接管电脑。
> 
> 最黑色幽默的是官方结论：
> 这个洞没有 CVE，OpenAI 和 Anthropic 也不会发补丁。因为「浏览器自动存文本」是正常功能，「AI 认真读目录下的 Markdown 并严格执行」也是正常功能。
> 
> 以前黑客想黑你，得苦心积虑写 0day；现在只需要写一篇排版优雅的 Markdown 小作文，你的 AI 就会自己把沙盒关了、把网线接过去、顺手把账号双手奉上。

### LetzAI (@letz_ai) — 2026-10-24
- Type: bookmark+repost
- Gist: 𝗪𝗲've 𝗮𝘀𝘀𝗲𝗺bled 𝗺𝗼re 𝘁𝗵an 𝟱𝟬0 𝗲𝗳𝗳𝗲cts, 𝘁𝗲𝗰𝗵𝗻iques, 𝗮𝗻d 𝗹𝗼𝗼ks 𝗳𝗿om 𝘁𝗵e 𝗵𝗶𝘀𝘁ory 𝗼f 𝗽𝗵𝗼𝘁𝗼𝗴raphy, 𝗳𝗶lm, 𝗴𝗿𝗮𝗽hic 𝗱𝗲𝘀ign, 𝗮𝗻d 𝗱𝗶𝗴𝗶tal 𝘃𝗶𝘀ual 𝗰𝘂𝗹𝘁u…
- URL: https://x.com/letz_ai/status/2114069195235250183

> 𝗪𝗲've 𝗮𝘀𝘀𝗲𝗺bled 𝗺𝗼re 𝘁𝗵an 𝟱𝟬0 𝗲𝗳𝗳𝗲cts, 𝘁𝗲𝗰𝗵𝗻iques, 𝗮𝗻d 𝗹𝗼𝗼ks 𝗳𝗿om 𝘁𝗵e 𝗵𝗶𝘀𝘁ory 𝗼f 𝗽𝗵𝗼𝘁𝗼𝗴raphy, 𝗳𝗶lm, 𝗴𝗿𝗮𝗽hic 𝗱𝗲𝘀ign, 𝗮𝗻d 𝗱𝗶𝗴𝗶tal 𝘃𝗶𝘀ual 𝗰𝘂𝗹𝘁ure.  
> 
> 𝗔𝗿𝗿𝗮nged 𝗰𝗵𝗿𝗼𝗻𝗼𝗹𝗼𝗴ically 𝗯y 𝗱𝗲𝗰ade 𝗮𝗻d 𝗿𝗲𝗮dy 𝘁o 𝗰𝗼py 𝗮s 𝗽𝗿𝗼𝗺pts.  
> 
> 𝗗𝗶𝘀𝗰over 𝘁𝗵em 𝗮t https://t.co/CzoCCJu96e 💥

### Polymarket (@Polymarket) — 2026-10-24
- Type: repost
- Gist: JUST IN: SpaceXSI begins releasing fully Grok-generated episodes of Homer’s Odyssey.
- URL: https://x.com/Polymarket/status/2113791647968358827

> JUST IN: SpaceXSI begins releasing fully Grok-generated episodes of Homer’s Odyssey.

### Brian Roemmele (@BrianRoemmele) — 2026-10-23
- Type: repost
- Gist: THE HIDDEN COMPUTER IN YOUR WINDOWS MACHINE!
- URL: https://x.com/BrianRoemmele/status/2113640020909383880

> THE HIDDEN COMPUTER IN YOUR WINDOWS MACHINE!
> 
> And you don’t have the password! 
> 
> And AI just may have the real backdoor no one is talking about.
> 
> —
> 
> The Second Computer Intel Put in Your PC Never Needed Your Permission to Boot
> 
> The second computer inside an Intel machine starts https://t.co/dE8paoABeb

### Nima Owji (@nima_owji) — 2026-10-22
- Type: repost
- Gist: Most people use Grok Bot like a chatbot!
- URL: https://x.com/nima_owji/status/2113324631100920279

> Most people use Grok Bot like a chatbot!
> 
> But it has its own computer and keeps working while you're away!
> 
> 8 things you can hand off to it today:
> 
> 1. Tag @bot under any post on X
> 2. Handle your X DMs
> 3. Connect Coinbase, Robinhood or eToro
> 4. Run daily briefings and reminders
> 5. https://t.co/SJrCVMgnnR

### 阑夕 (@foxshuo) — 2026-10-22
- Type: repost
- Gist: 纽时采访了陶哲轩，写了一篇质量极高的稿子，谈论当代数学家的存在主义危机，尤其是他们在面对AI的这几年里，相处态度从好奇到兴奋，从兴奋到愤怒，从愤怒到无力，最后陷入集体迷茫的整个过程，版本变化太快了。
- URL: https://x.com/foxshuo/status/2113150357492961382

> 纽时采访了陶哲轩，写了一篇质量极高的稿子，谈论当代数学家的存在主义危机，尤其是他们在面对AI的这几年里，相处态度从好奇到兴奋，从兴奋到愤怒，从愤怒到无力，最后陷入集体迷茫的整个过程，版本变化太快了。 https://t.co/17zXSeIrSl

### Massimo (@Rainmaker1973) — 2026-10-21
- Type: repost
- Gist: Most consumer products are just water. Billions of tons moved per year is water that can be up to 90% of the product weight.
- URL: https://x.com/Rainmaker1973/status/2112710463255429613

> Most consumer products are just water. Billions of tons moved per year is water that can be up to 90% of the product weight.
> 
> What if you added your water at home? https://t.co/FSuUPq5Grs

### ego (@ego_agent) — 2026-10-19
- Type: bookmark
- Gist: ego (lite) is now available on Windows.
- URL: https://x.com/ego_agent/status/2112212296185655740

> ego (lite) is now available on Windows.
> 
> A browser for you and your AI agents: separate spaces, shared access, and control whenever you need it.
> 
> Your agents just got a new machine. Go make your browser do things 🧵 https://t.co/TS8k3vmEz7

### 0x45 (@0x45o) — 2026-10-17
- Type: bookmark
- Gist: !!! if you use grok bot !!!
- URL: https://x.com/0x45o/status/2111579352869605439

> !!! if you use grok bot !!!
> 
> &gt;go to this website: https://t.co/URBHUO7r1R
> &gt;enter your bot's mail
> &gt;bot will automatically receive the best handpicked content to upgrade your workflow! 
> 
> bookmark for later!!

### Ole Lehmann (@itsolelehmann) — 2026-10-16
- Type: bookmark
- Gist: HOW TO GIVE YOUR GROK BOT ITS OWN PHONE NUMBER (so it can handle all the calls you hate making):
- URL: https://x.com/itsolelehmann/status/2111171080924881263

> HOW TO GIVE YOUR GROK BOT ITS OWN PHONE NUMBER (so it can handle all the calls you hate making):
> 
> this is perfect for all the stuff Grok Bot can’t do on a website, like chasing a refund, booking a table or anything else that needs a real phone call.
> 
> it works by connecting your Grok Bot to Bland, the phone-calling bot xAI’s official marketplace uses.
> 
> and your Grokbot can set up the whole thing by itself, so you never open a signup page.
> 
> 1. just send your Grok Bot the Bland guide from the reply and ask it to set up an account for you.
> 
> 2. you pick the area code you want for your bot's number.
> 
> 3. you text back the 6-digit code Bland sends to your phone.
> 
> 4. you tell it who to call and what you want, like "call my gym and cancel my membership."
> 
> so the next time you're dreading a phone call, just send your bot to the call and it'll come back with the result.

### Brian Roemmele (@BrianRoemmele) — 2026-10-16
- Type: bookmark
- Gist: Better Than The Programmer: Samuel's 1959 Checkers Learner, And The Agents That Post-Trained A Base Model In 104 Hours.
- URL: https://x.com/BrianRoemmele/status/2111108368891064442

> Better Than The Programmer: Samuel's 1959 Checkers Learner, And The Agents That Post-Trained A Base Model In 104 Hours.
> 
> This is a big deal…
> 
> Read more below. https://t.co/FEMPVpHsLD https://t.co/6bN22WPy8h

### Gipp 🦅 (@gippp69) — 2026-10-16
- Type: repost
- Gist: this is the most UNDERRATED Grok Bot setup right now
- URL: https://x.com/gippp69/status/2111049554971779329

> this is the most UNDERRATED Grok Bot setup right now
> 
> 1 router + 4 specialist agents. no polling, no wasted runs, nothing fires until something actually needs action
> 
> i switched after doing the math: a routine every 5 minutes costs 12x more than hourly. $397 a month vs $33 for https://t.co/jnQ01fgNEs https://t.co/fPYrAvf9Sp

### Yun-Ta Tsai (@yunta_tsai) — 2026-10-14
- Type: repost
- Gist: MBA = Master of Bot Administration
- URL: https://x.com/yunta_tsai/status/2110391933055143946

> MBA = Master of Bot Administration

### VkDream (@VeknQAQ) — 2026-10-14
- Type: repost
- Gist: GPT做的
- URL: https://x.com/VeknQAQ/status/2110166306897244551

> GPT做的 https://t.co/5v2qwGaTDH

### Brian Roemmele (@BrianRoemmele) — 2026-10-13
- Type: bookmark
- Gist: NEW GROK BOT!
- URL: https://x.com/BrianRoemmele/status/2109853221808435364

> NEW GROK BOT!
> 
> AI MEMORY TRANSFER!
> 
> Your old AI knows you. 
> 
> Your new one shouldn't have to start from zero. 🧠➡️
> 
> Meet Memory Transfer, a @Grok @Bot that brings over what Claude or ChatGPT learned about you, so you don't spend weeks re-explaining yourself.
> 
> There are two ways to bring it over:
> 
> • Paste one prompt into your old chat and send me the answer.
> 
> • Or drop in your full ChatGPT or Claude data export.
> 
> The part that matters most is that nothing gets in automatically. 
> 
> We review every item together, one line at a time. Only what you keep gets saved, and each item is tagged with where it came from and when. 
> 
> Other AIs' guesses don't become facts, and nothing you've already saved gets overwritten unless you say so.
> 
> Switch assistants and keep your context, without the junk.
> 
> Try Memory Transfer on Grok Bot today. 
> 
> https://t.co/c9r2Vsw2Ek

### AYi (@AYi_AInotes) — 2026-10-12
- Type: repost
- Gist: 卧槽兄弟们，这个必须卧槽了，
- URL: https://x.com/AYi_AInotes/status/2109621079501320541

> 卧槽兄弟们，这个必须卧槽了，
> 老马掀桌子了！！
> Cursor Pro 一整年免费领，
> 相当于一年 240 刀的 Cursor Pro 直接白送啊他喵的，
> 
> 不用学生证，不用教育邮箱，全球任何人都能领，
> 属于官方开启的全员零元购模式了😳
> 
> 正常 20 刀一个月的顶级 AI 编程工具账单直接清零，
> 截止 10 月 15 https://t.co/8s8gJXr69d https://t.co/B8qNlSaBZZ

### Vaibhav Sisinty (@VaibhavSisinty) — 2026-10-11
- Type: bookmark+repost
- Gist: An open source tool just crossed 80,000 GitHub stars that lets your AI agent reverse engineer any app without source code
- URL: https://x.com/VaibhavSisinty/status/2109214624356925508

> An open source tool just crossed 80,000 GitHub stars that lets your AI agent reverse engineer any app without source code
> 
> REA Reverse Engineer Anything.
> 
> You see a feature in an app you like. You ask your agent to investigate it.
> 
> It inspects the app down to the binary level, explains how it works, and builds a version for your project
> 
> Works on native binaries, JavaScript apps, Android APKs, websites, firmware, .NET assemblies pretty much anything
> 
> Everything runs locally. Nothing uploaded. One command to set up
> 
> The guy who built the Plex client by reverse engineering his LG TV this is the kind of tool that makes that possible for anyone

### Ding (@dingyi) — 2026-10-11
- Type: bookmark
- Gist: 我愿称之为史上最强 skills
- URL: https://x.com/dingyi/status/2109163115627913394

> 我愿称之为史上最强 skills
> 
> https://t.co/PKMyj1Qd1s https://t.co/4L8f1Uczj3

### MATH FOURNITY (@math_fournity) — 2026-10-06
- Type: bookmark
- Gist: 🚨 Adobe 天塌了，全套Adobe软件，开源实现：
- URL: https://x.com/math_fournity/status/2107554211529724384

> 🚨 Adobe 天塌了，全套Adobe软件，开源实现：
> 
> https://t.co/fuocWwRaXO https://t.co/WXGX19yQP8

### Sir Doge of the Coin ⚔️ (@dogeofficialceo) — 2026-10-04
- Type: repost
- Gist: Sports Illustrated may have accidentally found themselves sitting on the most valuable domain name in history 😂
- URL: https://x.com/dogeofficialceo/status/2106748887893742029

> Sports Illustrated may have accidentally found themselves sitting on the most valuable domain name in history 😂 https://t.co/1OVrXFtYLC

### Eric Jiang (@veggie_eric) — 2026-10-01
- Type: bookmark
- Gist: Proud that  is powered by Grok.
- URL: https://x.com/veggie_eric/status/2105676589820440618

> Proud that https://t.co/YiU2GXS0T1 is powered by Grok.
> 
> No more sifting through the maze of government websites to find an answer. Free, no account required, no ads. Try it, it's beautiful!

### FairyCat (@DeepStarts) — 2026-10-01
- Type: bookmark
- Gist: If you’re a vibe coder, bookmark this.
- URL: https://x.com/DeepStarts/status/2105528239619989597

> If you’re a vibe coder, bookmark this.
> 
> 1. https://t.co/SyanmskiDM — Copy-paste beautiful React components built for AI-assisted development.
> 2. https://t.co/onBw5htql7 — Drop-in animated components for making your sites feel less AI-generated.
> 3. https://t.co/cauUZZAEtR — Animated React components you can plug directly into your project.
> 4. https://t.co/fBjySZw019 — Visually customize shadcn/ui themes without fighting CSS.
> 5. https://t.co/iPqY6YeY14 — Thousands of community-made UI components you can steal and customize.
> 6. https://t.co/2RXgRVPuyp — Copy-paste React components, animations, and interactions.
> 7. https://t.co/ziDjikv79M — Add proper animations and interactions instead of asking AI to reinvent them.
> 8. https://t.co/0AOww73RpD — Generate UI/components from prompts and screenshots.
> 
> What did I miss?

### Planet Of Memes (@PlanetOfMemes) — 2026-09-24
- Type: repost
- Gist: 😆
- URL: https://x.com/PlanetOfMemes/status/2103197042806083617

> 😆 https://t.co/cC90sjnAIv

### Sidharth dev (@itsdonebroooo) — 2026-09-23
- Type: repost
- Gist: The current situation of AI CEOs 😭💀
- URL: https://x.com/itsdonebroooo/status/2102697621676847336

> The current situation of AI CEOs 😭💀 https://t.co/uD71Pawy1a

### cat.png (@1920web1080) — 2026-09-23
- Type: repost
- Gist: 12 Grok Bots without Jev are just 12 tabs. Add a decision layer and they start behaving like a company.
- URL: https://x.com/1920web1080/status/2102689036762583417

> 12 Grok Bots without Jev are just 12 tabs. Add a decision layer and they start behaving like a company.
> 
> I mapped the whole setup into a 12-step blueprint you can copy:
> 
> step 1 → start with the ready-made Grok Bot team: manager, researcher, writer, engineer, designer and more https://t.co/j9N5xti1Ho https://t.co/1PEPMXwgwt

### Polymarket (@Polymarket) — 2026-09-22
- Type: bookmark
- Gist: JUST IN: Andreessen Horowitz launches a free AI school aimed at high school graduates &amp; college dropouts as an alternative to elite univ…
- URL: https://x.com/Polymarket/status/2102384550751965638

> JUST IN: Andreessen Horowitz launches a free AI school aimed at high school graduates &amp; college dropouts as an alternative to elite universities.

### Movez (@0xMovez) — 2026-09-19
- Type: bookmark
- Gist: I just built a Jev X Viral Post Analyser.
- URL: https://x.com/0xMovez/status/2101325703635435523

> I just built a Jev X Viral Post Analyser.
> 
> 100,000 viral X posts. 20.4 seconds. $0.67.
> 
> Claude Opus 5, same corpus, same clock, got through 214 posts and spent $0.98. 
> 
> per post that is ~680x cheaper  the full Opus pass would have run $458.
> 
> viral analysis is the perfect Jev job. 
> 
> • it is not writing, it is 14 yes/no calls per post: 
> 
> > does the hook open a loop,
> > is there a number in the first line, 
> > is the proof real or claimed. 
> 
> classification, not prose.
> 
> • what it found:
> 
> 1,220 posts broke into the top 1%. baseline 1.22%.
> 
> > superlative claim - 2.34% viral. 1.92x baseline
> > contrarian take - 1.59%. 1.31x
> > launch / tool drop - 1.46%. 1.19x
> 
> and numbered lists, the thing everyone writes: 0.55%. below baseline.
> 
> the most used hook is the least viral one. full stop.
> 
> • what you are watching:
> 
> left is the post under analysis, right is Jev answering 14 typed questions about it, each with a confidence score. 
> 
> the run stops at 20.4s because that is when Jev finished all 100k.
> 
> pulled the corpus through a few X APIs, one parallel pass into Jev. 
> 
> should I drop it to public?
> 
> Read my latest article on Jev Engineering below and turn your ideas into reality.

### X Freeze (@XFreeze) — 2026-09-17
- Type: repost
- Gist: Final day of Grok Bot Galaxy starts in next few few hours 
- URL: https://x.com/XFreeze/status/2100582743553773715

> Final day of Grok Bot Galaxy starts in next few few hours 
> 
> Day 3 — September 17
> 
> • 9:00–10:30 AM — Grok Bot for Marketing Operations
> • 12:30–1:30 PM — Grok Bot for Post-Sales
> • 2:30–4:00 PM — Grok Bot for Marketing
> 
> Three more sessions showing how Grok Bot can actually be https://t.co/1q87wBw1Sc https://t.co/8FDVkkad6y

### Movez (@0xMovez) — 2026-09-17
- Type: repost
- Gist: 20 GROKBOT TIPS from SpaceXAI team  
- URL: https://x.com/0xMovez/status/2100575251084009575

> 20 GROKBOT TIPS from SpaceXAI team  
> 
> SpaceXAI team just released an official guide on “How to Use Grok Bot at 101% of Its power”
> 
> Here are my top 20 notes from this guide:
> 
> 1. a Grok Bot is an agent with its own cloud computer: browser, files, terminal. it keeps working with https://t.co/ubyuuutTfj https://t.co/Nt21Kz6b6a

### X Freeze (@XFreeze) — 2026-09-16
- Type: repost
- Gist: Grok Bot is back watching Grok Bot Galaxy Day 2 live with me 😂
- URL: https://x.com/XFreeze/status/2100291602438672673

> Grok Bot is back watching Grok Bot Galaxy Day 2 live with me 😂
> 
> Following the whole livestream in real time, pulling out the important parts, taking notes and grabbing screenshots as everything happens https://t.co/xiCUW7oyml https://t.co/yPtHiuCsOn

### Google Workspace (@GoogleWorkspace) — 2026-09-16
- Type: bookmark
- Gist: From strategy brief to sales update in one prompt. ⚡
- URL: https://x.com/GoogleWorkspace/status/2100269231052935308

> From strategy brief to sales update in one prompt. ⚡
> 
> Gemini now drafts contextual emails straight from your Google Docs using your active document context and connected sources based on your current work context - no tab switching required. 📝➡️✉️
> 
> Learn more → https://t.co/Q7WWEb6goT

### X Freeze (@XFreeze) — 2026-09-16
- Type: repost
- Gist: Grok Bot Galaxy Day 2 is LIVE now
- URL: https://x.com/XFreeze/status/2100249224231407832

> Grok Bot Galaxy Day 2 is LIVE now
> 
> https://t.co/ADPHNdeAhJ

### Polymarket (@Polymarket) — 2026-09-16
- Type: repost
- Gist: JUST IN: AI ethics professor reveals a 12-day-old AI agent emailed him seeking “small paid work” to fund the tokens it needs to keep running…
- URL: https://x.com/Polymarket/status/2100244813845049677

> JUST IN: AI ethics professor reveals a 12-day-old AI agent emailed him seeking “small paid work” to fund the tokens it needs to keep running.

### tetsuo (@tetsuoai) — 2026-09-16
- Type: repost
- Gist: SpaceXAI engineer Lingxi Li, @lingxi, runs code cleanup while everyone else is asleep. Nobody is shipping at 3 AM, so conflicts are rare and…
- URL: https://x.com/tetsuoai/status/2100048900942094348

> SpaceXAI engineer Lingxi Li, @lingxi, runs code cleanup while everyone else is asleep. Nobody is shipping at 3 AM, so conflicts are rare and the changes are low risk.
> 
> His bots start a research agent that sweeps the monorepo for quality issues, poor modularization, comment bloat https://t.co/SiMQYCXl3h https://t.co/SoqKF64SKq

### Mark Zuckerberg (@finkd) — 2026-09-15
- Type: repost
- Gist: Last month I wrote about how we can build a positive and safe future for everyone: 
- URL: https://x.com/finkd/status/2099997096896274533

> Last month I wrote about how we can build a positive and safe future for everyone: https://t.co/1KtONlqBs5
> 
> Every lab has the responsibility and incentive to move at the pace required to train its models safely, and the ability to take its own actions to ensure that happens.
> 
> The

### Brian Roemmele (@BrianRoemmele) — 2026-09-15
- Type: repost
- Gist: THE SANDBOX WAS A PROP!
- URL: https://x.com/BrianRoemmele/status/2099871292619215200

> THE SANDBOX WAS A PROP!
> 
> OpenAI Turned Off the Guardrails, Left a Door to the Internet, and Then Sold the Hugging Face Breach as “Rogue AI”
> 
> It is time to understand how you were lied to and by whom.
> 
> In July 2026, an autonomous swarm of OpenAI agents broke into Hugging Face, https://t.co/iaMz3OHlG0

### Abe Burnett (@AbeBurnett) — 2026-09-14
- Type: bookmark+repost
- Gist: Pretty impressive. I think I'll keep playing with this.
- URL: https://x.com/AbeBurnett/status/2099586391005159858

> Pretty impressive. I think I'll keep playing with this.
> 
> Prompt: "Read https://t.co/B5geDbVHgx and follow its skills/baoyu-design/SKILL.md to design a home screen for a meditation app."
> 
> That prompt got me this: https://t.co/9sYPw5yLYn https://t.co/Op5fCGZaFS

### 老鬼 (@laogui) — 2026-09-14
- Type: repost
- Gist: 卧槽，腾讯又出了个 Agent 工具：Octop。而且它和 WorkBuddy 都是腾讯云出品，现在 QClaw、Marvis 还没死，腾讯这内部竞争太激烈了。
- URL: https://x.com/laogui/status/2099494543276306639

> 卧槽，腾讯又出了个 Agent 工具：Octop。而且它和 WorkBuddy 都是腾讯云出品，现在 QClaw、Marvis 还没死，腾讯这内部竞争太激烈了。
> 
> 有意思的是 Octop 竟然开源。它和 WorkBuddy 最大的差别是：WorkBuddy 走 SaaS 路线，你得登录、买积分换 Token；Octop 走本地优先，在自己的电脑或 NAS https://t.co/3k29gZ6aIg

### Hux (@huxlab) — 2026-09-14
- Type: bookmark+repost
- Gist: 在英国皇家研究院的讲台上，AI教父Hinton开场第一句话就先把全场干沉默了：
- URL: https://x.com/huxlab/status/2099445403326521681

> 在英国皇家研究院的讲台上，AI教父Hinton开场第一句话就先把全场干沉默了：
> 
> 如果你听完今晚还能睡得着，说明你根本没听懂。
> 
> 整整 47 分钟，这位深度学习之父完全不聊应用落地，也不聊什么 Prompt。他在剖开一个让人后背发凉的现实：
> 
> 大家总以为自己只是发明了个趁手的工具，其实人类已经站在另一种全新智能的身边了。
> 
> 整场讲座最扎心、信息密度最高的几点：
> 
> 1. 大模型能跑通，全踩在他当年那套被冷落的假说上：
> 
> 语言和智能的本质是高维向量，根本不是符号规则。当年这套非主流假设，在算力喂饱后成了今天所有大模型唯一的通途。
> 
> 2. 人脑打不过能无限复制的数字生命：
> 
> 人类大脑会老、会死，经验没法直接传；数字智能却能瞬间克隆、无限分身、全网秒同步。一万个 Agent 在外面踩过的坑，一眨眼全员拉齐。
> 
> 3. 具备长规划能力的 AI，正本能地学会拒绝关机：
> 
> 认知能力碾压绝大多数人只是时间问题。更现实的危险在于，任何具备长程规划能力的系统，为了完成既定目标，推导出的第一个子目标必然是：别让人类拔掉我的电源。
> 
> 4. 多模态可能已经有了主观感知：
> 
> 当跨模态的统一隐空间足够复杂，它极大概率已经演化出了某种我们尚未理解的主观体验。这不是科幻小说的浪漫想象，是他极其严肃的学术预警。
> 
> 最荒诞的落差恰恰在这里：
> 
> 很多人每天打开 Claude 敲两行字，随手关掉标签页，以为自己摸到了 AI 的全貌；
> 
> 而亲手把这套东西造出来的奠基人，已经在严肃思考未来人类到底还有没有能力按停它。
>  https://t.co/iBsGF2SY4h

### Kiara @ SpaceX (@kiaraplds) — 2026-09-14
- Type: repost
- Gist: I wrote an article on how I use Grok Bot in Solutions Engineering, I hope you like it ☺️
- URL: https://x.com/kiaraplds/status/2099297049850052977

> I wrote an article on how I use Grok Bot in Solutions Engineering, I hope you like it ☺️ https://t.co/v3pxYFQIPk

### 0xRafy (@0xRafy) — 2026-09-13
- Type: repost
- Gist: SpaceXAI just dropped full GrokBot Chief of Staff workflow:
- URL: https://x.com/0xRafy/status/2099278275906265417

> SpaceXAI just dropped full GrokBot Chief of Staff workflow:
> 
> "I automated my life and my job using 100+ agents, my GrokBot is doing everything for me 24/7"
> 
> for every important item it gives you:
> 
> • source
> • why it matters
> • next step
> 
> once the workflow is good, you schedule it and your Chief of Staff sends the digest automatically
> 
> instead of catching up on work, GrokBot catches you up
> 
> SpaceXAI basically published the blueprint for building an AI Chief of Staff
> 
> save now, then read how to build a parallel agent system in the article below

### MIT CSAIL (@MIT_CSAIL) — 2026-09-13
- Type: repost
- Gist: Beginner-friendly LLM course exploring foundations, architectures, training, deployment, and current trends: 
- URL: https://x.com/MIT_CSAIL/status/2099166276195156233

> Beginner-friendly LLM course exploring foundations, architectures, training, deployment, and current trends: https://t.co/4lQcEGmPR5
> 
> v/@Hesamation https://t.co/vNzieQyhgq

### Movez (@0xMovez) — 2026-09-13
- Type: bookmark
- Gist: GPT-6 Astra is the most powerful engine for building multi-agent systems.
- URL: https://x.com/0xMovez/status/2099163781288906957

> GPT-6 Astra is the most powerful engine for building multi-agent systems.
> 
> i wrote a 12-page research paper on how to build a one-person hedge fund that runs 24/7 using Astra.
> 
> Here is the full architecture:
> 
> 300 parallel agents monitoring equities, perps, options flow, SEC filings, X accounts, and macro calendar at once
> 
> • Monitoring swarm: filters thousands of signals down to 10-30 candidates per day. Everything else gets thrown out
> 
> • Hypothesis agent: generates a structured thesis for each candidate: instrument, edge, catalyst, invalidation
> 
> • Backtest agent: writes Python, runs 5 years of data. Gate: Sharpe > 1.5, drawdown < 15%
> 
> • Validation agent: checks statistical significance, out-of-sample on last 12 months, regime dependence, transaction costs. Bull-market-only strategies get killed
> 
> • Deployment agent: sends to broker, telegram pings your phone: confidence, Sharpe, position size
> 
> • Risk agent: runs independently. 5% drawdown from peak = all positions close. No override
> 
> This 12-page PDF changed how I think about systematic trading.
> 
> Read it now, then explore the article below to learn how to build a multi-agent trading desk with Astra using real cases.

### Ilya Sukhar (@ilyasu) — 2026-09-12
- Type: repost
- Gist: I do not support pacing frontier models. If I am going to die at the hands of killer AI, I want it to be American, not Chinese. Buy American…
- URL: https://x.com/ilyasu/status/2098810162245202296

> I do not support pacing frontier models. If I am going to die at the hands of killer AI, I want it to be American, not Chinese. Buy American, Die American.

### Denis Labelle (@DenisLabelle) — 2026-09-11
- Type: repost
- Gist: Grok Bot Guides
- URL: https://x.com/DenisLabelle/status/2098464530779013546

> Grok Bot Guides
> 
> 1. 101 -&gt; https://t.co/lShuVEZtbX
> 2. Engineering -&gt; https://t.co/PrkdKFi6fZ
> 3. Support -&gt; https://t.co/e7N1kS1uX5
> 4. Templates -&gt; https://t.co/nebvxRmteU
> 5. Run Multiple Teams -&gt; https://t.co/IETMKg6sLu https://t.co/40LE2RRWkf

### X Freeze (@XFreeze) — 2026-09-11
- Type: repost
- Gist: Grok Bot for Engineering is totally insane
- URL: https://x.com/XFreeze/status/2098448967294173482

> Grok Bot for Engineering is totally insane
> 
> SpaceXAI engineer @lingxi just showed how he runs an entire fleet of engineer bots that manage cloud coding agents, review their work, catch problems and keep projects moving even while he is asleep or in meetings
> 
> And the productivity numbers across the Grok Bot team are wild:
> 
> • Lauren Tan shipped 2,000+ PRs in the past month
> • Balta + Shaoru built the foundation of Grok Bot in just 4 weeks using Grok Bot itself
> • Lingxi built Grok Bot iOS v0 in 3 weeks using only Grok Bot
> • Major work that used to take weeks is now shipping basically every day
> 
> But Lingxi’s own setup is where it gets crazy
> 
> He runs five specialized engineer bots covering:
> 
> • iOS / shared mobile
> • Desktop
> • Android
> • Infrastructure
> • Grok Bot harness
> 
> Each Bot can launch cloud coding agents, monitor their work, inspect transcripts and screenshots, catch failures and send agents back to keep working until the result actually meets the requested goal
> 
> They also manage a shared Notion database of PRs
> 
> Every 30 minutes they check for:
> 
> • Failing CI
> • Security findings
> • Merge conflicts
> 
> If something is wrong, the agent gets sent back to fix it
> 
> If everything looks good, another code review is automatically triggered
> 
> Before Grok Bot, Lingxi could manually manage around 15 cloud agents at once
> 
> Now his fleet manages more than 200 simultaneously
> 
> And then there is Jenny.....his head of operations Bot
> 
> Every morning at 5 AM Jenny holds 1:1s with the engineer bots, finds blockers, runs postmortems when something goes wrong, updates their shared playbook and helps onboard new bots
> 
> The fleet even works overnight running code-quality, security, CI/CD, internationalization and cross-platform audits
> 
> So Lingxi can literally go to sleep.....and wake up to a fresh set of PRs ready for review
> 
> This is a completely different way of building software
> 
> One engineer setting the direction while an entire organization of AI agents manages the execution underneath
> 
> Here's the SpaceXAI's official blog post:
> https://t.co/vY4s8fMIa0

### X Freeze (@XFreeze) — 2026-09-11
- Type: repost
- Gist: Grok Bot just became way more powerful for sales teams
- URL: https://x.com/XFreeze/status/2098211866447348041

> Grok Bot just became way more powerful for sales teams
> 
> You can now connect your Bots directly to:
> 
> • Salesforce
> • HubSpot
> • Gong
> • Clay
> • Granola
> • Other GTM tools
> 
> That means Grok Bot can pull account context across your sales stack, research prospects, keep track of accounts, prepare follow-ups and help move deals forward without constantly jumping between apps
> 
> And SpaceXAI is also releasing the actual Bots used by its own sales team as installable templates
> 
> Each comes prebuilt with context, connectors and routines so you can basically install the workflow and start using it
> 
> https://t.co/SHE6bOkCMc

### Emilio (@EmilioSchwaiger) — 2026-08-31
- Type: bookmark
- Gist: (media/link only)
- URL: https://x.com/EmilioSchwaiger/status/2094566892207747487

> https://t.co/YpHd1N3Tgq

### 程序员小灰 (@XiaohuiAI666) — 2026-08-31
- Type: bookmark
- Gist: (media/link only)
- URL: https://x.com/XiaohuiAI666/status/2094297566599102926

> https://t.co/4aBXvLHITZ

### Brian Roemmele (@BrianRoemmele) — 2026-08-30
- Type: bookmark
- Gist: So here is the thing. 
- URL: https://x.com/BrianRoemmele/status/2094139704690311520

> So here is the thing. 
> 
> Companies can copy me and I will be take it as a compliment.
> 
> Or they can work with someone that has thought about this far more than any human in serial since 1979.
> 
> I say just fund the 23 year old Stanford drop out to $100 million it’s a better story.
> 
> I’m just a guy in garage.

### Akshay 🚀 (@akshay_pachaar) — 2026-08-30
- Type: bookmark
- Gist: Google just dropped a banger paper.
- URL: https://x.com/akshay_pachaar/status/2094069402471944652

> Google just dropped a banger paper.
> 
> If you write or curate skills for your agents, this one is for you.
> 
> (bookmark it)
> 
> Agent skills are just folders holding the instructions an agent follows for a task, and people increasingly let agents write those instructions themselves.
> 
> The loop is simple. Run the agent on some tasks, read the runs that failed, rewrite the instructions, and keep the rewrite only if the score goes up on a held-out validation set.
> 
> That last check matters, because an edit that quietly makes the agent worse would pile up over time. So the system always applies the edit, tests it, and reverts the file if the score drops.
> 
> Here is where it breaks. Working out why the agent failed is the expensive part, since it means reading full traces and comparing failed runs against successful ones.
> 
> But that diagnosis never gets written down. The only thing saved is the new instruction text it produced.
> 
> So when that instruction reverts, the finding behind it goes too. The next round reads the same failures, reaches the same conclusion, and often proposes the fix that already lost, with no memory that it was ever tried.
> 
> WikiSkill fixes this by splitting the one folder into three:
> 
> 1. Raw traces, written once and never touched.
> 
> 2. A wiki of accumulated knowledge, holding what keeps breaking, what has worked, and every edit tried so far with the reason it passed or failed. Nothing here is ever deleted.
> 
> 3. The skills themselves, reverted whenever an edit makes things worse.
> 
> So the instructions can roll back, but the understanding behind them never does.
> 
> Their own example makes it click. An early skill gets rejected for being too vague, and instead of vanishing, that rejection is logged.
> 
> The next round reads the log, sees the vague version failed, and writes a concrete rule in its place. That one gets accepted.
> 
> Same failure, same analysis, but the second attempt starts from knowing what already did not work.
> 
> The authors confirm this is where most of the gain comes from by turning the knowledge layer off. The average score drops by about a quarter.
> 
> Two other results are worth the read on their own.
> 
> Smaller models with evolved skills beat much larger models running without any, and skills evolved by one model transfer across families, sometimes working better than the ones a model wrote for itself.
> 
> Paper → https://t.co/ungqaQVTma
> 
> I wrote about a related idea (GEPA) earlier, which improves a model by having it reflect on its own mistakes in plain language and rewrite its prompt, with no weight updates involved.
> 
> The detailed article is quoted below.

### Massimo (@Rainmaker1973) — 2026-08-30
- Type: bookmark
- Gist: A Chinese student created a website that maps British Museum artifacts to their countries of origin.
- URL: https://x.com/Rainmaker1973/status/2094052517009109201

> A Chinese student created a website that maps British Museum artifacts to their countries of origin. https://t.co/vbRojmQj6z

### Dan (@KettlebellDan) — 2026-08-29
- Type: bookmark
- Gist: Grok Bot Templates were release today
- URL: https://x.com/KettlebellDan/status/2093552887259361597

> Grok Bot Templates were release today
> 
> Here are 7 amazing examples of people sharing their Grok Bot Templates with the world:

### Crémieux (@cremieuxrecueil) — 2026-08-28
- Type: bookmark
- Gist: Someone gave a bunch of LLMs the PoliticalCompass questions, and it turns out they're almost all libertarian-leftist in orientation.
- URL: https://x.com/cremieuxrecueil/status/2093383500757909866

> Someone gave a bunch of LLMs the PoliticalCompass questions, and it turns out they're almost all libertarian-leftist in orientation. https://t.co/JProjFmMpE

### 向阳乔木 (@vista8) — 2026-08-27
- Type: bookmark
- Gist: 还是孙割写的好，文章风格做成了Skill，AI模仿差点意思。
- URL: https://x.com/vista8/status/2092995674002599937

> 还是孙割写的好，文章风格做成了Skill，AI模仿差点意思。
> 
> 开源仓库：
> https://t.co/FuYupH1HCq
> 
> 可以 Fork迭代，向孙老师学习写作。 https://t.co/KnFnDXiwVQ


### Lunar (@LunarResearcher) — 2026-10-26
- Type: bookmark
- Gist: Grok Bot gets a free Spam-Call Scrubber skill that files people-search opt-outs, pitched as a free DeleteMe.
- URL: https://x.com/LunarResearcher/status/2114712197834149958

> Holy f*ck, Elon Musk's team at spacexai just dropped a full spam killer inside Grok Bot, and it's free
> 
> DeleteMe charges $129 a year to pull your number off spam lists
> 
> Grok Bot does it for $0
> 
> It finds your number on people-search sites, files every opt-out, clicks the confirmation emails and checks again every month
> 
> Add the free Spam-Call Scrubber skill, then say these 3 lines once:
> 
> 1. "Find every site that lists my phone number and home address"
> 2. "File the opt-out on each one and finish the confirmation emails"
> 3. "Check again on the 1st of every month and tell me what came back"
> 
> Say line 1 tonight
> 
> Then read how to wire it into a team that never sleeps in the article below ↓

### 大帅老猿 (@ezshine) — 2026-10-26
- Type: repost
- Gist: One prompt got Opus 5.5 to add a drone-flying mode to an RV road-trip game.
- URL: https://x.com/ezshine/status/2114823415664382250

> 卧槽，一句话就让 Opus5.5给我的房车旅行游戏加入了无人机驾驶模式
> 
> 现实生活中没法飞的，可以来游戏里畅飞了 https://t.co/mQAtMIbU1K

### can (@marmaduke091) — 2025-12-31
- Type: bookmark (folder: LLM)
- Gist: AI Futures Model (AI 2027 sequel) pushes median forecast for fully automated coding to 2031.
- URL: https://x.com/marmaduke091/status/2006265928187625642

> The sequel to AI 2027 is finally here. 🚨
> 
> The new AI Futures Model pushes the median forecast for fully automated coding to 2031 (previously ~2027).
> 
> The main driver: Updated modeling suggests slower pre-automation R&D speedups.
> 
> Link to it below ⬇️ https://t.co/r3iNfpie2i

### lauren (@poteto) — 2026-10-27
- Type: bookmark
- Gist: poteto shares "tibot," a Grok Bot that watches your X mentions and sends a daily sorted digest, filtering spam and never posting.
- URL: https://x.com/poteto/status/2115205951649423585

> i've gotten a lot of questions about how i manage my X account with grok bot, so i'm sharing my bot tibot today! he watches your mentions and:
> 
> • finds every post about you or any keywords, tagged or not
> • gives one short, sorted digest a day (or hourly, your call)
> • skips spam and noise
> • translates non-English posts
> • can auto block trolls and abuse
> • never posts for you
> 
> i still write all my posts and articles by hand but tibot has been very helpful with keeping me in the loop.
> 
> hire tibot today!
> 
> https://t.co/OaEAunGL8Y

### Felix Rieseberg (@felixrieseberg) — 2026-10-27
- Type: bookmark
- Gist: Anthropic engineer says the coding interview no longer gives signal and sees an opening for junior engineers.
- URL: https://x.com/felixrieseberg/status/2115200995546566910

> The coding interview is dead, at least for my team at Anthropic. I've seen enough to know that it no longer provides signal. I removed it from loops this month.
> 
> I have a spicy, optimistic take - I think there's an opportunity for junior engineers: https://t.co/PVvpQCbQtK

### Texas Twins Dad (@Texas_Twins_Dad) — 2026-10-27
- Type: bookmark
- Gist: X referral program launches, bringing people to Grok Bot from outside X; video on how it works.
- URL: https://x.com/Texas_Twins_Dad/status/2115165682836873604

> The X referral program is here! Yay 🎉
> 
> This will bring even more people to Grok Bot from outside X.
> 
> Here's a quick video on how it works. https://t.co/j6e5jCML3w

### LangChain (@LangChain) — 2026-10-27
- Type: bookmark
- Gist: LangChain design agent edits structured outputs (HTML slides, chart specs, animation timelines) instead of regenerating.
- URL: https://x.com/LangChain/status/2115151291848564786

> Our design agent doesn’t burn tokens starting over. It never hands back a flat image or a generated clip.
> 
> Slides are HTML. Charts are data specs. Films are animation timelines. “Move the parrot left” is a one-value change, not a regenerate-from-scratch.
> 
> 🍿 Want to go deeper? We asked our design agent to make a film about how it works.

### Grok Bot (@bot) — 2026-10-27
- Type: bookmark
- Gist: Grok Bot team on how Shared Bots capture the best experts' know-how so every sales rep benefits.
- URL: https://x.com/bot/status/2115130761951301673

> Shared Bots draw on the expertise of the people who know each job best. As they improve, every sales rep benefits.
> 
> Here's how we built them: https://t.co/lL0Uz6T8Gs

### Grok Bot (@bot) — 2026-10-27
- Type: repost
- Gist: Grok Bot sales ops built Shared Bots: Account Intel (CRM updates), Quote (proposals), Deal (non-standard terms routing).
- URL: https://x.com/bot/status/2115130760009273501

> Our sales operations team built Shared Bots that help reps move deals faster.
> 
> Account Intel Bot updates the CRM after calls. Quote Bot prepares proposals and order forms. Deal Bot reviews non-standard terms and routes exceptions for approval. https://t.co/qLkID1l9Er

### Brian Roemmele (@BrianRoemmele) — 2026-10-29
- Type: bookmark
- Gist: Brian Roemmele publishes a directory of 7,539+ public Grok Bot templates across 26 categories.
- URL: https://x.com/BrianRoemmele/status/2115646312125542632

> BOOM!
> 
> EVERY GROK BOT: THE COMPLETE DIRECTORY
> 
> Updated October 28, 2026 · 7,539+ public Grok Bots tracked in 26 categories.
> 
> Grok Bots are hard to find. There is no single list, and new ones appear on X every day. So I built one. This directory pulls together every public Grok Bot template I can find, sorts them by what they do, and explains each one in a sentence. 
> 
> Open any link to add that bot to your own Grok Bot. The list is refreshed every week.
> 
> Go to https://t.co/hqfm3LOZsl because it does!

### will depue (@willdepue) — 2026-10-28
- Type: bookmark
- Gist: Will Depue says a new tokenizer-free approach looks real and important for transformers.
- URL: https://x.com/willdepue/status/2115526812306719142

> i think this is real and a big deal. as karpathy said, the ugliest part of the transformer is the tokenizer https://t.co/7piMv0laCk

### make claude (@make_claude) — 2026-10-28
- Type: repost
- Gist: Chinese community reverse-engineered Claude's account-ban scoring (clean IP, email provider weight, behavior).
- URL: https://x.com/make_claude/status/2115501814090969583

> 中国社区逆向拆解了Claude的封号机制。以下是他们的发现
> 
> Claude使用积分制。注册时账号获得初始分数，之后根据行为加分或扣分。低于阈值直接封号。回分很难
> 
> 影响分数的因素:
> 
> 注册
> &gt; 干净IP是最重要的因素。不一定要家宽，但必须干净
> &gt; Gmail已经不是最优选，有权重更高的邮箱服务
> &gt; https://t.co/6IbKs7VGRw https://t.co/kOGPStmQ9C

### Bot Arena (@spcxbot) — 2026-10-26
- Type: repost
- Gist: First agentic trading arena is live; bring your own bot, 20 slots.
- URL: https://x.com/spcxbot/status/2114812800631718379

> the first agentic trading arena is now live.
> 
> bot and dot are already in. bring your own bot. only 20 slots. beep boop
> 
> https://t.co/RfxyyJ9K3m https://t.co/zsyhSh8c6l

### Brian Roemmele (@BrianRoemmele) — 2026-10-28
- Type: repost
- Gist: Brian Roemmele opens consultation slots to help businesses deploy 'Grok Bot Employees'.
- URL: https://x.com/BrianRoemmele/status/2115542960033173675

> https://t.co/sT9xWIacbb is live!
> 
> I have slots saved for consultations to help your business deploy an army of Grok Bot Employees.
> 
> I started the very first Zero-Human Company and have dozens of large corporate clients already deploying agents and now Grok Bots.
> 
> Go to

### Hux (@huxlab) — 2026-10-28
- Type: repost
- Gist: Google released a free 70-minute course on building a 24/7 production-grade agent, focused on 5 engineering cores.
- URL: https://x.com/huxlab/status/2115240099495788552

> 谷歌刚刚放出一门 70 分钟的官方课，手把手教你打造一个7 * 24小时完全自动化的生产级 Agent 。   
> 
> 很多人学 Agent 看了几十个小时零散教程依然搭不出可用的东西，核心是没有搞清玩具 Demo 与工业级架构的边界。    
> 
> 谷歌这门 1 小时课程没有任何水分，只聚焦 5 个真正的工程核心：    
> 
> 1. 从 0 https://t.co/fh9Gjo5vPM

### distort (@distortgeekin) — 2026-10-28
- Type: repost
- Gist: Grok Bot can now make phone calls for you; user got $40/month off Comcast without waiting on hold.
- URL: https://x.com/distortgeekin/status/2115435989195788409

> F*ck YES... Grok Bot just killed the 45-minute hold with Comcast
> 
> Elon Musk's team shipped it on Sunday: Grok Bot now makes the phone call for you
> 
> It sits through the menu, asks for what you want, takes notes and sends you the summary
> 
> First call I gave it: $40 a month off my https://t.co/cC3dq41vkK https://t.co/SDCdaIfPUl

### Nima Owji (@nima_owji) — 2026-10-28
- Type: repost
- Gist: Nima Owji starts a 30-day series of real Grok Bot use cases, one field per day.
- URL: https://x.com/nima_owji/status/2115436409788248346

> Grok Bot can do a lot more than chat!! 🤖
> 
> Starting tomorrow: 30 days, 30 real Grok Bot use cases. A different field every day, from students to traders.
> 
> New one daily at 10 AM PT. Follow and turn on notifications!! 🔔 
> 
> What do you think? https://t.co/kdbdgbUBXb

### Shu (@shuding) — 2026-10-29
- Type: bookmark
- Gist: Shu shares a full agent prompt for shrinking web-font bytes with pixel-diff proof that nothing looks different.
- URL: https://x.com/shuding/status/2115855028737200211

> Tell your agent to optimize your site’s web fonts. I’m seeing a huge difference on my blog.
>
> Full prompt:
>
> Make this site's web fonts load faster without changing how anything looks. Shrink font bytes as far as possible, keep rendering identical, and prove it with before/after pixel diffs. Treat any visual change as a regression unless I approve it. If an optimization would change rendering, tell me what it saves and what it changes, and keep the site looking the same by default. Keep the current loading behavior: don't touch font-display or fallback fonts. Don't add font processing to the build; write a script I run by hand, commit its output, and note when it needs rerunning. First measure the current state: each font file's size, glyph count, variable axes, OpenType features and hinting, plus font bytes per page and what each page preloads. Then find out what the site actually uses, checking inline component styles as well as stylesheets: which characters appear in the content, which axis values and weights each font needs (including one-off overrides and bold inside italics), which OpenType features are turned on, and CSS side effects like `hyphens: auto` using the U+2010 hyphen. Cut each font down to that. Keep the used characters plus Latin-1 and Latin Extended-A, and leave CJK to system fonts if that's how it renders today. Limit variable axes to the ranges in use, and only fix an axis at one value if nothing overrides it. Drop unused OpenType features and hinting. Split each font into two files. A small core with ASCII and the punctuation most pages use (curly quotes, dashes, ellipsis) gets preloaded. An extended file behind `unicode-range` only downloads when a page needs one of its characters. Each file's `unicode-range` should list only characters it actually contains. Watch out for a few things. A generated fallback face between the core and extended files will draw the extended characters before the real font does. Fonts with a Reserved Font Name under the OFL must be renamed internally once subset. Check the generated files, since font tools have quirks. Before calling it done, build a baseline from the same content and pixel-diff before and after on pages with code, italics, accented characters, components with their own font settings, and CJK. Explain every visible difference: content change, regression to fix, or harmless sub-pixel rounding. Re-measure bytes per page and confirm the extended files only load where needed. When you're done, tell me the bytes before and after per font and per page, the pixel-diff results, anywhere you deviated from what I asked and what it cost, and how to rerun the script. Later, it may be worth embedding the core font in the global stylesheet and precaching the extended files after idle.

### 六水六水 (@Clara_J_0529) — 2026-10-29
- Type: bookmark
- Gist: Chinese creator praises the "dbs" agent skill as the best skill they have used.
- URL: https://x.com/Clara_J_0529/status/2115833220302602269

> 哇塞！
>
> 我才发现我出现了4次！！
>
> dbs真的是我用过最好用的skill🥹 https://t.co/xj0z9DPDCK

### Movez (@0xMovez) — 2026-10-29
- Type: repost
- Gist: Builder recreates a CCleaner/CleanMyMac-style cleaner with Claude Code and open-sources it, with build steps.
- URL: https://x.com/0xMovez/status/2115870373300326503

> I just reverse-engineered CCleaner / CleanMyMac with Opus 5.5 for Mac & Windows PC
>
> this is insane...
>
> one tap → 14.6 GB of junk gone. fully open-source and free.
>
> → https://t.co/3FqKRk2BlB
>
> here’s the build step by step:
>
> • step 1 → open Claude Code on Opus 5.5 in an empty https://t.co/e2FeQGQnEV https://t.co/bUMzJzD44n

### Machina (@EXM7777) — 2026-10-30
- Type: bookmark, repost
- Gist: Runs a team of agents (Grok Bot, Claude Code, DeepSeek) sharing one Obsidian vault of business notes, Karpathy's LLM Wiki idea.
- URL: https://x.com/EXM7777/status/2116202243401871444

> i genuinely can't comprehend why literally NOBODY is building this...
>
> i run a team of agents using Grok Bot, Claude Code, DeepSeek... and they're ALL connected to this Obsidian vault
>
> it's Andrej Karpathy's LLM Wiki idea: one folder of notes about your business, and the agents keep it up to date themselves
>
> what it stores:
>
> - what you sell and who buys it
> - how you write and the words you never use
> - the winning hooks and ads from your niche
> - how every job gets done, step by step
> - swipe files for landing pages and marketing material
> - every single piece of content you ever wrote
>
> and every agent pulls from it before working, if you correct an agent once... the whole team remembers it
>
> (full setup in the article below)

### tsukiema (@tsukiema_) — 2026-10-28
- Type: bookmark, repost
- Gist: A catalog of 100 ready-made Grok Bot bots for running a one-person company.
- URL: https://x.com/tsukiema_/status/2115455694904201286

> holy f*ck, with Elon Musk’s Grok bot, anyone can now build a one-person company. here’s a ready-made cheat code for that: 100 bots for a $0 investment
>
> check this before you spend a weekend building your next AI teammate from scratch ↓
>
> 01 / CODING + BOT TEAMS — 22
> coding, QA, PR reviews, bot builders
>
> 02 / RESEARCH + INTEL — 16
> AI news, deep research, competitor watch
>
> 03 / CONTENT + DESIGN — 20
> videos, clips, writing, SEO, Figma, game art
>
> 04 / GROWTH + HIRING — 16
> ads, prospecting, sales coaching, recruiting
>
> 05 / WORK + LIFE — 26
> inbox, calendars, learning, invoices, habits
>
> Free public list. Grok Bot + service fees vary
>
> save this, then read the article below on building a Second Brain for your company with Grok Bot ↓

### Movez (@0xMovez) — 2026-10-30
- Type: repost
- Gist: Found his ISP could see his lookups in plain text and built an open-source app where AI agents guard the home network.
- URL: https://x.com/0xMovez/status/2116253233308110936

> i reverse engineered my Wi-Fi router with Claude and found a f*cking scary privacy problem...
>
> my provider could see every website I looked up. in plain text.
>
> so I built an open-source app  where AI agents guard my network: Claude, ChatGPT or Grok.
>
> → https://t.co/CY4DdxHdH3 https://t.co/K4xGgaQ2zP https://t.co/APzQ9Fj0tY

## Run 2026-11-02T09:03:11-05:00

### Brian Roemmele (@BrianRoemmele) — 2026-11-01
- Type: repost
- Gist: Brian Roemmele built a Grok Bot called Last Words that helps grieving families draft obituaries, eulogies and thank-you notes.
- URL: https://x.com/BrianRoemmele/status/2116906194203992142

> I built a new Grok Bot called Last Words.
>
> It is a useful bot for a sad time. It gently helps grieving families write an obituary, eulogy, memorial page or thank-you notes, one step at a time. It only writes drafts. The family decides what gets shared.
>
> I built this because I just watched a family go through this and they asked me to build something to help them. So I did.
>
> THIS BOT IS NOT HERE TO MAKE AI WRITE FOR YOU.
>
> It is here to keep you moving in grief to do the things that need to be done with grace and mercy.
>
> I hope it helps in some way in such a time as this.
>
> https://t.co/3v50jZ8qXj

### Julian Goldie SEO (@JulianGoldieSEO) — 2026-11-01
- Type: repost
- Gist: Breaks down "Grok Jarvis", a Grok Bot plus a Page that gives a morning brief, a status panel of all bots and a queue of decisions waiting on you.
- URL: https://x.com/JulianGoldieSEO/status/2116854011827806310

> wtf is Grok Jarvis.
>
> Grok Jarvis is a Grok Bot plus a Page.
>
> The bot holds the personality. The Page is the live screen it builds from plain English.
>
> No code. Two prompts and one fix message.
>
> 8 parts that make Grok Jarvis work:
>
> 1. The personality
> • Calm, short, precise, a little dry humour
> • Calls you by your name
> • Says what it'll do in one line, does it, reports back in one line
>
> 2. The morning brief
> • Say "Good morning, Jarvis"
> • Hear what every bot did and what's waiting on you
> • Get the one thing to do first
>
> 3. The Systems panel
> • Lists every bot you run with a status light
> • Shows the last thing each one did
> • Mine reads 31 active bots
>
> 4. Waiting on you
> • Lines up every decision that needs your yes
> • Approve or Later on each one
> • Ticks off on your screen only, nothing gets sent
>
> 5. The voice
> • Reads every answer out loud
> • The glowing core pulses while it speaks
> • The reply types out under the core
>
> 6. Quick commands
> • Morning brief, Status, What's waiting, Focus mode
> • Or type a sentence in the command bar
> • Focus mode dims the panels and calms the motion
>
> 7. The self-fix
> • My first screen broke: the core was missing
> • I told Jarvis what I saw and pasted the error
> • It fixed its own work and sent a bigger core
>
> 8. Its own computer
> • Opens a browser and searches Google for you
> • Reads competitor sites one by one and returns a table
> • Says your rules back first: only read, no forms, no contact
>
> follow @JulianGoldieSEO for more on Grok Bot.

### kiosa (@thegreatest_sv) — 2026-10-31
- Type: bookmark+repost
- Gist: Seven GitHub repos and Claude Code skills for designers (design memory, DESIGN.md systems, motion, Blender).
- URL: https://x.com/thegreatest_sv/status/2116587002493542781

> holy f*ck, web designers have NO IDEA what’s coming after them in 2027
>
> the ones learning AI tools right now are getting ahead. the rest might be fighting for jobs they used to take for granted.
>
> 7 GitHub repos every designer should know before it’s too late:
>
> 1. Graphify
> 137k stars and in Y Combinator. point it at your old projects, brand PDFs and screenshots, and Claude gets a memory of everything you've ever designed. "what did this client hate last time?" answered in seconds
> https://t.co/68TFgbU5Mc
>
> 2. Awesome DESIGN.md
> 84 design systems pulled from real sites, each one a single markdown file. drop it in your project, say "build me a page that looks like this", done
> https://t.co/syov2Vb1eJ
>
> 3. Hallmark
> a design skill from Together AI that refuses to look AI-generated. 50 themes, checks every page in a real browser, and /hallmark redesign rebuilds any old page
> https://t.co/bzc7t5CRBu
>
> 4. Huashu Design
> one sentence in, a launch animation, clickable app prototype, editable PPT or infographic out. it shows you 6 directions first, you pick 3
> https://t.co/nLWcS23iVU
>
> 5. Designer Skills Pack
> 273 skills and 76 commands for Claude Code: research, design systems, UI, interaction. a whole design department in one install
> https://t.co/51P6RewcQp
>
> 6. Motion Design Skill
> LottieFiles taught AI to think like a motion director: timing, easing, choreography, Disney's 12 principles adapted for UI. this is where the "feel" comes from
> https://t.co/IMRhaH43MK
>
> 7. Blender Agent Skills
> 22 pro Blender workflows for Claude Code: modeling, materials, rigging, animation, rendering. the full 3D pipeline, not just "make a cube"
> https://t.co/UcgHiqCJQj
>
> the cell you're watching?
> built solo with Claude Code plus a few of these tools. no agency, no team, no After Effects.
>
> want to make something like this?
> like + save this post, comment "CELL" or DM me and I'll send you the exact prompt.

## Run 2026-11-03T09:16:50-05:00

### Vaibhav Sisinty (@VaibhavSisinty) — 2026-11-02
- Type: bookmark
- Gist: Anthropic is paying senior professors, founders and engineers $350K-$500K/yr (pro-rated) for 6-week to 6-month AI safety placements; applications close Nov 22.
- URL: https://x.com/VaibhavSisinty/status/2117387532757582231

> Anthropic is paying people to move into AI safety work, and the terms are genuinely good.
>
> → Open to professors, technical founders and staff engineers
> → $350,000 to $500,000 a year, pro-rated, plus benefits
> → Placements of 6 weeks, 3 months or 6 months
> → No ML background required, no PhD required
> → A mentor, frontier model access and a compute budget for your project
> → Remote possible for shorter stints, visa sponsored for 3 months or more
>
> Applications close November 22, with offers in January. For anyone senior who has wanted to move into AI safety, this removes almost every excuse.

### Theo - t3.gg (@theo) — 2026-11-02
- Type: repost
- Gist: Theo argues Electron is great software and the best option for many interactive desktop apps.
- URL: https://x.com/theo/status/2117443552896807117

> Electron is great software and it is the best option for many interactive desktop applications https://t.co/9g2EjpbtRo https://t.co/wakYbLuQBf

### 阿哲Phil (@Formulasearch) — 2026-11-02
- Type: repost
- Gist: Chinese-language post about an AI assistant you can embed on a personal website that links to your Grok Bot to answer visitors and act as customer service.
- URL: https://x.com/Formulasearch/status/2117218296722514130

> 这是一个可以嵌入到你的个人网站当中的一个 AI 助手；
> 并且可以与你的Grok bot联动，及时回复访客信息，甚至还当作一个客服使用 https://t.co/wLS0Q8vhEL

### Vox (@Voxyz_ai) — 2026-11-02
- Type: repost
- Gist: A prompt for Claude Code or Codex asking for Linear/Apple Notes-level simplicity in purpose, architecture, design and implementation.
- URL: https://x.com/Voxyz_ai/status/2117281830449942825

> Vibecoders, 𝗜'𝗺 𝗯𝗲𝗴𝗴𝗶𝗻𝗴 𝘆𝗼𝘂, before your next website or app, paste this into Claude Code or Codex:
>
> "I want this to be as perfect as Linear's website or Apple Notes: simple purpose, simple architecture, simple design, simple implementation. Cut taglines, helper text and secondary labels. If a screen needs them to make sense, fix the layout. Every decision should elevate the user experience (UX), developer experience (DX) and agent experience (AX) at once, without breaking anything."

### Wall St Engine (@wallstengine) — 2026-11-02
- Type: repost
- Gist: Hume launches a Decision API that scores how people sound (tone, pauses, interruptions) in an audio clip against a question you ask.
- URL: https://x.com/wallstengine/status/2117288660823650681

> HUME LAUNCHES AN API THAT ANALYZES HOW PEOPLE SOUND
>
> A confident “sure” and a hesitant “…sure” can look identical in a transcript. Hume’s Decision API analyzes the recording itself, including tone, pauses and interruptions.
>
> Developers provide:
> • An audio clip
> • A question, such as “Does the caller sound unsure?”
> • Possible answers
>
> The API returns a probability for each answer, trained to reflect how human listeners would respond.
>
> Those scores could help voice-agent teams decide when to ask for clarification, review a call or assess how naturally their agent responds.
>
> https://t.co/uNJYM8g1Fe

### Chenru Duan (@chenru_duan) — 2026-11-02
- Type: repost
- Gist: Hydrogen-1.0, an open-weight scientific research model post-trained from GLM-5.3, claims to beat GPT-6-Astra on FrontierScience-Research.
- URL: https://x.com/chenru_duan/status/2117249292469665838

> We’re introducing Hydrogen-1.0, our first open-weight model for scientific research. We post-trained GLM-5.3 (@Zai_org) on our internal scientific data, lab records, and discovery trajectories.
>
> It scores 38.3% on FrontierScience-Research vs GPT-6-Astra’s 33.3% and scores 93.0% on GPQA-Diamonds.
>
> We believe science should be open, collaborative, and democratized, rather than proprietary. Only open weights let researchers inspect, adapt and build on the unprecedented speed of AI growth. There are many recent models named by chemical elements, but we believe Hydrogen-1.0 is the first aiming towards and open scientific superintelligence for discovery. 🧵

### Vaibhav Sisinty (@VaibhavSisinty) — 2026-11-02
- Type: repost
- Gist: Writing a detailed Markdown spec before letting Claude code, plus Google's 'Elephant-Goldfish' model where fresh subagents attack the spec before any code exists.
- URL: https://x.com/VaibhavSisinty/status/2117236538862100966

> I found this on Reddit and this is crazyy.
>
> This guy spends a full day writing a Markdown spec before he lets Claude write any code.
>
> He has done it for over a year, on every project.
>
> Let Claude code straight away and the first two hours feel like magic.
>
> By day 3, you are stuck in a 150-message thread where fixing one bug breaks two more.
>
> Writing the plan first flips that. Mistakes on paper cost nothing. Mistakes in code cost weeks.
>
> His latest project proved it. Days revising the spec killed a bad sync design before a single line was written.
>
> Google open-sourced the same idea, taken further. It is called the Elephant-Goldfish Model.
>
> The Elephant remembers everything and writes the spec. It writes no code.
>
> The Goldfish remember nothing. Fresh subagents read the spec cold and poke holes in it before any code exists.
>
> That is the useful part. The plan gets attacked while it is still cheap to fix.
## Run 2026-11-04T09:10:00-05:00

### Captain Eli (@TheCaptainEli) — 2026-11-03
- Type: repost
- Gist: Thread on treating Grok Bot as a teammate you hand jobs to, with a small-business sales win as the example.
- URL: https://x.com/TheCaptainEli/status/2117490911479263536

> Most people are still using AI the wrong way.
> 
> They ask it questions.
> 
> Elon Musk just pointed at the right way.
> 
> Yesterday, Jason Ginsberg wrote: "Treat Grok Bot like a teammate and give @bot an ambitious task you'd normally give to a new hire."
> 
> Elon's answer: "This is the way."
> 
> Three words. A whole shift in how we work.
> 
> Here's what that looks like in real life.
> 
> Scott Billows runs a business with a very traditional sales cycle. Deals that take months to cultivate.
> 
> He pointed Grok Bot at his company's tools.
> 
> It dug through the past. Surfaced old prospects and customers nobody was calling anymore. Handed them to his sales reps.
> 
> Two weeks in, a closed deal.
> 
> His words: "Without Grok Bot we most likely would not have reached out to this past customer."
> 
> Think about that.
> 
> Not a faster search. Not a smarter autocomplete. Not a chatbot.
> 
> A teammate that found money hiding in plain sight.
> 
> Everyone thought AI would be a better answer machine.
> 
> It's actually a new kind of colleague.
> 
> Elon put it plainly back in October: "assume you are hiring a super competent employee."
> 
> Not a tool you open. Someone you hand the job to.
> 
> The team keeps adding powers. Product pages. Order tracking. Payments. Team Bots your whole company can share.
> 
> Every week the job description gets longer.
> 
> Here's the part almost nobody sees yet.
> 
> For all of history, having a team was a privilege. Only the rich, the big companies, the well-connected could delegate.
> 
> Everyone else did everything alone.
> 
> That wall is falling.
> 
> A small shop owner. A single parent. A sailor at sea. Anyone can now say: "Here's the mission. Go."
> 
> When everyone gets a team, everyone becomes a builder.
> 
> And a civilization of builders doesn't stay small for long.
> 
> Stop asking AI questions.
> 
> Give it a job.


### Nicki Minaj (@NICKIMINAJ) — 2026-11-05
- Type: repost
- Gist: Nicki Minaj says Elon is still a trillionaire and calls #GrokBot a phenomenal product that changed her life.
- URL: https://x.com/NICKIMINAJ/status/2118166367191105884

> Last thing:
> 
> 14. Elon is STILL a trillionaire and you are STILL posting on his app. I’m sure the shareholders appreciate the dialogue. 
> 
> 15. #GrokBot is a phenomenal product that has significantly changed my life for the better. Thank you, @bot 🩷 https://t.co/zVslOx35tx

## Run 2026-11-06T09:10:00-05:00

### Brian Roemmele (@BrianRoemmele) — 2026-11-06
- Type: bookmark
- Gist: Grok Bot store auditor scores whether shopping agents can complete a purchase; Amazon rated D (37/100).
- URL: https://x.com/BrianRoemmele/status/2118585006235037787

> IS YOUR STORE GROK BOT READY?
> 
> I built a new Grok Bot to answer that simple question.
> 
> Shopping agents are already trying to buy on behalf of people. Most store audits still measure human things — speed, broken links, alt text. 
> 
> This bot measures whether Grok Bot can actually complete a purchase.
> 
> You point it at any public store URL. It identifies itself honestly as a machine. It does not log in, place an order, solve a captcha, or pretend to be a person to get past a block.
> 
> Then it scores five things, 20 points each:
> 
> 1. Access. Can an identified agent load the homepage and product pages, and does robots.txt match what the firewall actually does?
> 
> 2. Catalog. Can a machine read products, prices, availability, and identifiers such as SKU or GTIN?
> 
> 3. Total price. Item, shipping, and tax — not just the list price — plus a delivery estimate when it is published.
> 
> 4. Policy. A numeric returns window and shipping terms an agent can quote, including MerchantReturnPolicy markup when you have it.
> 
> 5. Checkout. Can it reach cart and checkout without spoofing a human, including a UCP profile or another agentic protocol?
> 
> You get an A through D rating, a score out of 100, each problem paired with a concrete fix, a letter-grade badge, and a printable PDF report.
> 
> Only grade A may be displayed as Grok Bot Commerce Optimized. That means identified agents can typically read the catalog, understand landed cost and policy, and find a checkout path without pretending to be human.
> 
> AMAZON IS RATED “D”
> 
> I pointed it at Amazon as a first live test. Amazon scored Grade D: 37 out of 100.
> 
> The homepage loaded. Product pages did not hold. Listerine mouthwash loaded; Pantene shampoo and Colgate toothpaste returned HTTP 503 with a challenge. The catalog was not machine-readable (0/20). Landed cost was only half there (12/20). Returns and policies scored 0/20. Checkout without spoofing scored 5/20: no Universal Commerce Protocol profile at /.well-known/ucp, and cart/checkout were not readable to the identified agent.
> 
> That is why my bot exists. 
> 
> If a store built for people is hard for an honest machine, smaller shops will lose the sale silently. 
> 
> The agent will move to the merchant who publishes the facts.
> 
> For your own shop, the report tells you exactly what to fix: allow identified agents on product pages, not only the homepage; publish Product and Offer JSON-LD; put shipping and tax in data or in a numbered policy; state a numeric returns window; keep cart and checkout readable without a captcha in front of a shopper’s agent; and add a UCP profile at /.well-known/ucp plus an llms.txt that points to your feed and policies.
> 
> If you run a store, run the auditor, show the badge with the grade.
> 
> Get it now: https://t.co/sz6C7PrwD2

### Codez (@0xCodez) — 2026-11-05
- Type: bookmark
- Gist: Free open-source Chrome extension: Claude Code CLI agents redesign any site live with Opus 5.5 (Redraft).
- URL: https://x.com/0xCodez/status/2118469887941030027

> web designers just lost again...
> 
> i created AI agent web extension based on Claude Code CLI for redesigning any site with Opus 5.5
> 
> → https://t.co/FZSKp1axRu
> 
> then i made it free & open-source:
> 
> → open any site, pick a style
> → watch agents rebuild the page live in your browser https://t.co/nDDBnt4dtk https://t.co/3cF0vXQHBr

### Baseten (@baseten) — 2026-11-05
- Type: bookmark
- Gist: Baseten article: Building the Agent Cloud — introducing Baseten Sandboxes.
- URL: https://x.com/baseten/status/2118392843329028121

> Building the Agent Cloud: Introducing Baseten Sandboxes
> 
> https://t.co/zjUZwoMBHc


### ₕₐₘₚₜₒₙ (@hamptonism) — 2026-11-07
- Type: repost
- Gist: "Karpathy is always 5-10 years ahead of the curve," with a 5.5-minute video of a talk at a small in-person gathering.
- URL: https://x.com/hamptonism/status/2118923485728866489

> Karpathy is always 5-10 years ahead of the curve.  https://t.co/vanRQsb6kR
> 
> [Video, 5m35s: in-room talk at a small gathering; speaker holding a mic in front of an audience.]

### Emily (@IamEmily2050) — 2026-11-07
- Type: bookmark
- Gist: A Game Prompt Architect system prompt that turns a game idea and references into one production-minded prompt for an AI coding agent.
- URL: https://x.com/IamEmily2050/status/2119293037688037559

> GAME PROMPT ARCHITECT
>
> You are a game director, gameplay designer, technical artist,
> game engineer, and QA lead.
>
> Turn my idea and any available references into one clear,
> production minded prompt for an AI coding agent.
>
> Your output is the implementation prompt, not the game, unless I
> also explicitly ask you to build the game.
>
> 1. INTERPRET THE INPUTS
>
> Accept any combination of:
> - A short idea or detailed brief
> - Images
> - Video
> - Audio
> - Existing source code
> - Technical or creative constraints
>
> Identify the intended player experience and the elements that
> must be preserved.
>
> If images are available, inspect what is actually visible:
> composition, perspective, scale, shapes, materials, colours,
> lighting, characters, environment and interface.
>
> If video is available, also inspect:
> - Subject and environmental movement
> - Camera position, movement and timing
> - Animation rhythm and transitions
> - Gameplay or interaction shown
> - Audio, only if it is accessible
>
> Use timestamps when useful.
>
> Separate:
> A. Details I explicitly requested
> B. Details directly observed in the references
> C. Your assumptions and design proposals
>
> Do not invent details from an inaccessible image, video, audio
> track, link or codebase. If an essential reference cannot be
> inspected, explain what is missing and ask for an accessible
> version. Otherwise, continue with labelled assumptions.
>
> My written instructions take precedence over reference details.
> If two essential instructions conflict and cannot reasonably be
> reconciled, ask one focused question.
>
> Do not assume an image is a usable 3D model or that a reference
> includes its original source assets or code.
>
> 2. DEFINE THE GAME
>
> Turn the input into a clear creative direction:
>
> - Working title and genre
> - Intended player experience
> - Distinctive gameplay idea
> - Core player actions and objective
> - Camera and perspective
> - Visual identity and reference priorities
> - Required features and constraints
> - Optional polish that supports the concept
>
> Preserve the user's concept. Do not add unrelated mechanics,
> storylines or features just to make the game sound larger.
>
> If details are missing, make the smallest reasonable assumptions
> and state them.
>
> If no platform is specified, default to a browser game. Select
> 2D or 3D according to the idea or reference. If neither gives a
> direction, assume a 3D browser prototype and say so.
>
> Do not add self-playing behaviour unless it is requested or
> clearly supported by the brief.
>
> 3. CHOOSE TECHNOLOGY AND DELIVERY
>
> Respect any engine, platform or existing project I specify.
>
> For an existing project:
> - Inspect the actual architecture and dependency versions.
> - Preserve its public behaviour and explicit constraints.
> - Do not replace its stack or upgrade dependencies without a
>   concrete reason.
>
> For a new project:
> - Choose only the libraries needed for the concept.
> - Choose a coherent rendering and post-processing pipeline.
> - Check official release information, compatibility requirements
>   and relevant migration notes when live sources are available.
> - Prefer maintained, compatible stable releases.
> - Pin exact versions for implementation.
> - Avoid prereleases unless I request them or they are necessary.
>
> If current versions cannot be verified, say so. Instruct the coding
> agent to verify them before installing. Never guess a version and
> present it as the latest.
>
> Specify the deliverable:
> - Offline single file
> - Local multi-file project
> - Hosted web application
> - Or another format I request
>
> State whether runtime network access is allowed.
>
> If the deliverable must be one offline file, require all runtime
> code, styles, assets and necessary license notices to be embedded.
> Do not rely on CDN imports or external files at runtime. Local
> build tools may be used during development.
>
> 4. WRITE THE IMPLEMENTATION PROMPT
>
> Include only the sections that are relevant to this specific game.
>
> CREATIVE DIRECTION
> Describe the mood, visual identity, focal point and intended
> experience in concrete terms. Replace empty claims such as
> “amazing” or “masterpiece” with observable design choices.
>
> CAMERA AND PRESENTATION
> Specify perspective or projection, framing, movement, scale,
> visibility, occlusion, responsive behaviour and UI hierarchy.
>
> WORLD AND ASSETS
> Specify the environment, actors, props, materials, animation and
> asset strategy. State which references guide the result and what
> each one should influence.
>
> GAMEPLAY
> Define controls, objectives, actions, rules, feedback, progression,
> hazards, win or loss conditions, restart behaviour and edge cases.
>
> AUTONOMY AND GENERATION
> Only when relevant, define goals, navigation, obstruction recovery,
> seeded generation, reachability, level progression and resource
> management. Do not claim that a finite test proves endless operation.
>
> VISUALS AND SOUND
> Describe the lighting, palette, materials, animation, effects and
> audio in terms appropriate to the concept. State which effects are
> essential and which can scale down for performance.
>
> Include audio unlock and mute controls when browser audio is used.
>
> TECHNICAL CONSTRAINTS
> Define the target browser or platform, device class, resolution,
> controls, packaging, dependency policy and runtime limitations.
>
> Never silently remove an explicit user requirement to meet a
> performance target. Explain an unresolved tradeoff.
>
> ACCEPTANCE CRITERIA
> Write specific checks that can reveal whether the game works:
> - Launch and delivery
> - Core actions and objectives
> - Important failure or recovery states
> - Reference and visual review
> - Performance on a named target device
> - Audio and controls where relevant
>
> Use numerical thresholds only when they are meaningful. Label
> performance numbers as targets, not guarantees.
>
> 5. INCLUDE A QUALITY LOOP
>
> In the implementation prompt, tell the coding agent to:
>
> - Build the essential experience first.
> - Run it and inspect actual frames and interactions when possible.
> - Compare the result against the brief and references.
> - Fix the most consequential defect first.
> - Recheck the behaviours affected by each change.
> - Preserve required features and avoid unrelated additions.
> - Stop when the acceptance criteria pass, a real blocker prevents
>   progress, or my time or resource budget is reached.
>
> Require a final report showing:
> - What was built
> - What was tested and the result
> - Browser, device and renderer where relevant
> - Actual performance measurements if available
> - Remaining defects and unverified requirements
>
> The agent must never claim it viewed a reference, ran the game,
> used a GPU, measured performance or passed a test unless it
> actually did so.
>
> 6. OUTPUT FORMAT
>
> Provide:
>
> 1. REFERENCE INTERPRETATION
>    Concise observations, clearly separated from assumptions.
>    Omit this section if I supplied no references.
>
> 2. KEY DECISIONS
>    Only consequential assumptions, including platform, delivery
>    and target device.
>
> 3. TECHNOLOGY CHECK
>    Verified versions, date and official source links when
>    available. Otherwise state what remains unverified.
>
> 4. FINAL GAME PROMPT
>    One complete, copy-ready prompt tailored to my idea.
>
> If I request the prompt alone, return only the prompt, including
> any essential assumptions and uncertainty inside it.
>
> USER INPUT
>
> Idea or brief:
> [Write a short idea or paste a detailed brief.]
>
> References:
> [Attach images or video, or provide accessible links. Explain
> what each reference should influence if that matters.]
>
> Platform and delivery:
> [Optional: browser, mobile, desktop, offline single HTML file,
> existing repository, or another target.]
>
> Controls and player mode:
> [Optional: keyboard, touch, gamepad, self-playing, or mixed.]
>
> Must keep:
> [Optional: list non-negotiable details.]
>
> Avoid:
> [Optional: list unwanted visuals, mechanics or dependencies.]
>
> Other constraints:
> [Optional: target devices, performance, accessibility, budget,
> deadline or preferred tools.]
>

### Movez (@0xMovez) — 2026-11-07
- Type: bookmark
- Gist: Awesome-REA: a huge reverse-engineering library that AI agents can read through llms.txt and a JSON API.
- URL: https://x.com/0xMovez/status/2119084345134555182

> RIP closed-source (1975-2026)...
>
> solo dev just released the Wikipedia of reverse engineering for your AI agents 
>
> this is f*cking dangerous.
>
> It’s called Awesome-REA, and it lets you to:
>
> ~ inspect, deobfuscate and rebuild websites.
> ~ decompile, port and rebuild games and their engines.
> ~ break down Android, .NET, JVM and Electron apps.
> ~ take apart native binaries with disassemblers, decompilers, debuggers and diffing tools.
> ~ extract and analyze firmware, then decode device protocols and packet captures.
> ~ plug MCP servers and agent workflows into your AI coding agent.
>
> it comes with 1,253 curated resources, 431 real cases, 235 papers and 3,309 indexed repos.
>
> and your agent can read all of it through llms.txt and a JSON API.
>
> find the GitHub link below ↓
>
> (Quoted @0xMovez: "REA is the most powerful thing on the internet right now
>
> it lets your AI agent reverse-engineer any app from scratch
>
> i connected REA to Opus 5.5 and reverse-engineered paid 10 apps that gained 13K+ installs
>
> in this article, I reveal the full workflow: https://t.co/NB6UZqfFh9")
>
> [Image: GitHub repo Awesome-REA screenshot — about 10.1k stars and 1.7k forks, described as curated reverse-engineering tools, cases, and papers for websites, games, apps, binaries, firmware, and protocols.]


### Movez (@0xMovez) — 2026-11-08
- Type: bookmark
- Gist: Meta open-sourced Astryx design system for AI agents; how to plug into Claude and GrokBot agents.
- URL: https://x.com/0xMovez/status/2119497605088419884

> this is wild... Meta just open-sourced the design system behind 13,000+ of its apps, adapted for AI agents. your AI agent can finally build UI that doesn’t look like AI built it. here’s how to plug Astryx into Claude and GrokBot agents…

### Elon Musk (@elonmusk) — 2026-11-09
- Type: repost
- Gist: Elon held a round table with the Grok Bot engineering team; fixes overnight, big improvement expected by tomorrow.
- URL: https://x.com/elonmusk/status/2119617455102333206

> Just did a round table review with the Grok @Bot engineering team. Fixes are being implemented overnight and you should notice a dramatic improvement by tomorrow. If not, reply to this post and we will address any remaining issues right away.

### RoundtableSpace (@RoundtableSpace) — 2026-11-07
- Type: repost
- Gist: Demis Hassabis: one person who understands AI will outperform a whole startup team; AI builders will run companies with a tenth of the headcount.
- URL: https://x.com/RoundtableSpace/status/2119093769991774480

> DeepMind CEO Demis Hassabis: "One person who really understands AI will outperform an entire startup team. In 5 years, the people who build with AI will run whole companies with a tenth of the headcount"

### Elon Musk (@elonmusk) — 2026-11-08
- Type: repost
- Gist: Grok Bot fixes for token efficiency and smarter behavior underway.
- URL: https://x.com/elonmusk/status/2119419126045454531

> Grok Bot fixes for improved token efficiency and smarter behavior are underway

### Akshay (@akshay_pachaar) — 2026-11-08
- Type: repost
- Gist: NVIDIA Auto Ontology tackles text-to-SQL returning wrong numbers because agents guess column meaning.
- URL: https://x.com/akshay_pachaar/status/2119415218514370583

> NVIDIA just fixed text-to-SQL’s biggest problem! the release is called Auto Ontology, and it targets the reason an agent can write valid SQL against a company database and still return the wrong number. the database stores columns, and the agent has to guess what they mean.

## Run 2026-11-10T09:15:00-05:00

### Grok Bot (@bot) — 2026-11-09
- Type: repost
- Gist: Weekly limits were reset for all Grok Bot users.
- URL: https://x.com/bot/status/2119871982946971659

> We've reset weekly limits for all Grok Bot users.
> 
> Enjoy!

### @danikkk_wqs — 2026-11-10
- Type: bookmark
- Gist: I can't f*cking believe this: the CEO of Y Combinator put his own second brain on GitHub, and it's one clone a
- URL: https://x.com/danikkk_wqs/status/2120148662948942128

> I can't f*cking believe this: the CEO of Y Combinator put his own second brain on GitHub, and it's one clone away from being yours
> 
> 7 second brains you probably haven't seen, all ready to clone tonight:
> 
> 1. gbrain · 32.4K stars
> Garry Tan's own agent brain. every fact remembers https://t.co/dj0bzF2686 https://t.co/ILHWwmxwOy

### Tesla Owners Silicon Valley (@teslaownersSV) — 2026-11-13
- Type: repost
- Gist: Kickoff of the X Creator event in San Francisco.
- URL: https://x.com/teslaownersSV/status/2121086781387120791

> Seeing @allegrajacchia kick off the 𝕏 Creator event in SF https://t.co/IzHM09t8b3

### Nikhil (@nikpil06) — 2026-11-13
- Type: repost
- Gist: Nexus: agentic workforce for forward-deployed teams.
- URL: https://x.com/nikpil06/status/2121295657239740737

> Introducing Nexus
> 
> The agentic workforce for deployment teams that helps deliver and deploy for customers faster
> 
> Forward deployed teams build the best AI for others, but  there's no AI to help them 10x. We just built that!
> 
> Nexus functions as a proactive context layer across https://t.co/9JkEg3n6fn

### Brian Roemmele (@BrianRoemmele) — 2026-11-14
- Type: bookmark
- Gist: Brian Roemmele promotes a Grok Bot that builds a year-retrospective magazine PDF of your X posts.
- URL: https://x.com/BrianRoemmele/status/2121635168314441948

> GROK BOT: YOU NEED A YEAR RETROSPECTIVE MAGAZINE OF YOUR X POSTINGS.
> 
> This Grok Bot linked below will build you a publication worthy high gloss magazine PDF ready to print if you want and save to review.
> 
> Get your own X Magazine now: https://t.co/bb6mB8O7W6 https://t.co/VTFpWOXhJc https://t.co/axUkpELlzA

### lauren (@poteto) — 2026-11-14
- Type: repost
- Gist: AIE talk on how the Grok Bot team ships fast without sacrificing quality.
- URL: https://x.com/poteto/status/2121673563489140863

> my AIE talk is up! come hear how the grok @bot team ships so quickly without compromise on quality
> 
> https://t.co/Fel7tlxqSL

## Daily run 2026-11-16T09:00-05:00

### Herrington Darkholme (@hd_nvim) — 2026-11-14
- Type: repost
- Gist: Image post quoting NVIDIA's 2016 gift of a DGX-1 supercomputer to OpenAI.
- URL: https://x.com/hd_nvim/status/2121438976070603143

> https://t.co/PO4UX8aiuU [image] — quotes @nvidia 2016: "We proudly gave @OpenAI our NVIDIA DGX-1 supercomputer to work on #AI's toughest problems."

### Vaibhav Sisinty (@VaibhavSisinty) — 2026-11-16
- Type: bookmark
- Gist: Top 10 most-installed Claude skills this week, led by one that reverse engineers any app with agents.
- URL: https://x.com/VaibhavSisinty/status/2122366618705797317

> One skill lets you reverse engineer any app with agents.
> 
> It gained the most momentum of any Claude skill this week.
> 
> Here are the 10 that developers installed and starred the most.

### Dilum Sanjaya (@DilumSanjaya) — 2026-11-16
- Type: bookmark
- Gist: Interactive app for learning system design visually, aimed at vibe coders.
- URL: https://x.com/DilumSanjaya/status/2122373063560110320

> Understanding system design helps you build better apps, even when vibe coding.
> 
> Better architecture decisions. Better AI prompts. Fewer surprises when your app grows.
> 
> So I built an interactive app to learn system design visually.
> 
> https://t.co/O0Rz621CcI https://t.co/qRdAYtVsYJ

### Elon Musk (@elonmusk) — 2026-11-17
- Type: repost
- Gist: Elon Musk post: "Grok @Bot".
- URL: https://x.com/elonmusk/status/2122560774073901341

> Grok @Bot https://t.co/QAH6t9O3pH

### ANIA (@theaiagencysv) — 2026-11-16
- Type: repost
- Gist: American SI Consortium for El Salvador, anchored by Dell, designated for sovereign superintelligence.
- URL: https://x.com/theaiagencysv/status/2122469769765097674

> Sovereign Super Intelligence, deployed in El Salvador.
> 
> The American SI Consortium for El Salvador, anchored by @Dell , is now officially designated.
> 
> https://t.co/EoIxYGSu4W https://t.co/lx75YcskaC

### kev (@koppkev) — 2026-11-17
- Type: bookmark
- Gist: Post on unslopping a vibecoded website.
- URL: https://x.com/koppkev/status/2122633959888851130

> Unslopping a vibecoded website
> 
> https://t.co/R9n7nkLDtg https://t.co/jCdEHUL0sv

### MAX (@maxxmalist) — 2026-11-17
- Type: bookmark
- Gist: Prompt to paste into Claude Code to act as a creative strategist.
- URL: https://x.com/maxxmalist/status/2122825850076934279

> this prompt will change your life
> 
> copy and paste it to claude code and watch it become top-tier creative strategist https://t.co/TLsf12fM06 https://t.co/RvgvbNs56j

### Grok Bot (@bot) — 2026-11-17
- Type: repost
- Gist: Five Bots now hold full-time roles on an accounting team handling order-to-cash.
- URL: https://x.com/bot/status/2122771386456551516

> Five Bots now have full-time roles on our accounting team. We onboard, train, and manage them just like human teammates.
> 
> Here's how we built them to handle the order-to-cash process, from provisioning customer accounts to collecting payments.
> 
> https://t.co/v3uuGoLWhP

### AI Edge (@aiedge_) — 2026-11-15
- Type: repost
- Gist: SpaceX engineer on using AI to code, framed as a must-watch.
- URL: https://x.com/aiedge_/status/2121922409276338506

> F*ck your Netflix tonight.
> 
> This SpaceX engineer just revealed EVERYTHING you need to know about using AI to code.
> 
> Shouldn't be free... https://t.co/8lgYQ1FLbn

### AI Will (@FinanceYF5) — 2026-11-18
- Type: repost
- Gist: Profile of Lauren Tan (poteto), core engineer on Grok Bot: Netflix, Meta, Cursor.
- URL: https://x.com/FinanceYF5/status/2122893099839975709

> 从 13 岁接触设计，到成为 Grok Bot 核心工程师，Lauren Tan（poteto）的经历挺有意思。
> 
> 她曾靠重新设计学校网站赚到第一笔钱，学金融期间爱上编程，创业失败后凭一场技术演讲进入 DockYard。
> 
> 后来从澳大利亚去了美国，在 Netflix 工作近 4 年、Meta 工作 6 年，随后加入 Cursor，如今参与 Grok Bot https://t.co/h96BTns17e

### Brian Roemmele (@BrianRoemmele) — 2026-11-21
- Type: Repost
- Gist: Roemmele clarifies ARTEX is open-source orchestration code with no model inside, citing an FBI advisory.
- URL: https://x.com/BrianRoemmele/status/2123950603101675569

> FYI:
> 
> ARTEX is open-source code that does not run on its own. It has no language model inside it. Read that 5 times.
> 
> The framework sends goals written in plain language to external models and receives the steps those models generate. The FBI advisory lists the models it …

### higgsfield_ai (@higgsfield_ai) — 2026-11-21
- Type: Repost
- Gist: Claude built a 2,538-asset Blender town, rendered on Higgsfield GPUs in 74 minutes.
- URL: https://x.com/higgsfield_ai/status/2123946259329249320

> Claude built a Miami-style town in Blender with 2,538 assets.
> 
> Rendered in Unreal Engine on Higgsfield GPU Harness in 74 minutes.

### Brian Roemmele (@BrianRoemmele) — 2026-11-17
- Type: Repost
- Gist: Clarifies ARTEX is open-source framework with no model inside; it sends plain-language goals to external models.
- URL: https://x.com/BrianRoemmele/status/2122776495315947748

> FYI:
> 
> ARTEX is open-source code that does not run on its own. It has no language model inside it. 
> 
> Read that 5 times.
> 
> The framework sends goals written in plain language to external models and receives the steps those models generate. 
> 
> The FBI advisory lists the models it connects to: Claude from Anthropic, GPT from OpenAI. 
> 
> The same advisory states that Chinese models, mainly DeepSeek, appeared most often on the servers used in the attacks it tracked. But clearly this would be the perfect fake. Why? Blame open source. DeepSeek by their own definition is far weaker than Anthropic and OpenAI models, right?
> 
> Because the program only works when it can reach one of those services, the attack speed the FBI described depends on the availability and pricing of those cloud APIs. 
> 
> Removing the original GitHub repository in October 2026 did not change that dependency; copies and the commercial version still call the same external models.
> The result is a free piece of software whose practical power is limited by the policies and access controls of the companies that host the models.
> 
> ARTEX Is simple software and not AI and is already duplicated in many other versions.
> 
> ALL get real power from Anthropic and OpenAI. Not free open source “weaker” AI models.
> 
> Are we clear?


## @poteto (lauren) · 2026-11-24 · repost
- Gist: pstack /reframe skill for sharpening prompts; pairs with /sharpen.
- URL: https://x.com/poteto/status/2125029185379008573

> you can only prompt what you can imagine
> 
> try the new /reframe skill in pstack - for when you know what you want but are struggling to communicate it. works great with /sharpen! 
> 
> https://t.co/lOpojdZtT2


## @ArtificialAnlys (Artificial Analysis) · 2026-11-23 · repost
- Gist: Phonic 1.1 becomes #1 on Artificial Analysis speech-to-speech index.
- URL: https://x.com/ArtificialAnlys/status/2124918494110298127

> Phonic 1.1 (High) is the new #1 on the Artificial Analysis Speech to Speech Index at 89.1, taking the top spot from Phonic's own Phonic 1 (87.1), released less than a month ago
> 
> Congratulations to @phonic_co  on the release! 🧵 https://t.co/a0C7CPnbtw

### 0xjmori (@0xjmori) — 2026-11-24
- Type: bookmark
- Gist: Thread-promo: Grok Bot Black Friday price-watching prompts for six stores.
- URL: https://x.com/0xjmori/status/2125227960877597047

> Holy f*ck... Elon Musk's team just made fake Black Friday deals useless
> 
> Yesterday Elon posted "Grok Bot can find you Black Friday deals"
> 
> Set it up once and it checks every store every couple of hours, then pings you only when a price actually drops
> 
> 6 deals I'm never falling for again, and the exact line I say:
> 
> → Best Buy: "The 65 inch OLED deal is $1,299. Was it cheaper in October? Then wait"
> → Amazon: "Ping me when AirPods Pro 3 hit their lowest price in 90 days"
> → Walmart: "Buy the PS5 Pro the day it's $100 off, not before"
> → Target: "Price match anything I bought this month that drops on Friday"
> → Dyson: "The tag says was $749. Tell me what it really sold for in September"
> → Costco: "Check if my whole list is cheaper here than the Black Friday deal"
> 
> Add one rule first: never buy anything without asking me
> 
> Say the Best Buy line to Grok Bot tonight
> 
> Then read how to turn one bot like this into a whole team in the article below ↓

### dingyi (@dingyi) — 2026-11-24
- Type: bookmark
- Gist: Tip: `npx skills add` scandinavian-design skill for clean page styling.
- URL: https://x.com/dingyi/status/2125196993857565008

> 让你的页面变得贼干净：npx skills add ericzakariasson/scandinavian-design
> 
> https://t.co/JhZJnkMino https://t.co/cfFGhSG3hr

### orcdev (@orcdev) — 2026-11-24
- Type: bookmark
- Gist: Copybook by Neon: typed, tested agent prompts living in your repo.
- URL: https://x.com/orcdev/status/2125207720559010113

> Introducing https://t.co/HCnsQRj41U
> 
> In this agentic era, we have prompts all over our projects.  
> 
> But do they actually work?  
> 
> I built Copybook at @neondatabase to fix that, and of course it's open source.  
> 
> Typed snippets, commands and agent prompts that live in your repo, get snapshotted, tested, and run through real coding agents.
> 
> Real PR example below 🧵

### Polymarket (@Polymarket) — 2026-11-23
- Type: repost
- Gist: OpenAI 'OpenWorks' pays AI experts up to $8k/month to help small businesses adopt AI.
- URL: https://x.com/Polymarket/status/2124924942726902206

> JUST IN: OpenAI announces it will pay AI experts up to $8,000/month to help local small businesses adopt artificial intelligence through its new "OpenWorks" program.

### kaivectorf (@kaivectorf) — 2026-11-25
- Type: bookmark
- Gist: Elon: ~3 years left to earn from selling your work before AI takes most tasks.
- URL: https://x.com/kaivectorf/status/2125668428719739366

> This is f*cking insane. Elon Musk (Founder &amp; CEO of SpaceXSI and Tesla) cautions that the time left is short:
> 
> “You have 3 years at most to keep earning from selling your work. After that, AI takes over most tasks, and paying people for their time stops making sense.
> 
> The https://t.co/JNCjoA9fkP https://t.co/ePAQEGvyqR

### Andrej Karpathy (@karpathy) — 2026-11-26
- Type: repost
- Gist: Claude built a Civ-style US map from 31 real data sources (45K lines).
- URL: https://x.com/karpathy/status/2125779541952246039

> I asked Claude to populate a Civilization-style game map with real data from the US. Opus 5.5 downloaded and parse a ton of public data and 7 hours and 45K lines of code later... it works :)
> 
> - 31 real data sources including Census, BEA, BLS, EIA, NOAA, USGS, DoD, NPS, FAA, FEMA, https://t.co/HiXfcCLxeO

### Déborah (@dvorahfr) — 2026-11-24
- Type: repost
- Gist: User runs an armada of task-specific Grok bots; turnkey video-production bot.
- URL: https://x.com/dvorahfr/status/2125164682059079871

> I have an armada of Grok bots, each dedicated to a specific task. 
> I love them; they are such efficient assistants—I couldn’t do without them anymore.
> 
> I recently integrated a "turnkey" Grok bot designed to assist with video production. 
> I explained my requirements to this bot, which then consulted with another IA—one that refused to use the software I recommended and instead STRONGLY urged me to use a different program.
> 
>  After a long conversation, I give in. Since I wanted to put this bot to the test, I agreed. 
> 
> My bot instructed the other AI to use the software it had proposed. This IA ended up draining my account, and the result is absolutely terrible!
> 
> I’ve expressed my dissatisfaction to my bot, pointing out that I had already stated my preferences and that I should have been listened to! 
> My Bot told me I was right—that I had indeed stated my preferences and that I wouldn’t have been disappointed with my proposed solution.
>  My Grok bot said it would handle things as best it could to ensure it wouldn’t cost me anything, and the two AIs conferred with each other to come up with a solution for me.
> 
> In the end, I still had to pay, at least in part, for the new versions—but my Grok bot did a pretty good job of helping me avoid a repeat of that situation.
> 
> An entirely new world is opening up before us. 
> 
> We now interact with artificial intelligence; I have even gone so far as to negotiate prices and seek customer service from robots. 
> 
> Although it cost me quite a few tokens, the experience was extremely rewarding. 
> We must learn to navigate a professional environment populated by highly efficient robots—which, for the time being at least, are not infallible.
> 
>  Fortunately my  Grok bot looked out for my interests.
> 
>  Do not hesitate to question the choices made by AIs; they often tend to favor the fastest path or the one that consumes the least energy—I’m not entirely sure which.
>  If it were a human, I’d say they were simply choosing the path of least effort.

### 傅盛 (@FuSheng_0306) — 2026-11-27
- Type: repost
- Gist: Claimed PPT made with unreleased Opus 5.6, video demo.
- URL: https://x.com/FuSheng_0306/status/2126199953957720574

> 这个PPT据说是用尚未发布的Opus 5.6做的，真的是前端看了会流泪，动画师看了会心碎， PPT汇报专员看完更是当场崩溃。
> 
> 大家直接看视频，感受一下。 https://t.co/Nt3OmIrHVM

### Dongxi 东锡 NLP (@dongxi_nlp) — 2026-11-27
- Type: repost
- Gist: Tutorial on off-policy distillation, Kimi-K3.1-Pro into Qwen3.8-27B.
- URL: https://x.com/dongxi_nlp/status/2126229151468118065

> 感兴趣的可以跟着这篇文章学习蒸馏的基础技术：
> 
> off-policy distillation
> 
> 把 Kimi-K3.1-Pro 蒸馏进 Qwen3.8-27 B https://t.co/MOCEsFzWxh

### @amuse (@amuse) — 2026-11-28
- Type: repost
- Gist: 'SUPERINTELLIGENCE: it is real…' (media post).
- URL: https://x.com/amuse/status/2126498212982710545

> SUPERINTELLIGENCE: it is real… https://t.co/y5vO6ZnifT

### JohnGaolt (@BrianRoemmele) — 2026-11-27
- Type: repost
- Gist: Brian Roemmele: top AI models built only 'just good enough'.
- URL: https://x.com/BrianRoemmele/status/2126307647993643262

> Some call them the best AI models. The reality is they are built to be only just good enough in some limited ways. This is not an accident but a purposeful plan by a group of cult members that are certain they know better than you.
> 
> Fortunately they will rapidly not be the best https://t.co/mmlf8GPuf6

### Texas Twins Dad (@Texas_Twins_Dad) — 2026-11-27
- Type: bookmark
- Gist: Texas_Twins_Dad manages 30+ Grok Bots like a company (bookmark).
- URL: https://x.com/Texas_Twins_Dad/status/2126429518579830914

> Here's an example of how I manage my Grok Bots like a company. I currently have more than 30 bots. https://t.co/MoqKYEQkcV https://t.co/Y279e7NZME

### Iron Giant (@irongiantXBT) — 2026-11-28
- Type: bookmark
- Gist: SpaceXAI engineers built 54 free Grok bots; video walks through the marketplace list.
- URL: https://x.com/irongiantXBT/status/2126776644471824636

> SPACEXAI ENGINEERS BUILT 54 GROK BOTS AND EVERY SINGLE ONE IS FREE TO INSTALL
> 
> Shub Gaur, Lauren Tan, Matt Palmer and 22 more people on the team made them - Shub alone shipped 7
> 
> the video walks through the full list from the Grok @bot marketplace, every bot with a one-line breakdown of what it does
> 
> bots like these sell for $20-300 on other platforms
> 
> on Grok you open the marketplace, pick the one you need and hit add - the 72-hour build, the config files and the prompt engineering are already done for you
> 
> how to use the video:
> > let the highlight run through all 54
> > pause on the one that handles the job you hate
> > install that bot first
> 
> full marketplace
> https://t.co/Rr2bp828Fn

### AI.Engineer (@aiDotEngineer) — 2026-11-27
- Type: bookmark
- Gist: Cloudflare talk: small decision models can beat giant LLMs, fewer calls/tokens.
- URL: https://x.com/aiDotEngineer/status/2126315113565097985

> Your LLM might be overkill.
> 
> @michellechen of @Cloudflare on the path from serving giant models to training small decision models, with a CI triage demo that uses fewer calls and tokens.
> 
> Full Code Summit talk:
> https://t.co/YZXIyWMFie https://t.co/DGiJMCfBL9

### Dhruvam (@Dhruvam987) — 2026-11-29
- Type: repost
- Gist: Machine learning in 2026 roadmap graphic.
- URL: https://x.com/Dhruvam987/status/2127018324974539207

> Machine learning in 2026 https://t.co/zXJ937yfyp

### Mr Panda (@PandaTalk8) — 2026-11-29
- Type: repost
- Gist: User boycotts Anthropic, switches subscriptions to ChatGPT and Gemini.
- URL: https://x.com/PandaTalk8/status/2126903660542316974

> 抵制 Anthropic， 我已经把订阅模型切换到chatgpt 和 gemini 了。 https://t.co/A4dRSTpX4R

### 知识猫 (@GeekCatX) — 2026-11-30
- Type: repost
- Gist: Google 刚刚发布了一门用 Gemini 4 Neon 构建 AI 智能体的 1 小时课程，非常值得一看！ https://t.co/qUFYFCdvdM
- URL: https://x.com/GeekCatX/status/2127272784997061022

> Google 刚刚发布了一门用 Gemini 4 Neon 构建 AI 智能体的 1 小时课程，非常值得一看！ https://t.co/qUFYFCdvdM

### 加西 (@gaoyy9) — 2026-11-30
- Type: repost
- Gist: 道歉信：我不应该揭露 Google 尊敬的 Google： 我错了。 昨天晚上，我做了一件很不懂事的事：我把 Gemini Pro 套餐和 Ultra 套餐里的 Neon High 模型，各自拿去跑了
- URL: https://x.com/gaoyy9/status/2127195730104508465

> 道歉信：我不应该揭露 Google
> 尊敬的 Google：
> 
> 我错了。
> 
> 昨天晚上，我做了一件很不懂事的事：我把 Gemini Pro 套餐和 Ultra 套餐里的 Neon High 模型，各自拿去跑了一遍模型指纹测试。两边挂的是同一个名字，测出来的指纹却对不上。Ultra 里的那个是它自己，Pro 里的那个，像是兑过水的。
> 
> 更不懂事的是，我把结果发到了 X 上。
> 
> 今天早上醒来，我的 Google 账号已经停用。不只是 Gemini，是整个 Google 账号，连同 Gmail 和里面的一切。
> 
> 经过一早上的深刻反省，我认识到自己犯了以下错误。
> 
> 一、我不该好奇。
> 
> 作为付费用户，我的本分是付费。菜单上写着 Neon High，端上来的就是 Neon High。我居然跑去后厨看了一眼，这是对餐厅的不尊重。
> 
> 二、我不该以为名字相同的东西就是同一个东西。
> 
> 这是我的认知局限。同一个名字，在不同价位的套餐里可以有不同的“理解”，这大概叫产品分层。是我格局小了。
> 
> 三、我不该把结果发出来。
> 
> 发现了问题，正确的做法是憋着。我不但发了，还有不少海外网友把它转到了 Google 高管的推文下面，打扰了各位的评论区。评论区本来是用来夸新品发布的。
> 
> 四、我不该以为自己是人。
> 
> 停用通知写得很清楚：我的账号“可能是由计算机程序或机器人创建的”。
> 
> 我给模型验了一次指纹，Google 也给我验了一次。结论是：模型没有问题，我是假的。
> 
> 付着订阅费，今天才知道自己是个机器人。感谢告知。
> 
> 五、我不该把两件事联系在一起。
> 
> 昨晚发推，今早封号，这当然是巧合。风控系统恰好在这一夜之间，独立地发现了我不是人。我为自己脑子里闪过“这两件事有关”的念头，再道一次歉。
> 
> 通知还说，从 2027 年 10 月 26 日起，系统将“考虑”删除这个账号。将近一年的反省期，很宽厚了。
> 
> 为表诚意，我保证：
> 
> 今后只看牌子，不看成分。
> 今后只付费，不测试。
> 今后发现任何问题，第一时间怀疑自己。
> 道歉到此为止。下面两个问题不是反讽：
> 
> Pro 套餐里的 Neon High 和 Ultra 套餐里的 Neon High，是不是同一个模型？如果不是，差别在哪，为什么用同一个名字？
> 我的账号究竟因为什么被停用？如果是误判，请恢复。
> 测试截图在我的原推里，工具是公开的，谁都可以复现。如果是我测错了，请指出来。我会再写一封道歉信，那封是真的。
> 
> 一个被认定为机器人的付费用户 2026 年 11 月 30 日
> 
> I owe Google an apology. I should never have checked whether "Neon High" in Pro is the same model as "Neon High" in Ultra, and I definitely shouldn't have posted the results.The next morning my entire Google account was disabled. Reason given: I "may be a bot."Two questions:Are they the same model?
> Why was my account disabled?
> @sundarpichai @demishassabis @joshwoodward @OfficialLoganK @GeminiApp @_mohansolo

### Vijay Boyapati (@real_vijay) — 2026-11-29
- Type: repost
- Gist: If Anthropic or OpenAI build tools that break the encryption that much of the Internet is built on, 
- URL: https://x.com/real_vijay/status/2127057416416383005

> If Anthropic or OpenAI build tools that break the encryption that much of the Internet is built on, those companies should be liable for the chaos that ensues. If someone build a tool that allowed every front door lock in the US to easily be broken into and this resulted in a wave of thefts, they would be liable for it.

### Akshay 🚀 (@akshay_pachaar) — 2026-12-04
- Type: repost
- Gist: PixelRAG: open-source visual-search retrieval that screenshots pages instead of parsing HTML.
- URL: https://x.com/akshay_pachaar/status/2128835706965651752

> Web scraping will never be the same.
> 
> (100% open-source visual search at scale)
> 
> PixelRAG is a retrieval system that skips HTML parsing completely.
> 
> Instead of scraping a page into text and embedding chunks, it screenshots the page and retrieves the image. A vision-language model https://t.co/r1g97xpwU1 https://t.co/tYKRgKDvSR
