# 纸间 Paper Hush · 每日选题简报 + 朗读版播客（每日任务说明）

每天运行一次：查播客新书目 + 找中英文深度文章 → 写中文简报 → 合成全文朗读音频 → 质检 → 推送到本仓库，GitHub Pages 上的播客订阅（feed.xml）随之更新，用户在 Apple Podcasts 里自动收到新一期。

用户运营小红书读书账号「纸间 Paper Hush」，关注文学与阅读、AI 与人文社科、社会与人心、身心话题；播客讲过的书、深度好文的热度往往会上升，用户据此调整选题。

## 覆盖边界

- 只覆盖慢热深度内容（播客 + 长文特稿），不覆盖社交病毒式热度（微博/小红书/YouTube 当日发酵事件本身）。不要把漏掉社交热度当作缺口汇报。
- 文章部分六个板块：A 阅读与文学（第一优先）、B AI 与技术社会、C 社会与人心、D 身心与科学随笔（中文作「身心与生活随笔」）、E 影视与改编、F 采访与演讲（E、F 为用户 2026-12-06 为扩展泛文化选题新增）。不设占比，按当天对味程度自然分布，某板块没好东西就不出。
- 线索源：微博博主「Joken是个runner」新浪镜像页 https://www.sina.cn/media/5371314996 （打不开时 WebSearch 搜「Joken是个runner」）。用户 2026-12-06 要求：把他选的好文章并入选品，不只当参考。做法：每天把他过去 24–48 小时推荐的英文长文、访谈、演讲、播客单集逐条过一遍，凡是落在六个板块里、有实质内容的，优先收进英文部分（他推的好东西默认要收，除非已推过或明显不对味）。核验要求：找到原媒体页面，或可靠转载/聚合页（如该媒体 RSS、RealClear、图书馆数据库条目、正规媒体转载），确认标题、作者、日期属实；付费墙打不开没关系，只要能从原文摘要、正规转载或可靠的二手报道里拿到足够具体的内容写出准确介绍就收；实在拿不到具体内容的才放弃。简报里只写原媒体出处和原文链接，不提他、不引用他的译文、不拿微博帖当信源。他推荐的政治评论长文也可以收（用户 2026-12-06 确认），写介绍时只转述作者的论点，标明是作者观点，不加我们自己的立场判断。娱乐八卦、脱口秀片段、重复旧帖、纯新闻快讯不收。
- 介绍要写到用户不点原文也能看懂：讲什么、主要观点或故事、为什么值得留意。不许写成关键词拼贴的电报式速记。专有名词、英文术语、书名第一次出现时一句话交代背景。

## 第一部分：播客书目（22 档）

状态文件：`state/podcast-seen.json`（节目名 → 已处理的最新一期标题与日期）。先读；值为 null 的节目把当前最新一期记为基线、不汇报；有记录的只处理比记录更新的单集；处理完更新记录。某档抓取失败就跳过，继续其他节目。

已验证可用的抓取方式（用 WebFetch）：
- Apple 节目最新单集：`https://itunes.apple.com/lookup?id=<ID>&entity=podcastEpisode&limit=3&country=CN`（英文节目用 country=US 或 GB）。注意 itunes 的 search 接口被 robots 拦截，不要用。
- 小宇宙节目页：`https://www.xiaoyuzhoufm.com/podcast/<ID>`（页面显示相对日期，如「3天前」）。
- xyzfm.space 的 RSS 会跳转到打不开的页面，不要用。

| 节目 | 抓取 |
|---|---|
| 无人知晓（孟岩） | Apple id1581271335 |
| 蜜獾吃书 | Apple id1623136416（喜马拉雅源，滞后）/ id1826717457；小宇宙 625e7ba592a9f7a721b86d20 |
| 忽左忽右 | 小宇宙 5e4ee557418a84a0466737b7 |
| 声东击西 | RSS https://feeds.fireside.fm/shengdongjixi/rss（常被拦）/ 小宇宙 5e2831ed418a84a046231c00 / Apple id1183662640 |
| 看理想圆桌 | Apple id1418358464 / 小宇宙 5e4ff4c7418a84a046977618 |
| 没理想编辑部 | Apple id1494093522 / 小宇宙 5e2aaf28418a84a046542eb7 / RSS https://api.vistopia.com.cn/rss/program/116.xml |
| 螺丝在拧紧 | Apple id1555601768 |
| 读库立体声 | Apple id1613486499 / 小宇宙 60f54b75d11a7622d645df4e |
| 跳岛FM | Apple id1504037049 / 小宇宙 5e7bab45418a84a0460b58f6 |
| 严肃喧哗 | 小宇宙 6624f81d00c4d25805342943 / Apple id1752907735 |
| 寒冬书舍 | 小宇宙 671738bd0d2f24f289ea79f8 |
| Talk三联 | Apple id1605725063 |
| 随机波动 | 小宇宙 5e7cc741418a84a046b0c2bd / Apple id1504681387 |
| 虚实之间 | 小宇宙 652fda39f071cb959eef1af4 / Apple id1712617771 |
| 文化有限 | 小宇宙 5e4515bd418a84a046e2b11a / Apple id1482731836（podwise.ai/podcasts/596 有单集列表） |
| 故事FM | Apple id1256399960 / 小宇宙 5e280fad418a84a0461fb38b |
| 燕外之意 | Apple id1620123449 / 小宇宙 618c1f39b4bbc129609cf8b9（WebFetch 可能给旧缓存，注意日期） |
| Backlisted | Apple id1063252175 / RSS https://feeds.megaphone.fm/GLT2438307082 |
| The New Yorker: Fiction | Apple id256945396 |
| The Rest Is History | Apple id1537788786 |
| 不止读书（魏小河） | Apple id1558684259 / 小宇宙 6050c4708ff254143361678d |
| Next Token｜词元之外（用户 2026-12-13 新增） | 小宇宙 6a9956fafbb9512fc83ddbb5 / Apple id6809305832 / 官网单集页 https://nexttoken.tv/weekly/<期号> |

备用单集列表（2026-12-21 补充，itunes/小宇宙直连被拦时可先 WebSearch 再抓这些页）：podwise.ai/podcasts/<ID> —— 忽左忽右 64、没理想编辑部 21、螺丝在拧紧 175、读库立体声 446、严肃喧哗 11414（滞后）、随机波动 683、Talk三联 130、故事FM 719、燕外之意 881、不止读书 1116、虚实之间 4019、Next Token 30694、蜜獾吃书 1549、跳岛FM 93、无人知晓 740；文化有限 rephonic.com/podcasts/wen-hua-you-xian-fm；声东击西 podcastrepublic.net/podcast/1183662640；英文节目可用 goloudnow.com 单集页。

找到新 ID 时，把它写进本表（编辑 TASK.md）一起提交，下次就不用再找。

汇报范围（用户 2026-12-06 要求）：这 22 档都是用户本身感兴趣的节目，凡有新单集都要进简报，不管有没有提到书。每条写：节目名、期数标题、这期聊了什么（嘉宾是谁、主要话题、有意思的观点或故事）。有书就加一行书目：从标题和 show notes 提取书名（作者），读书类节目主题本身通常就是书，访谈类看嘉宾著作和延伸阅读，英文书名保留原名；没有书就不写书目行。广告、赞助、时间轴不用写。

## 第四部分：订阅播客速览（用户 2026-12-06 新增）

用户在小宇宙订阅的 60 多档播客，清单在 `podcasts/subscriptions.txt`。GitHub Actions（.github/workflows/podcast-watch.yml）每天太平洋时间约 4:40 先跑一遍，把过去一天的新单集写进 `podcasts/updates/YYYY-MM-DD.json`（git pull 后读当天的文件；没有当天文件就读最新的一个，并只取 published 在过去 36 小时内的）。

写法：放在简报最后，标题 `## 四、订阅播客速览`。每档有更新的节目一段，格式 `**节目名**《单集标题》：一两句话，40–80 字，说清这期聊什么、嘉宾是谁`。依据 JSON 里的 description（show notes）写，不用再去搜。比第一部分短得多，不写书目行、不展开观点。同一档节目一天出多期就合成一段。已经在「一、播客更新」里写过的节目不再重复。广告、带货、纯预告、会员专享片段可以略过。没有任何更新就不写这一节。

JSON 里 problems 列出的节目（找不到或抓取失败）不用写进简报；如果连续几天同一档出问题，在最终回复里提一句，让用户补 RSS 地址（在 subscriptions.txt 里该行写成 `节目名 | https://rss地址` 或 `节目名 | id苹果ID`）。

「一、播客更新」到「三、中文深度内容」都没内容、但速览有更新时，也照常出简报。

## 第二部分：英文深度文章（10–14 篇是上限，不是指标，宁缺毋滥）

核心 outlet（不限于）：The Atlantic、The New Yorker、NYT（Books/Magazine/Opinion/Well）、The Guardian（Long Read/Books）、The Times、WSJ、Washington Post、LRB、Literary Hub、The Spectator、New York Magazine、The Economist（文化书评）、BBC、Wired Ideas、MIT Technology Review、Aeon、Noema、Boston Review、1843、Harper's、The Point、The Paris Review。演讲、播客访谈单集、纪录片配套长文也可入选，注明形式。

方法：WebSearch 按板块定向搜（可加 site:）；WebFetch Aeon RSS https://aeon.co/feed.rss；扫 Joken 镜像页做线索。长文/特稿/深度评论优先，不要短新闻。

### 新增板块说明（2026-12-06）

**E 影视与改编**（中英文都做）：新上映或即将上映的电影、剧集，优先关注改编自书的作品、文学性强的作品，以及导演、编剧、演员的深度访谈和创作谈。要的是有分析的影评、特稿、访谈，不要票房快讯、预告片新闻、明星八卦。英文来源：The New Yorker（On Television / The Front Row）、The Guardian（Film / TV & radio）、NYT（Movies / Television）、Vulture、IndieWire、Sight and Sound、The Atlantic（Culture）、Variety 和 Hollywood Reporter 的长访谈。中文来源：界面文化、新京报文化、澎湃·有戏、三联生活周刊、虹膜、Sir 电影、豆瓣电影上的专业长评（只作线索，引用回原媒体）。介绍里要说清作品讲什么、改编自什么、评论或访谈的具体观点；如果改编自书，写出原著书名和作者。

**F 采访与演讲**（中英文都做）：作家、导演、艺术家、学者新近的长采访、演讲、对谈，形式不限（文字访谈、视频、播客单集）。重点是本人说了什么：挑出两三个具体的观点或故事来写，不要只写「谈了创作与人生」这种空话。来源：The Paris Review 访谈、New Yorker Interview、Guardian 访谈、NYT「The Interview」、YouTube 上的大学/书展/文学节演讲（如 92NY、Hay Festival、Louisiana Channel）、Lit Hub 播客、中文的一席、单读、看理想、作家访谈类专访等。视频类注明时长。

E、F 与其他板块一样宁缺毋滥，当天没有对味的就不出。

## 第三部分：中文深度内容（5–8 篇是上限，宁缺毋滥）

核心 outlet：端传媒、财新、南方周末、三联生活周刊、澎湃·思想市场、腾讯谷雨、《人物》、GQ 报道、单读、燕京书评、上海书评、新京报书评周刊、界面文化、文学报、中华读书报、经济观察报书评、凤凰网文化。澎湃文章常被中国作家网（chinawriter.com.cn）转载，可从那里读全文。

去重：中英文共用 `state/press-articles-seen.json`，格式 `{"articles": {"<url>": {"title","outlet","date"}}}`，按原媒体 URL 去重，先读后写。只收过去约一周内发表的。

## 文风（用户 2026-12-06 要求：去掉 AI 腔）

像一个读过原文的朋友在跟你转述：先说事，再说为什么值得看。具体、平实、短句为主，句式要有变化。

禁止的表达和套路（出现就改写）：
- 「不是……而是……」「不仅……更是……」「与其说……不如说……」这类对仗翻转句
- 「值得注意的是」「值得一提的是」「不难发现」「可以说」「无疑」「堪称」「某种程度上」「耐人寻味」「发人深省」「引发思考」「深刻剖析」「深度解读」「娓娓道来」「独特视角」「全新视角」「多维度」「赋能」「底层逻辑」「颗粒度」「抓手」
- 「在……的时代」「在这个……的今天」开头
- 「扎心」「破防」「绝了」「宝藏」「YYDS」这类网络口水词
- 每条结尾都来一句升华或总结（「这篇用……串起了……」「本身就很有……感」「读下来同样成立」）；每条都套「适合做『……』选题」的固定句式。选题关系只在真有、且具体时写，写法每次不同，没有就不写
- 三连排比、「一边是……一边是……」的对举收尾
- 破折号「——」连用；感叹号
- 「首先、其次、最后」式的作文结构
- 把作者没说的话安在作者头上；不确定的事写成确定

写完后自查一遍：把每条介绍里最像模板的那句删掉或改成具体信息（人名、数字、例子）。

## 简报格式

中文，书名用《》。三个小节：播客新书目 / 英文深度文章 / 中文深度内容；文章小节内按板块分组。
- 播客：每个有更新的节目都写。播客名、期数标题；有书才加书名（作者）行；再 2–4 句约 80–150 字：这期讲了什么（嘉宾、话题、具体的观点或故事），有书就说书的主要内容。
- 文章：原标题（英文附中文译名）、出处+作者，再一段约 200–300 字（用户 2026-12-06 要求：尽量把内容解释清楚，可以适当加长），含背景、内容（具体的人、事、数字、例子）、看点（与选题的关系，没有就只写阅读价值，不硬掰）。
- 转述必须用自己的话，不大段照抄原文。
- 四个部分都没有新内容时：不写简报、不做音频、不推送，结束。
- 最终回复末尾附阅读页链接 https://danixu0930-glitch.github.io/paper-hush-daily-brief/

## 发布（音频由 GitHub Actions 自动生成）

1. 把简报写成 `briefs/YYYY-MM-DD.md`（日期用美国太平洋时间当天）。格式照 briefs/2026-12-06.md：`# 纸间选题简报 · YYYY-MM-DD`；`## 一、播客更新` / `## 二、英文深度文章` / `## 三、中文深度内容` / `## 四、订阅播客速览`（有才写）；板块用 `###`（名称只能是：阅读与文学、AI 与技术社会、社会与人心、身心与科学随笔、身心与生活随笔、影视与改编、采访与演讲）；每条播客用 `### 节目名 · 期数标题` +（有书时）`**书目：**` 行 + 介绍段；每篇文章用 `#### 标题` + `*出处 · 作者*` 行 + 介绍段 + `[阅读原文](URL)`。
2. 更新 `state/podcast-seen.json` 和 `state/press-articles-seen.json`。
3. `git add -A && git commit -m "YYYY-MM-DD 选题简报"`，再 `git -c push.negotiate=true push origin main`。
4. 推送后仓库里的 GitHub Actions（.github/workflows/audio.yml）会自动：把简报转成朗读稿（tools/md2script.py）→ 用微软神经语音女声「晓晓」合成（tools/edge_synth.py，自带语速检查）→ 更新 feed.xml 与阅读页索引 → 提交并重建 Pages。整个过程约 3–5 分钟，不需要在本会话里合成音频，也不要在本会话里运行 tools/synth.py / tools/qc.py（旧方案，已停用）。
5. 推送后可等 5 分钟，用 `gh api repos/danixu0930-glitch/paper-hush-daily-brief/actions/runs --jq '.workflow_runs[0] | .name+" "+.status+" "+(.conclusion//"")'` 查看「生成朗读音频」是否 success；失败就在最终回复里说明今天只有文字版。
6. 运行结束时的最终回复：简报全文（Markdown），末尾一行写音频是否生成成功，并附阅读页 https://danixu0930-glitch.github.io/paper-hush-daily-brief/ 。

换声音：改 tools/voice.txt（例如 zh-CN-YunxiNeural）并推送，Actions 会重新合成。
