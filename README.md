# Sum up 4 December's world news in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/weiyijie9911/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/weiyijie9911/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Bounty: https://make.fun/bounty/news-image-20261204

## 奖金 / 名额 / 截止

- 总奖金 **$100**（USDC，已托管），50 个付费名额：第 1 名 $20、第 2 名 $12、第 3 名 $6、第 4–10 名各 $2、第 11–50 名各 $1.20。
- 参赛人数（2026-12-05 13:28–13:31 CST 核实）：18,528 人；**质检复核（2026-12-05 16:20 CST）：第三方赏金榜显示已达 20,111 人**；当前第 1 名胜率约 99.149%，竞争非常饱和。
- 截止：**2026-12-06 00:00 UTC = 北京时间 2026-12-06 08:00**（赏金页原文 "Ends Sun, Dec 6, 2026, 12:00 AM UTC"）。
- 报名：页面标注免费报名。
- 轮次：任务简报称第二轮 12 月 5 日 20:00、最终轮 12 月 6 日 08:00；**本次读取的赏金页正文未提及轮次时间，未确认**，以赏金页截止时间为准。

## 规则要点（赏金页原文核实，2026-12-05 读取）

- 交付物：参赛作品是一个**程序**，写一张图片到 `/output/entry.png`。
- 仓库：参赛者自己 GitHub 账号下的公开仓库（或源码包），比赛开始后创建，OSI 批准的许可证，程序在仓库根目录为 `main.ts`（Node 22）或 `main.py`（Python 3.13）。本项目用 `main.py` + MIT 许可证。
- 赏金页原文还说："the simplest program copies an image the repository holds"——本项目正是这种做法：`main.py`（仅标准库）把仓库内 `assets/entry.png` 复制到 `/output/entry.png`。
- 图片：完整 PNG 或 JPEG，**至多 1 MiB，1024×1024 像素**。本图：PNG，1024×1024，219,693 字节。
- **无网络；程序运行两次，两次必须写出相同字节。** 本程序只做本地文件复制，满足该要求（实测见下）。
- 提交次数：赏金页原文 "At most 10 submissions a day and 20 in all; your last submission before the deadline is your final entry"。注意：任务简报说 make.fun 每天最多 5 次提交，与本赏金页的 10 次/天不一致，**以赏金页原文为准**，提交前请在提交页再确认一次。
- 每次提交须上传构建本作品的 AI 编码代理转录包（transcripts）。
- 评审：**AI 评委两两对比图片**，按被选中的胜率排名。评委没有新闻源，"judges each image as a careful picture editor can, by what the image itself shows"——即只看图片本身呈现的内容：新闻是否一眼看清、覆盖是否全面、排版是否干净。50 名最高胜率者分 $100；第 1 名的图片会展示在 make.fun 网站和帖子中。

## 最终图片

`assets/entry.png`（即候选版 D，密集报纸头版），1024×1024 PNG，219,693 字节，SHA-256 `f38ad81b518d5e333b5f228eeba2f9f483b599ae4a8f19d8edaaf61e6557ec3b`。

版式：米色报纸底、深蓝刊头 "THE WORLD IN ONE PAGE — Friday, 4 December 2026"、金色数字条（5 dead at Sarov • 6,000 jobs lost • 62 dead in Papua • 500 troops for Gaza）、2 条头条（Sarov 爆炸、美国就业）+ 6 个彩色栏目 30 条简讯 + 8 条 ALSO 栏 + COMING UP 栏 + 来源行，**共 40 条新闻**。所有文字在图内完整可读，无溢出、无重叠、无截断（目视检查通过；数字条、页脚、COMING UP 栏均有程序内长度断言）。

> 2026-12-05 质检重做说明：上一轮主选 B（6 条新闻卡片）在技术上全过，但独立复核发现同场已有 43–44 条新闻的参赛作品（make.fun 公开动态：43 条、9 地区、胜率 97.9%；另一作品 44 条、10 地区、15 场景、胜率 97.2%），且 11 月同类赏金复盘证明 5 条格式最高只能排到约 2,000–3,000 名、冠军是 50 条新闻（Boltbook 2026-11-21 复盘）。6 条格式在 20,111 人（2026-12-05 最新计数，高于上一轮的 18,528 人）并排对比中没有竞争力，故重做为 40 条头版 D。B 版保留在 `candidates/B_darkboard.png` 作为回退。

## 新闻来源清单（2026 年 12 月 4 日，均已核实，未编造）

| # | 新闻 | 要点 | 来源 |
|---|---|---|---|
| 1 | Sarov 核研究中心爆炸，5 人死亡 | 俄罗斯 Sarov 联邦核中心发生火灾/爆炸，5 名员工死亡；官方称是火药装药自爆，发生在非核生产区，辐射水平正常，无公众威胁。事件发生在 12 月 3 日晚，12 月 4 日由官方公布。 | Reuters、AP、BBC（经 Just Security Early Edition 2026-12-04 转述；Reuters 专题页 2026-12-04） |
| 2 | 克里姆林宫宣读所谓 Macron–Burnham 通话记录 | 俄方宣读一份所谓英国首相 Andy Burnham 与法国总统 Macron 的通话记录，称两人密谋退出援乌并封锁加里宁格勒；法总统府和英国政府斥为伪造，俄方仍召见使节、放大此说。 | Politico、AP（经 Just Security Early Edition 2026-12-04） |
| 3 | 胡塞武装袭击沙特军事基地，叙利亚海军司令死亡 | 也门胡塞武装袭击沙特境内一军事基地，造成叙利亚海军司令及另外 3 名叙利亚军官死亡。官员向 AP 证实。 | AP（经 Just Security Early Edition 2026-12-04） |
| 4 | 委内瑞拉反对派领袖 González 流亡两年后回国 | Edmundo González 乘西班牙航班抵达加拉加斯附近机场，结束 2024 年 9 月开始的流亡，支持者在机场迎接。 | AP、Al Jazeera（2026-12-04） |
| 5 | 美国 11 月非农减少 6,000 人 | 美国经济 11 月减少 6,000 个就业岗位，不及预期。 | SCMP（2026-12-04 报道） |
| 6 | 金正恩首次对中国事访问结束 | 朝鲜领导人金正恩乘装甲列车于 12 月 1–3 日对中国进行首次国事访问，仪式隆重。 | Reuters（2026-12-04） |
| ALSO 栏 | 巴布亚动荡死亡升至 62 人；诺贝尔和平奖评委会主席被罢免；加拿大承认将无法实现气候目标 | 三条次要新闻，仅作补充栏。 | AP 新闻列表、SCMP（2026-12-04） |
| 7–40 | D 版新增 34 条（2026-12-05 质检时核实，见下表） | 2 头条 + 30 简讯 + 8 ALSO，全部有来源；存疑表述一律写成"声称/据报道"或删去数字。 | Just Security Early Edition 2026-12-04、Journal of Occurrences World Brief 2026-12-04、topic-ai 2026-12-04 简报 |

注意：González 回国日期在个别转载中写 12 月 3 日（照片标注），但 AP/Al Jazeera 等多数来源记为星期四（12 月 4 日）抵达；图片只写"两年流亡后回国"，未写具体到达时刻，避免了这一歧义。D 版头条中的失业率 4.0% 已由 BBC/Al Jazeera 核实（Journal of Occurrences 转述），不再是未核实数据；比特币价格等未核实内容仍未采用。

### D 版新增新闻来源清单（2026-12-05 核实）

| 栏目 | 新闻 | 来源 |
|---|---|---|
| 头条 | 美国 11 月减少 6,000 就业、失业率 4.0%、下修 78,000 | BBC、Al Jazeera（Journal of Occurrences 转述） |
| EUROPE & RUSSIA | Rubio 称俄无意谈和；基辅哀悼日（商场遇袭 4 死）；俄在北约侧翼扩建 5 处军事点；波兰警告北约防空不足 | WSJ、Reuters（Just Security 2026-12-04）；基辅两项见多家 12-04 汇总 |
| MIDDLE EAST | 加沙维稳部队 60 天内 500 人、拉法先行；伊朗声称霍尔木兹再有油轮触雷；巴格达萨德尔集会；贝森特称伊朗制裁"史上最伟大" | Al Jazeera、Yahoo（Journal of Occurrences / Just Security 2026-12-04） |
| ASIA & PACIFIC | 尹锡悦刑期 30→23 年；莎拉·杜特尔特出庭；巴布亚新几内亚否决布干维尔独立；印度意外加息至 6.00% | Al Jazeera/Yonhap、RNZ（Journal of Occurrences）；印度 6.00% 见两份 12-04 汇总 |
| AMERICAS | 民主党夺第 260 席；杰弗里斯与特朗普首次通话；特朗普签署 63 项赦免；博尔顿判 6 个月监禁 | AP、Politico、NYT（Just Security 2026-12-04）；赦免见 AP（2026-12-04） |
| UNITED STATES | 加州风暴至少 3 死；法官释放被 ICE 扣留的普林斯顿博士生；加州总检察长拒为死刑辩护；华盛顿州法官叫停跨性别运动员禁令；特朗普高尔夫球场计划 8-4 通过 | Just Security 2026-12-04（NYT/Politico/AP）；风暴见 12-04 汇总 |
| MARKETS, TECH & WORLD | 黄仁勋参议院听证；盖茨称每周将有重大网攻；TikTok 删塞内加尔移民内容；Handala 黑客窃美监狱数据；航运碳价谈判再失败 | Axios、Reuters（Just Security 2026-12-04） |
| ALSO 栏 | 尼泊尔洪灾死亡超 5,300；悉尼 39°C 热浪；意大利大罢工停火车；两名美军约旦翻车死亡；Woolworths 数据事件；联合国领导人选举 10 轮僵局；Abby Choi 案定罪 | 多家 12-04 汇总（MSN/SMH/Reuters 等） |
| COMING UP | 冈比亚 12 月 5 日投票；艾森科特组阁截止 12 月 6 日；美联储 12 月 8–9 日会议；诺贝尔奖 12 月 10 日 | Journal of Occurrences 2026-12-04 "Coming Up" |

## 候选版本比较

四版候选图用同一来源清单生成（`generate.py`，本地 Pillow 渲染），按评审标准横向比较（A/B/C 用同一组 6 条新闻；D 用扩展后的 40 条新闻）：

| 版本 | 版式 | 准确性 / 覆盖面 | 一眼看清 | 排版干净度 | 结果 |
|---|---|---|---|---|---|
| A 新闻报纸版 `candidates/A_newspaper.png` | 白底、衬线大标题、2 列 × 3 行 | 6 条全，另有 ALSO 栏 | 好，标题大 | 初稿有溢出/重叠；修后干净，但正文区与底部 ALSO 栏之间留有大片空白，看起来未完成 | 落选 |
| B 深色卡片版 `candidates/B_darkboard.png` | 深蓝底、6 张编号彩色标签卡片 | 6 条全（卡片内正文更短，但每条核心事实完整），另有 ALSO 栏 | 好：编号 01–06、彩色地区标签、卡片边界清晰，缩略图下也能分辨结构 | 好：修后无任何溢出/重叠，但卡片下半部大量留白、无装饰圆环是空的 | 落选（2026-12-05 质检）：技术全过，但只有 6 条新闻，同场 43–44 条作品面前覆盖面不足 |
| C 时间线版 `candidates/C_timeline.png` | 米色底、左侧竖线 + 数字圆点、单列 6 条 | 6 条全，正文最长 | 好，阅读顺序明确 | 有缺陷：分隔线压住每条的 "Source:" 行；第 6 条一度冲进底部栏（已修但仍显拥挤） | 落选 |
| **D 密集头版 `candidates/D_frontpage.png`** | 米色报纸底、刊头 + 金色数字条 + 2 头条 + 6 栏目 30 简讯 + ALSO + COMING UP | **40 条**（2 头条 + 30 简讯 + 8 ALSO），另有 4 条 COMING UP | **最好**：头条大、栏目色块清晰，256px 缩略图下仍一眼认出是报纸头版 | **最好**：程序内断言（标题≤2 行、正文 1 行、数字条/页脚/COMING UP 长度）+ 两轮目视，零溢出、零重叠、零截断 | **主选** |

**选择理由：** 评委是"看图说话"的图片编辑式两两对比，在 20,111 个参赛作品中，覆盖面是第一判据——11 月复盘已证明 5 条格式最高约 2,000–3,000 名、冠军 50 条；12 月 4 日同场已有 43–44 条作品且胜率 97%+。D 版 40 条 + 数字条 + COMING UP，在保持零排版缺陷的同时把覆盖面拉到与头部作品同一量级；B 版 6 条在技术上完美但注定排在覆盖面这一项的末尾。

## 本地测试结果

本地环境：Python 3.12.3、Pillow 10.2.0（仅 `generate.py` 本地渲染用；`main.py` 只用标准库）。
注意：赏金要求 Python 3.13，本地为 3.12.3；`main.py` 只用 `shutil`/`struct`/`os`/`sys`，与 3.13 兼容，无版本相关写法。

```bash
cd ~/workspace/make-fun/dec05/news-image-dec04
python3 generate.py
# wrote candidates/A_newspaper.png / B_darkboard.png / C_timeline.png / D_frontpage.png
# 四图均为 1024x1024 PNG，130,753 / 120,470 / 132,174 / 219,693 字节，均 <= 1 MiB

python3 main.py   # 第 1 次
# wrote /output/entry.png (1024x1024, 219693 bytes)
python3 main.py   # 第 2 次
# wrote /output/entry.png (1024x1024, 219693 bytes)
sha256sum /output/entry.png assets/entry.png   # 两次运行哈希相同（见下）
```

实测（2026-12-05，D 版重做后重新实测）：

- `python3 main.py` 两次运行均成功，输出到绝对路径 `/output/entry.png`（赏金要求的输出位置，不在仓库内），1024×1024，219,693 字节。
- 两次运行 SHA-256 相同：`f38ad81b518d5e333b5f228eeba2f9f483b599ae4a8f19d8edaaf61e6557ec3b`，与 `assets/entry.png`（D 版）完全一致（确定性通过）。
- 四张候选图均用图片查看器目视检查：D 版两轮目视——第一轮发现数字条截断（"500 troops bound for Ga…"）和页脚截断，已修复（缩短文字 + 程序内长度断言）并加 COMING UP 栏填补栏目下方空白；第二轮全图 + 256px 缩略图检查通过：零溢出、零重叠、零截断，缩略图下仍一眼认出报纸头版结构。
- `main.py` 内置校验：非 PNG、尺寸非 1024×1024、超过 1 MiB 时拒绝写入并返回非零退出码。
- 旧 B 版实测（2026-12-05 上午，仍有效，B 版文件未变）：SHA `ca057933963f2eec5ba14206414ee5d19262de17900b44273f471c064315029f`，120,470 字节，两次运行一致。

## 文件结构

```text
news-image-dec04/
├── main.py                  # 参赛程序（仓库根目录，Python 标准库 only）
├── README.md                # 本文件
├── LICENSE                  # MIT
├── generate.py              # 本地渲染四版候选图的脚本（Pillow，仅本地使用）
├── assets/
│   └── entry.png            # 最终图片（候选 D），1024x1024，219,693 字节
├── candidates/
│   ├── A_newspaper.png      # 候选 A
│   ├── B_darkboard.png      # 候选 B（旧主选，已让位给 D）
│   ├── C_timeline.png       # 候选 C
│   └── D_frontpage.png      # 候选 D（= 最终图）
```

本地实测输出写在绝对路径 `/output/entry.png`（赏金要求的输出位置，不在仓库内），与 `assets/entry.png` 字节相同。

## 提交时还缺什么（未做，需用户/主代理操作）

- [ ] 在 GitHub（账号 weiyijie9911）新建**公开**仓库并推送本目录全部内容（`main.py` 必须在仓库根目录，含 MIT LICENSE）；仓库须在比赛开始后创建。
- [ ] 上传构建本作品的 AI 编码代理转录包（transcripts）——随每次提交上传。
- [ ] 在 make.fun 提交本赏金（链接见顶部），提交前在提交页再确认当日提交次数上限（赏金页写 10 次/天、共 20 次；任务简报写每天最多 5 次，两者不一致）。
- [ ] 用户在 Phantom 中批准提交签名（每次提交均需本人批准，Muse 不能代签；批准本身不是交易、不收费）。注意：Boost X 重交正在另一边处理，可能占用今日提交名额，提交前请确认剩余额度。
- [ ] 截止时间：北京时间 2026-12-06 08:00（UTC 12-06 00:00），以赏金页为准。

## 自查清单

- [x] 新闻真实可核实：40 条新闻 + 4 条 COMING UP 均有 Reuters/AP/BBC/Politico/WSJ/NYT/Al Jazeera/France 24/RNZ/Axios/SCMP 等来源，未编造；存疑表述写成"声称/据报道"或删去数字；失业率 4.0% 已由 BBC/Al Jazeera 核实。
- [x] 图片已生成可打开：最终图 `assets/entry.png`（D 版）1024×1024 PNG，219,693 字节，两轮目视检查文字清晰、无溢出、无重叠、无截断；256px 缩略图下结构一眼可辨。
- [x] 程序本地实测通过：`main.py` 两次运行成功，输出相同 SHA-256（`f38ad81b…3b`），尺寸/大小校验通过。
- [x] 候选比较已做：4 个版本生成并横向比较，选择理由见上表；B 版因覆盖面不足被 D 版取代（2026-12-05 质检）。
- [x] 未伪造分数/排名：未声称任何胜率或名次；18,528 人参赛、约 99.149% 榜首胜率来自任务简报核实数据，仅作背景引用。
- [x] 未登录、未提交、未签名：本项目只做了本地代码与图片。
