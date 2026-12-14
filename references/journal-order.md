# 按目标句选刊和扩刊

## 先决定读什么

作者素材先行。要求外查时，即使素材够用也要执行。限制联网、只读素材、指定文章或期刊时遵从作者。只做翻译或校对无需启动。研究范围、原文核读及 JCR 条件见[正文检索](find-examples.md)。

用一句话定清 **研究设计、统计单位、正文位置、作者要解决的表达问题**。例如“跨性状 GWAS 的 Results，先交代基因交集，再用两个基因概括共享的性状”。默认以当前段落的主问题选一行。相同疾病写不同结果可换行。跨学科时用相邻方向的 1–2 本补齐首轮空缺，记为偏好，维持一个去重的十刊范围。

- 久坐与心血管研究中，写遗传重叠选 cv-genetics，写行为测量选 behaviour，写随访风险选 cardiology。写多来源基因证据如何汇合选 omics。
- 糖尿病人群的心血管结局选 cardiometabolic，遗传易感性选 dm-genetics，胰岛功能选 metabolism。试验的疗效和不良事件选 trial，将适宜的专科刊前置。
- 顺序的依据依次是研究设计与证据类型、疾病或表型、目标读者。优先同研究类型、同章节的原始研究。表格是编辑建议，未按 JIF 或分区排列。表外领域沿用分轮原则，自拟有依据的专科清单，不强行套用。

## 逐轮检索顺序

每格从左到右优先。下表使用 PubMed 刊名缩写，各刊全名、ISSN、NLM ID、别名和适合精读的句子见[期刊目录](journals.json)。

| 目标与代号 | 首轮 1–5 | 增补 6–8 | 再增补 9–10 |
|---|---|---|---|
| 心血管遗传学 `cv-genetics` | Nat Genet → Nat Commun → Eur Heart J → Circulation → Nat Hum Behav | Circ Genom Precis Med → Am J Hum Genet → Nat Cardiovasc Res | Cardiovasc Res → Nature |
| 心血管临床 `cardiology` | Eur Heart J → Circulation → J Am Coll Cardiol → JAMA Cardiol → Eur J Prev Cardiol | N Engl J Med → Lancet → JAMA | Eur J Heart Fail → J Am Heart Assoc |
| 心血管机制 `vascular` | Circ Res → Cardiovasc Res → Nat Cardiovasc Res → Circulation → Arterioscler Thromb Vasc Biol | Eur Heart J → Nat Commun → J Clin Invest | Sci Transl Med → Nature |
| 糖尿病临床 `diabetes` | Diabetes Care → Lancet Diabetes Endocrinol → Diabetologia → Diabetes → Diabetes Obes Metab | J Clin Endocrinol Metab → Cardiovasc Diabetol → Nat Med | JAMA → BMJ |
| 糖尿病遗传学 `dm-genetics` | Nat Genet → Diabetes → Diabetologia → Nat Commun → Nat Metab | Am J Hum Genet → Diabetes Care → Cell Metab | Nat Med → Nature |
| 糖尿病与心血管 `cardiometabolic` | Diabetes Care → Eur Heart J → Circulation → Lancet Diabetes Endocrinol → Cardiovasc Diabetol | J Am Coll Cardiol → Diabetologia → Nat Med | JAMA Cardiol → Eur J Prev Cardiol |
| 肥胖与代谢机制 `metabolism` | Nat Metab → Cell Metab → Diabetes → Nat Med → Diabetologia | Nat Commun → J Clin Invest → Lancet Diabetes Endocrinol | Cell Rep Med → Nature |
| 行为与体力活动 `behaviour` | Nat Hum Behav → Br J Sports Med → Eur J Prev Cardiol → Nat Commun → Lancet Public Health | Int J Epidemiol → BMC Med → Nat Genet | Eur Heart J → JAMA Netw Open |
| 人类遗传学 `genomics` | Nat Genet → Nat Commun → Am J Hum Genet → Nature → Nat Med | Cell Genom → Genome Med → Genome Biol | Nat Hum Behav → Nat Metab |
| 多组学与基因优选 `omics` | Nat Genet → Nat Commun → Nat Med → Genome Med → Cell Genom | Genome Biol → Nat Biotechnol → Cell Metab | Sci Transl Med → Nature |
| 人群与流行病学 `population` | Int J Epidemiol → BMJ → Lancet Public Health → JAMA Intern Med → BMC Med | Am J Epidemiol → PLoS Med → JAMA Netw Open | Nat Hum Behav → EClinicalMedicine |
| 临床干预与试验 `trial` | N Engl J Med → Lancet → JAMA → BMJ → Nat Med | Eur Heart J → Circulation → Lancet Diabetes Endocrinol | Diabetes Care → Ann Intern Med |

## 什么时候继续

1. **范围**　作者“只查”的清单为上限。“优先”刊按给定顺序前置，随后用本行补齐十刊。期刊别名合并。重名或表外刊先核 NLM，手工排入，不自行换刊。特定文献、跨十刊要求按原范围手工执行。严格 JIF、Q1、年份和开放获取条件应另行逐项核实。
2. **默认首轮查 5 刊**。可用 --start 3 把首轮分成前三刊和后两刊。即使够篇数，也要完成五刊，作者限定更小范围时遵守上限。用公开主题词和方法名限定候选，再在相关正文中找目标句的语法功能。每刊查过才记录，零命中也计入实查刊数。首轮空缺先核刊名、同义词和可读版本，再查第 6–8 刊和第 9–10 刊。只补当前缺口。没有实际查过的期刊不计。
3. **每轮看三件事**。默认核读 10 篇不同论文的相关正文，每个目标句分别选 5–10 条，整批外查至少 5 条不同短引。任一句低于 5 条就继续补查。达到期刊上限时按[逐句对照](sentence-coverage.md)区分有 3–4 条和仍缺 3 条的情况。已达标即停。到上限仍缺时报告哪一步不足，切勿拿摘要、重复论文或离题范文凑数。读了十篇却没找到合适结尾，可以换刊补结尾，不要重复做已经完成的开头。
4. **向作者简报**　说明实查期刊、相关正文和采用范句各多少，必要时说清扩刊原因。自带素材与外查分开。只改一句优先展示最有帮助的 3–5 处，其他来源简列。作者只要净稿时省略教学。

## 从刊名到正文

先查一刊或合并当轮新增刊，分别核对各刊结果。可把以下公开主题示例与本轮期刊筛选式用 AND 相连。按问题替换检索词。

- 心血管遗传学用 `(cardiovascular OR coronary OR vascular) AND (GWAS OR "genome-wide association") AND ("gene mapping" OR colocalisation OR colocalization OR pleiotropy)`。若摘要不含方法关键词，删去最后一组并在结果正文定位。
- 糖尿病临床用 `("type 2 diabetes" OR T2D) AND (cohort OR prospective) AND (incidence OR mortality OR "cardiovascular events")`。若作者只要糖尿病患者中的心血管事件，打开正文逐篇确认研究人群和终点。

先选证据对应的段落，再考虑原文是否简练。参看[两组已核读的例子](journal-examples.md)。

## 怎样借一句话

先核前后句。前一句是否给了分母，后一句有没有限定亚组、调整模型、方向或独立验证？用同章节、同统计单位、同证据强度的原句优先。每个要解决的问题选一句最贴切的，第二句要能提供不同写法。标星只给最直接可迁移的一处。给作者原句短引与正文位置、可借词组、不能沿用的含义、放进本稿的新句。最后通读整段，去掉重复主语和方法说明，逐项核对数字、限定与引文。

| 目标 | 正文里找什么 | 如何迁移 |
|---|---|---|
| 报并集或交集 | at least one、both、also、in the same | 比较方法数、分母与匹配单位。两法都指向同一基因，还要看是否同一性状对。 |
| 介绍代表性结果 | specifically、including、of these | 用一句总述界定范围，再列基因与各自性状。若没有排名证据，不用 most frequently。 |
| 写随访与事件 | over、during、median follow-up、among | 先确定起点、时间窗和风险集。中位时长不能改为固定观察期。 |
| 结果段收尾 | together、these findings、suggesting | 读结果小节的整段结尾。可借并列或归纳结构，避免把关联提升为已证实机制或预防效果。 |

自拟示例。前一句已经交代了基因与性状，若核实同一性状对下两法一致，可写 “Both approaches implicated the same two genes in this trait pair.” 若作者只证实两组基因名单有交集，应改为 “Two genes were common to both sets.” 借鉴的是范围和逻辑，写作范文不能给本研究的结论背书。

## 可选本地助手

宿主负责实际查找、打开论文、理解上下文。脚本只在本地整理顺序和核对记录，不发请求。无需作者填表，没有脚本也可按上表执行。

```sh
python3 scripts/journal_plan.py
python3 scripts/journal_plan.py cv-genetics --prefer EHJ
python3 scripts/journal_plan.py diabetes --start 5
python3 scripts/journal_plan.py cardiology --only Circulation --only "European Heart Journal"
python3 scripts/journal_plan.py diabetes --review examples/journal-review.json --target 2
```

- 把 `pubmed_filter` 与公开主题词用 AND 连接。仅在文内精读阶段搜索篇章用词，以免漏掉 PubMed 标题摘要未出现的写法。
- [虚构的分轮记录](../examples/journal-review.json)沿用[正文定位](find-examples.md)的 section、tasks、papers、already_read 和 selected。searched 列出实际查过的前若干刊，含空结果。每轮沿用相同参数。论文须有 checked 和 in_scope 两项为 true，分别表示已核正文、符合作者的研究和硬性筛选范围。手工核实后才填写。脚本不验证外部事实。每篇选择一条 6–18 词连续短引，写清 use 和 limit。可用 also 记录同一例句对其他目标句的具体借法，另用 supplied 记录自带素材。
- `--target` 指核读篇数，`--minimum` 指外查短引总下限，默认取 5 与目标篇数的较小值。read_supplied 提示自带素材仍有未读项，search 只返回下一批增量筛选式，complete 表示记录达到最低条件，report_gap 提示范围已尽。只在已查的范围内统计。
- 更新目录时按 [NLM 说明](https://www.nlm.nih.gov/bsd/serfile_addedinfo.html)核对 J_Entrez.txt 中的 NlmId、MedAbbr、ISSN 与刊名，按 [PubMed 检索说明](https://pubmed.ncbi.nlm.nih.gov/help/#searching-by-journal)核实筛选式。遇更名、同名或停刊时查原刊与继任刊关系。更新 JSON、顺序表和测试后再使用。
