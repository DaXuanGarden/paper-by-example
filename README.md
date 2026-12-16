# Paper by Example · 跟着范文学写作

**读几句好论文，学会下一句怎么写。** 贴上范文和草稿。先找出读者容易误解的地方，再借范文调整论证顺序、打磨语言。默认在对话中讲清最值得改的一两处，给一版净稿。

An academic writing skill for close reading and revision. Compare published examples, see how wording changes a claim, and draft from your own evidence. The lesson and the revision stay in the conversation by default.

[两篇范文合写 Results](references/results.md) · [审阅与重组](references/editing.md) · [看对话示例](references/dialogue.md) · [逐句精读](references/example.md) · [多角度构思](references/variants.md) · [指定期刊检索](references/find-examples.md) · [12 个方向的选刊顺序](references/journal-order.md)

> $paper-by-example 帮我审阅这段 Results，改进逻辑，再润色。保留首句。指出最容易误读的一处，借一句范文说明改法，最后给一版英文。

**也可以只做一步。** “只审阅”会给出具体位置、依据和改法。“只改逻辑”会说明哪些句子要调换、合并或保留。“只润色”会保留观点、事实和顺序。只要成稿可以直接说“只给净稿”。

**需要借鉴范文时**，逐句读完自带素材，每个待写句分别比较 5–10 条范句，以至少 3 条适用写法为目标。看[逐句对照与不足时的处理](references/sentence-coverage.md)。

## 看一次改写

下面的例句和数据均为自拟。

**作者**　范文写的是 “Of these, nine were associated with more than one trait.” 我上句同时提到 80 个位点和 36 个基因，其中 12 个基因在至少三种组织有显著关联。这句话怎么借？

**助手**　最值得借的是 **Of …,** 先圈定分母。这里的 *these* 可能指位点，也可能指基因，写出 *of the 36 genes* 就清楚了。还有一个容易忽略的地方，范文里的 *more than* 不能直接接 *three*，那样会漏掉恰好三种组织的基因。

> Of the 36 genes, 12 showed significant associations in at least three tissues.

想换个角度，可以继续说“把跨组织这个发现放在前面，给两种开头”。说“用第二种，只要净稿”就只返回选定的正文。

## 两篇范文各借一句，怎样写出例外

> $paper-by-example 逐句读这两篇范文，用 ★ 标出最值得借的写法。保留第一句，讲清第二段中哪几项结果仍然显著，哪些例外必须保留。最后给两段英文，不另写补充结果。

一篇写 *consistent estimates*，另一篇用 *In contrast* 引出例外。假如上句同时讲了方向和显著性，读者可能猜不出究竟哪一项例外。下面是[回放题 K](examples/results-replay.md)的一次实际回答节选，题中数据和范句均为自拟。

> Plasma iron was the sole exception to directional agreement, and the interval for its Model B estimate included zero.

*to directional agreement* 点明例外所在。作者只给了区间，句中也保留 *interval*。再看[敏感性分析的逐句示范](references/results.md)，了解怎样在换分母时合并句子。

## 到哪几本期刊学写法

同一篇心血管论文，写跨性状遗传重叠时先查 Nature Genetics、Nature Communications 和 European Heart Journal。写随访终点时先查 European Heart Journal、Circulation 和 JACC。糖尿病并发症的临床结果从 Diabetes Care、The Lancet Diabetes & Endocrinology 和 Diabetologia 起步。

> $paper-by-example 帮我写糖尿病患者的心血管结局。先查 5 刊，缺合适的随访时间和事件数写法时扩到 8 刊、10 刊。先讲最值得学的两句，再给净稿。

作者可以指定“只查”或“优先查”。助手按缺口逐轮查找，分开报告期刊数、核读正文数和采用的范句数。实际检索由宿主的联网工具完成，无法核对原文时会说明。选刊顺序按写作任务拟定，分区与影响因子需另行查证。

## 安装到 Codex

新安装可直接运行以下命令。已有同名目录时先比较版本并保留自己的改动。

```sh
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest" && test ! -e "$dest/paper-by-example" && git clone https://github.com/DaXuanGarden/paper-by-example.git "$dest/paper-by-example"
```

也可以把仓库完整复制到支持 Agent Skills 的客户端，保留目录名 `paper-by-example`。在新对话中调用。

> $paper-by-example 先读这些范文，挑最适合我第二段的两句。告诉我各借哪几个词，哪一处不能直接套用。比较两个收尾，最后给一版完整英文段落。

| 想练什么 | 可以这样说 |
|---|---|
| 逐字推敲 | 逐句读 A1 到 A5，找出改变证据强度的词。暂时不用改我的稿子。 |
| 头脑风暴 | 这个结果分别以人数、时间和结局开头，推荐一版，讲清取舍。 |
| 组合范句 | 第一句借 A2 的分母，第二句借 A5 的转折，保留我原来的统计量。 |
| 找新的写法 | 查指定期刊的十篇原始研究正文，找出怎样用一句话交代两个方法的交集，给出处。 |
| 多版合稿 | 用 V01 的开头和 V03 的收尾，核对分母，只交一版正文。 |

## 使用边界

- 默认在对话中完成。只有明确要求文件时才生成相应文件。不会把历次交付格式当成固定偏好。
- 先用作者提供的素材。外查依赖客户端可用的检索工具，仅用公开关键词，不向检索服务发送私人草稿。无法核读的正文不计入核读篇数。
- 写法可以迁移，研究数字、适用范围、因果结论和引用须各自有依据。自拟例句与原文分开。保留统计限定，不用同义替换掩盖证据差异。
- 日常写作不需要 Python、额外密钥或手填 JSON。若把此目录作为 Git 仓库，请把研究数据和未发表稿件放在仓库外。

## 可选的本地检查

要比较两版的审稿质量，可用[编辑回放题](examples/editing-replay.md)做同题盲评。对比审阅是否准确、重排是否解决问题，以及净稿是否保留事实和原意。

在技能目录内用 Python 3.9 或以上版本运行。示例均为虚构数据，脚本只读本地文件，不访问网络。

```sh
python3 scripts/check_variants.py examples/two.json
python3 scripts/check_variants.py examples/transfer.json
python3 scripts/check_variants.py examples/results.json
python3 scripts/find_passages.py examples/passages.json
python3 scripts/journal_plan.py cv-genetics
python3 scripts/journal_plan.py diabetes --review examples/journal-review.json --target 2
python3 -B -m unittest discover -s scripts
```

- [两版示例](examples/two.json)检查编号、固定首句、必留短语和重复段落。见[多版构思](references/variants.md)。
- [借鉴示例](examples/transfer.json)使用可选的 `models` 和 `uses` 对照来源、原文短语、改稿落点和借法。`anchors` 可约束数字与单位等连续短语。见[从范句到选句](references/transfer.md)。
- [结果段示例](examples/results.json)的可选 `same_sentence` 字段给每组命名，列出至少两个不同的原样短语，要求同组短语在每版的同一句内出现。例如 `["initial model", "12 of the 30 outcomes"]`。没有这种硬性要求时省略此字段。脚本按常见句末标点和空段切分，特殊缩写可能误分。同句内的错配、否定及逻辑关系仍需人工核对。
- [段落定位示例](examples/passages.json)演示在已取得的本地正文中定位候选段落、核对摘录和识别重复记录。见[选刊与原文核读](references/find-examples.md)。

[分轮示例](examples/journal-review.json)已查前三刊、核读一篇，下一步会给出第 4、5 刊和 PubMed 筛选式。单句材料不足会独立显示。

检查通过仅说明指定的文本条件符合要求。段落是否自然、来源是否可靠、研究设计是否支持某项主张，仍需对照原文和研究数据判断。
