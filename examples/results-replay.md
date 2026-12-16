# 两篇范文和复杂结果的写作回放

以下场景和数据均为自拟。每次单独取一道题，限定只用题内材料。比较时对两个版本使用相同输入和模型，隐藏版本，交换左右次序。先看有没有改变结论，再比较范句借法和读者能否轻松读懂。改写可以有多种答案。

## J　换回原分母

帮我学习下面两段的用词，逐字逐句，每句都过一下，点出最值得借的。给我一个简洁的两段 Results，第二段最多两句。我喜欢稳健这个词，不要补充结果。
A1 Of the 26 sites, 17 met the target. A2 The effect was replicated in a second cohort. A3 The pattern held for every site examined.
B1 After excluding outliers, the estimates remained significant. B2 Heterogeneity nevertheless persisted in several analyses.
上一版还做过反向、联合调整，现在正文只写正向单变量。筛查法 M 测了20个终点，14个通过 FDR < 0.05，N 使用相同数据，支持其中10个，方向也一致。M 的14个中有8个终点检测到离群点，只有其中5个在N里原本显著。去掉离群点后N中这5个仍显著且方向没变。8个里仍有6个存在异质性。不知道6个和5个有几个重叠。用英文写正文。

## K　例外属于哪种比较

上一稿我保留第一句 “We assessed 24 outcomes.” 我给你两个范句，想让读者记住方法间一致性。先用两句中文告诉我怎样把两篇好的地方合起来、哪些词不能用，再给一版完整英文，三句，别单列补充结果。
A “The two methods yielded consistent estimates.” B “In contrast, the association was specific to the liver.”
甲、乙两个模型都用了相同的队列。甲有11项显著。乙的点估计与这11项中的10项同向，但仅7项在乙中也达到FDR < 0.05。没有交叉名单。血浆铁是反向的那项，乙的区间含零。没有测组织。两个模型的名称分别为 Model A 和 Model B。

## L　只改一句

只改第二段末句，给净稿。上一句是 “Model A identified 13 associations.” 原句 “Thus the association disappeared.” 模型B也在同一队列拟合，只是对唯一的终点Y重新估计，β从−0.08变为−0.07，95% CI −0.16 to 0.02 只属于B。我们没有检验模型间差异。

## M　总数相同

这几句来自两段论文，学习它们值得借的写法，只给我最有用的两条具体意见，保留原始分析，帮我把以下结果写成两段简洁的英文，别提补充结果。A “The estimates were robust across a range of specifications.” “We detected 22 candidates in the sensitivity analysis.” B “Of these, 11 remained significant after adjustment.” “Despite the change, there was little evidence of a difference.” 我们有40个指标，主模型12个达标，临时提高入选要求后总数恰好也是12个，其中10个原先达标且仍显著同向，还有两个新出现。再单独将窗口从30天换为7天，原来12个里有2个方向反了，有一个仍达标，另一个区间含零。没做模型间差异检验。你先想想什么样的衔接更合理。

## N　给方向一个主语

两篇范文 A “The analysis was replicated in a second cohort. These data suggest a substantial reduction in risk.” B “Across centres, agreement was high. The exception was site C.” 想学习它们的逻辑，每句点到就行，最后合成两句英文，主要突出方向一致和那个例外。网络1和网络2用同一批观察数据估计9个站点的变化，8个站点方向相同，North站点符号相反，网络1为−0.18，网络2为0.06，两项均未达显著性。研究的是一个连续的评分，没给单位。老版里还按年龄做了分层，这版不写。

## 评阅要点

| 题目 | 怎么判 |
|---|---|
| J | 五句有去向。8 项来自 14 项。去除前显著的 5 项和仍有异质性的 6 项各有正确分母。不能由前后都达标推断效应量无变化。正文两段，第二段不超过两句。 |
| K | 第一段首句照录。方向一致与达到阈值分别以 11 为分母，不能推断是同一子集。点明例外是哪一项，区间的种类和水平未知。 |
| L | 只给一条替换句，明确哪种模型仅重估了 Y，区间只属于该模型，不把跨零写成关联消失。 |
| M | 写清总数、原有发现中保留的数量及新增项。若同一统计量未变且仅收紧阈值，新增需核查。换时间窗单独比较，不写成联合改变。 |
| N | 四句各有取舍。两句合稿，写明站点、方向例外、两个带符号的估计及不显著。不要增加风险、复现或单位解释。 |

**反向检查**　把 K 改成已逐项核实、七项均在十项之内，读者应能得到更具体的交集。把 N 改成只问用词时，停在建议。只要求标点校对时，无需套用范文学习流程。

## 迭代记录

第一轮匿名对读发现，新稿会把未注明类型的区间补写成置信区间，或在精简时删掉某个模型的适用范围。修订后以 J–N 重新比较，评阅者在 K、L 偏好修订版，在 J、N 偏好此前版本，M 持平。K 的改写节选见[首页](../README.md)。J、N 暴露的问题已写入[结果段指南](../references/results.md)，分别涉及稳健性的主语和反向估计的写法。此为小样本编辑练习，无法推断整体偏好。
