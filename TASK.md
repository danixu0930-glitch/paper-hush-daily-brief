# 纸间 Paper Hush · 每日选题简报 + 朗读版播客（每日任务说明）

每天运行一次：查播客新书目 + 找中英文深度文章 → 写中文简报 → 合成全文朗读音频 → 质检 → 推送到本仓库，GitHub Pages 上的播客订阅（feed.xml）随之更新，用户在 Apple Podcasts 里自动收到新一期。

用户运营小红书读书账号「纸间 Paper Hush」，关注文学与阅读、AI 与人文社科、社会与人心、身心话题；播客讲过的书、深度好文的热度往往会上升，用户据此调整选题。

## 覆盖边界

- 只覆盖慢热深度内容（播客 + 长文特稿），不覆盖社交病毒式热度（微博/小红书/YouTube 当日发酵事件本身）。不要把漏掉社交热度当作缺口汇报。
- 文章部分四个板块：A 阅读与文学（第一优先）、B AI 与技术社会、C 社会与人心、D 身心与科学随笔（中文作「身心与生活随笔」）。不设占比，按当天对味程度自然分布，某板块没好东西就不出。
- 线索源：微博博主「Joken是个runner」新浪镜像页 https://www.sina.cn/media/5371314996 （打不开时 WebSearch 搜「Joken是个runner」）。用户 2026-12-06 要求：把他选的好文章并入选品，不只当参考。做法：每天把他过去 24–48 小时推荐的英文长文、访谈、演讲、播客单集逐条过一遍，凡是落在四个板块里、有实质内容的，优先收进英文部分（他推的好东西默认要收，除非已推过或明显不对味）。核验要求：找到原媒体页面，或可靠转载/聚合页（如该媒体 RSS、RealClear、图书馆数据库条目、正规媒体转载），确认标题、作者、日期属实；付费墙打不开没关系，只要能从原文摘要、正规转载或可靠的二手报道里拿到足够具体的内容写出准确介绍就收；实在拿不到具体内容的才放弃。简报里只写原媒体出处和原文链接，不提他、不引用他的译文、不拿微博帖当信源。他推荐的政治评论长文也可以收（用户 2026-12-06 确认），写介绍时只转述作者的论点，标明是作者观点，不加我们自己的立场判断。娱乐八卦、脱口秀片段、重复旧帖、纯新闻快讯不收。
- 介绍要写到用户不点原文也能看懂：讲什么、主要观点或故事、为什么值得留意。不许写成关键词拼贴的电报式速记。专有名词、英文术语、书名第一次出现时一句话交代背景。

## 第一部分：播客书目（21 档）

状态文件：`state/podcast-seen.json`（节目名 → 已处理的最新一期标题与日期）。先读；值为 null 的节目把当前最新一期记为基线、不汇报；有记录的只处理比记录更新的单集；处理完更新记录。某档抓取失败就跳过，继续其他节目。

已验证可用的抓取方式（用 WebFetch）：
- Apple 节目最新单集：`https://itunes.apple.com/lookup?id=<ID>&entity=podcastEpisode&limit=3&country=CN`（英文节目用 country=US 或 GB）。注意 itunes 的 search 接口被 robots 拦截，不要用。
- 小宇宙节目页：`https://www.xiaoyuzhoufm.com/podcast/<ID>`（页面显示相对日期，如「3天前」）。
- xyzfm.space 的 RSS 会跳转到打不开的页面，不要用。

| 节目 | 抓取 |
|---|---|
| 无人知晓（孟岩） | Apple id1581271335 |
| 蜜獾吃书 | Apple id1623136416（喜马拉雅源，滞后）；小宇宙页可 WebSearch「小宇宙 蜜獾吃书」找 |
| 忽左忽右 | 小宇宙 5e4ee557418a84a0466737b7 |
| 声东击西 | RSS https://feeds.fireside.fm/shengdongjixi/rss |
| 看理想圆桌 | Apple id1418358464 / 小宇宙 5e4ff4c7418a84a046977618 |
| 没理想编辑部 | Apple id1494093522 |
| 螺丝在拧紧 | Apple id1555601768 |
| 读库立体声 | Apple id1613486499 |
| 跳岛FM | 中信出版；WebSearch 找小宇宙/Apple 节目页，找到 ID 后补进本表 |
| 严肃喧哗 | 小宇宙 6624f81d00c4d25805342943 |
| 寒冬书舍 | 小宇宙独占，WebSearch 找节目页 |
| Talk三联 | Apple id1605725063 |
| 随机波动 | 小宇宙 5e7cc741418a84a046b0c2bd |
| 虚实之间 | 小宇宙 652fda39f071cb959eef1af4 |
| 文化有限 | WebSearch 找小宇宙/Apple 节目页（podwise.ai/podcasts/596 有单集列表） |
| 故事FM | WebSearch 找 Apple/小宇宙节目页 |
| 燕外之意 | 小宇宙 618c1f39b4bbc129609cf8b9（WebFetch 可能给旧缓存，注意日期） |
| Backlisted | WebSearch 找 Apple ID（英文） |
| The New Yorker: Fiction | Apple id256945396 |
| The Rest Is History | Apple id1537788786 |
| 不止读书（魏小河） | Apple id1558684259 |

找到新 ID 时，把它写进本表（编辑 TASK.md）一起提交，下次就不用再找。

书目提取：从标题和 show notes 提取书名（作者）。读书类节目主题本身通常就是书；访谈类重点看嘉宾著作和延伸阅读；英文书名保留原名。没有书的单集不进简报（但要更新状态）。

## 第二部分：英文深度文章（10–14 篇是上限，不是指标，宁缺毋滥）

核心 outlet（不限于）：The Atlantic、The New Yorker、NYT（Books/Magazine/Opinion/Well）、The Guardian（Long Read/Books）、The Times、WSJ、Washington Post、LRB、Literary Hub、The Spectator、New York Magazine、The Economist（文化书评）、BBC、Wired Ideas、MIT Technology Review、Aeon、Noema、Boston Review、1843、Harper's、The Point、The Paris Review。演讲、播客访谈单集、纪录片配套长文也可入选，注明形式。

方法：WebSearch 按板块定向搜（可加 site:）；WebFetch Aeon RSS https://aeon.co/feed.rss；扫 Joken 镜像页做线索。长文/特稿/深度评论优先，不要短新闻。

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
- 播客：播客名、期数标题、书名（作者），再 2–3 句约 80–120 字：这期讲了什么、书的主要内容或论点、为什么值得注意。
- 文章：原标题（英文附中文译名）、出处+作者，再一段 3–5 句约 150–220 字，含背景、内容（具体的人、事、数字、例子）、看点（与选题的关系，没有就只写阅读价值，不硬掰）。
- 转述必须用自己的话，不大段照抄原文。
- 三个部分都没有新内容时：不写简报、不做音频、不推送，结束。
- 最终回复末尾附阅读页链接 https://danixu0930-glitch.github.io/paper-hush-daily-brief/

## 发布（音频由 GitHub Actions 自动生成）

1. 把简报写成 `briefs/YYYY-MM-DD.md`（日期用美国太平洋时间当天）。格式照 briefs/2026-12-06.md：`# 纸间选题简报 · YYYY-MM-DD`；`## 一、播客新书目` / `## 二、英文深度文章` / `## 三、中文深度内容`；板块用 `###`（名称只能是：阅读与文学、AI 与技术社会、社会与人心、身心与科学随笔、身心与生活随笔）；每条播客用 `### 节目名 · 期数标题` + `**书目：**` 行 + 介绍段；每篇文章用 `#### 标题` + `*出处 · 作者*` 行 + 介绍段 + `[阅读原文](URL)`。
2. 更新 `state/podcast-seen.json` 和 `state/press-articles-seen.json`。
3. `git add -A && git commit -m "YYYY-MM-DD 选题简报"`，再 `git -c push.negotiate=true push origin main`。
4. 推送后仓库里的 GitHub Actions（.github/workflows/audio.yml）会自动：把简报转成朗读稿（tools/md2script.py）→ 用微软神经语音女声「晓晓」合成（tools/edge_synth.py，自带语速检查）→ 更新 feed.xml 与阅读页索引 → 提交并重建 Pages。整个过程约 3–5 分钟，不需要在本会话里合成音频，也不要在本会话里运行 tools/synth.py / tools/qc.py（旧方案，已停用）。
5. 推送后可等 5 分钟，用 `gh api repos/danixu0930-glitch/paper-hush-daily-brief/actions/runs --jq '.workflow_runs[0] | .name+" "+.status+" "+(.conclusion//"")'` 查看「生成朗读音频」是否 success；失败就在最终回复里说明今天只有文字版。
6. 运行结束时的最终回复：简报全文（Markdown），末尾一行写音频是否生成成功，并附阅读页 https://danixu0930-glitch.github.io/paper-hush-daily-brief/ 。

换声音：改 tools/voice.txt（例如 zh-CN-YunxiNeural）并推送，Actions 会重新合成。
