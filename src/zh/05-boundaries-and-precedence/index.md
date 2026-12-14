<!-- status: draft -->

# 第 5 章　边界与优先级

> **论点**：两类都符合时谁赢，必须在标注前写成一句能当场判开的顺序；不写，分歧会以“粗心”的样子回到复盘会上。
>
> **本章交付**：一张四层阶梯的判定表（每层配一条能判的实例）、一张带“序／判据／反例”三列的顺序表、一次按频次排名的真实结论（这一轮一条新规则都写不出，附动笔的触发条件），和一句什么时候该合并类目的判据。

## 这一章讲什么

第 4 章给每个类写四件套，其中“边界”那一件只留了一句话：点名相邻的类，并写清谁优先。这一章把这句话展开成能执行的东西。

这一格最容易被填成形容词。“看情况”、“以业务实际为准”、“尽量判最贴切的类”——这些句子在码本上永远为真，在页面上永远不能执行。标注员按下鼠标的那一秒它不提供任何信息，于是他用自己的直觉补上，另一个人用他的直觉补上。两个人都不觉得自己在猜。

后果是成对的：同一条消息，两个人各选一边，报告上只多一条标签冲突。这一轮的合成夹具（60 条消息、6 个类目、三位标注员，全部是机制演示值）里，47 条一致、7 条标签冲突、6 条空白。7 条冲突在复盘会上会被读成“这两个人没读码本”，或者更省事的说法：“他们俩都比较粗心”。

这一章要证明的就是这一句：那 7 条里没有一条能靠“再读一遍码本”解决。它们是三种不同缺陷的回执——码本缺一句话（边界没写）、缺一个类（覆盖漏洞 coverage hole）、缺一个字段（不可判定）。三种修法完全不同，混成一个“粗心”就一条也修不了。

## 一次真实的复盘：三个人三个答案

先看 q060。原文一句：`How do I temporarily stop deliveries without losing my discount`。三个人的答案是 product、billing、delivery，分别躺在 `ann_a.json`、`ann_b.json`、`ann_c.json` 里；答案键把这一条记成 `unlabelled`。

只看 A 与 B，这是本章要处理的那种分歧：一条消息，两个类都符合，两个人各选一边。拉进 C 之后形状更清楚。一条消息里有三个可抓的东西——“stop deliveries”指向 delivery，“losing my discount”指向 billing，“temporarily stop”这件事本身指向一个码本里没有的类。三个人各抓一个词，谁都没有判错自己抓的那个词，三条答案合起来仍然不是答案。

复盘会上这一条会被归进“粗心”，处理办法是“叫他们回去重读码本”。重读十遍也读不出答案：码本 v1 的六个类里没有一个容纳暂停订阅这类请求，而“两类都符合时谁赢”的规则在这条上同样不成立——两个候选类都不该赢。

真缺的是两句。一句在阶梯的第四层：“没有任何类容纳时弃权（abstention），并给出理由码。”另一句是一个新类目：“订阅暂停／挂起”。B 做对了一半——他在 6 条上弃权并写了 `uncovered`；C 在 `round-1-clean` 里把四条裸空白的理由码补成 `ambiguous`，这一轮的弃权才第一次可统计。第 12 章把这件事做成三分法，三分法之后才有新类候选。

这一章要交的东西小得多：让一条两可的消息在页面上三十秒判完，而不是在会议室里一小时。

## 四层阶梯：每层一句话，每层能判一条

阶梯（ladder）是四个层次，不是一份类目重要性的排行榜。它回答“先试哪一层”，每层一句可执行的话：

| 层 | 一句话 | 这一轮拿哪条判 | 判出来 |
|---|---|---|---|
| 1 具体 | 判据更窄的类优先：一个类若把“用户要什么”写在判据里，另一个类只能从话题推断，判前者 | q020 “I want a partial refund … one item arrived damaged”：product 要推断“货坏了”，refund 把诉求写在动词里 | refund，三人一致，与答案键一致 |
| 2 一般 | 只要有一个具名类（named class）的判据成立，就不许用兜底类 | q018 “Only one of the two items in ORD-2081 was refunded”：钱退了一件，refund 的判据成立 | refund；A 判 other、B 判 account，两个都被这一层拦下 |
| 3 兜底 | 具名类都不成立、而兜底类（catch-all）other 的判据成立时，判 other，不弃权 | q053 “Can I pay with a bank transfer instead of a card” | other，三人一致，与答案键一致 |
| 4 弃权 | 连 other 都容纳不了时弃权，并带理由码；不带理由码的空白不可统计 | q054 “Can I pause my subscription for two months”：A 判 account、C 判 other、B 弃权并写 uncovered | 只有 B 的处理事后可用；答案键记 unlabelled |

四层的顺序本身就是内容，顺序反了就出灾难。先允许弃权再讲具名类，凡是“不太确定”的条目都会跟着弃权，最后你分不清哪 7 条是真缺类、哪些只是懒得判；先兜底再具名，每一类都会被 other 吃掉，因为兜底类的判据永远成立——“其他”的意思是“不是上面那些”，它没有别的条件。

第 2 层和第 3 层常被合成一句“判最贴切的类”。必须分开，因为“最贴切”是比较，比较需要一个统一度量，而页面上的标注员手上没有。分开之后两句话都是开关：具名类的判据成立没有，成立就判它；一个都不成立，判 other。没有比较，没有“最”。

第 1 层最难写对。写成“具体优先于笼统”没有用，没人知道哪个更具体。可用的写法是把“具体”变成可数的东西：判据要求你确认几件事。q036 判 account 只需确认“进不去”；判 product 要确认“货有问题”，而这条消息里根本没有货。数出来的差异才是判据，数不出来的差异是口味。

阶梯还得能被反过来检验：一次改一层，看这一轮有没有条目因此改判。抽掉第 4 层（不许弃权），q054 从弃权变成 A 与 C 的 account／other 冲突——这一层在承重。交换第 1 层与第 2 层，没有条目改判：七条冲突里只有 q036 的判决靠第 1 层的数判据分开（account 只需确认“进不去”，product 要确认“货有问题”，而这条消息里没有货），而它在两种顺序下都判 account。找不到改判的条目，这一层在本样本上就是未测量的：它写在码本里，但没有任何实例证明它在承重。

值得注意的反面：这四层里能判的条目，标注员几乎不产生分歧。q020、q053 三个人全一致，q036 三人里两人一致。分歧集中在 q018、q054 这类条目上——它们的答案要么没被写下来，要么在码本里根本不存在。冲突的存在本身就是“这里没有可判规则”的证据，而不是“这里的人不认真”的证据。

## 把顺序写成表，不写成形容词

拿本书案例里最常撞的一对：退款进度与支付异常。

q019 是 `The refund status for ORD-3789 has said pending for a month`，q001 是 `I was charged twice for order ORD-2507 this month`。两条都提到钱、都带订单号，两句里都能读出 refund 与 charged。在一个粗一点的码本里，两条都能落进 refund 或 billing，两个标注员各选一边，谁也说不清自己违反了哪一句。

判据只有一句：用户问的是“钱到没到”，还是“钱怎么被收走的”。q019 问的是到没到（pending 一个月，钱没回来）→ refund；q001 问的是怎么被收的（同一单被扣两次）→ billing。这句能当场判，也能反过来验：把 q019 判成 billing 的人必须回答“这条里哪一句在问扣款方式”，答不出来就是判错了。

落到码本上是一张顺序表（precedence list），不是形容词。码本 v1 的 `codebook.json` 里已经有三条：

- `billing before refund when the message asks about a charge that was not refunded`
- `delivery before product when the complaint is about arrival, not the item`
- `account before billing when the message asks about access, not money`

形状对了，判据还差半步。补上“序／判据／反例”三列之后：

| 序 | 规则 | 判据（可判的那一半） | 不适用的情形 |
|---|---|---|---|
| 1 | 退款进度优先于支付异常 | 问“钱到没到”（pending、has not arrived、where is my refund）判 refund；问“钱怎么被收走”（charged twice、invoice shows、fee went up）判 billing | q017 “I cancelled order ORD-4018 before shipping but was still charged”：两个判据同时成立 |
| 2 | 到货问题优先于商品问题 | 抱怨落在“没到／晚到／送错”（物流环节），判 delivery；落在“东西不好用／不对版”，判 product | q042 “The item in ORD-7615 arrived with a broken seal”：包装破归 product，三人一致，答案键也是 product |
| 3 | 访问问题优先于计费问题 | 问“进不去”判 account；问“钱”判 billing | q005 “the monthly fee went up without any notice on my account”：出现 account，问的却是钱 |

顺序表比形容词多三样东西：序（谁在前）、判据（凭什么判）、反例（什么时候不适用）。少任何一样，它就不是规则，是建议。

写这张表还有一个副作用，得提前知道：排序本身会被质疑。有人会问“为什么退款进度排在支付异常前面”。如果答不出来，说明第 1 行的判据还没写清，而不是顺序错了。顺序永远可以换，判据不能是形容词。

## 每条规则配一个反例

反例不是免责条款，是把“拍脑袋”变成一个能被统计的事件。

一条没有反例的规则，等于宣称自己在所有两可情形上都成立。第一次遇到反例时，标注员面前只剩两个选项：照规则判，或者照常识判。他会挑一个，而且不会告诉你挑了哪个。分歧于是在这里发生，在报告上长得和粗心一模一样。

q017 就是第 1 行的反例。`I cancelled order ORD-4018 before shipping but was still charged` 按字面问的是“钱怎么被收走”（取消了还被扣），该判 billing。A 和 B 都判了 refund，答案键也记 refund；而 q009 `I was billed for a plan I cancelled before order ORD-5904 shipped` 几乎是同一件事，三个人都判 billing，答案键也记 billing。

两条消息的差别不在文本里，在业务状态里：一条是订阅计划取消之后的扣款，一条是订单发货前取消之后的扣款。v1 的包里只有 id 与正文两个字段，没有“取消时间”、“扣款时间”，所以这两条在页面上判不开——那是第 7 章的活。这一章能做的只有一件事：把它记进待判清单，写明“这一对需要取消时间与扣款时间”，而不是让下一个人再猜一次。

反例写清之后，规则第一次有了边界：它覆盖 q019 与 q001，不覆盖 q017。三个人在这三条上的选择因此可以分开统计——覆盖内的按对错算，覆盖外的按“是否进了待判清单”算。混在一起算，q017 上的两种处理互相抵消，最后得到一句“这一对一致性偏低”，谁也不知道该改哪里。

## 先写哪一条：跑一遍 triage

规则不能一次写十条，写完没人执行。先写哪条有个便宜的答案：数一遍。

```bash
python3 -m aam.run triage data/fixture/round-1
```

```text
agreed=47  label_vs_label=7  blank_left=0  blank_right=6  both_blank=0
a: {'by_code': {}, 'uncoded': [], 'total': 0}
b: {'by_code': {'uncovered': 6}, 'uncoded': [], 'total': 6}
c: {'by_code': {}, 'uncoded': ['q004', 'q017', 'q033', 'q048'], 'total': 4}
  ['account', 'other'] x1  e.g. ['q018']
  ['billing', 'delivery'] x1  e.g. ['q028']
  ['account', 'product'] x1  e.g. ['q036']
  ['account', 'refund'] x1  e.g. ['q037']
  ['account', 'delivery'] x1  e.g. ['q040']
  ['billing', 'other'] x1  e.g. ['q050']
  ['billing', 'product'] x1  e.g. ['q060']
```

最后七行是 `precedence_candidates` 的输出：类目对、出现次数、举例。这一轮的最大频次是 **1**。

结论要如实说：**按频次规则，这一轮一条新优先级规则都不该写。** 7 条冲突落在 7 个不同的类目对上，每一对只出现一次。只出现一次的冲突，可能是笔误、可能是判错、也可能是真的边界问题，一条实例分不开这三种。

（这一版打印全部七对。先前它默认只打印五对、不加任何提示，那正是本书要防的那种静默截断：第 6、7 对 q050 与 q060 本来就不在输出里，要手数才知道少了两行。报告可以长，不可以少。）

所以这一轮的交付物不是规则，是**触发条件**，写清下次什么情况才动笔：

1. 同一个类目对在下一轮再出现至少一次，且来自**不同条目**（同一条被重标不算）；
2. 两次里至少有一次，两侧标注员都能说出各自依据的判据（说不出判据的分歧是判错，不是边界）；
3. 触发之后写的不是“X 优先于 Y”这种类目排序，是阶梯第 2 层的实例化：“Y 的判据成立时不许用 X”。

举例：`['account','other']` 若在第二轮再出现一次，写的是“account 的判据成立时不许用 other 兜底”，而不是“account 比 other 重要”——后者会让 q018 这种 account 判据并不成立的条目也被判成 account。

频次表还有一个读法，比逐对看有用：7 对里 account 出现 4 次（q018、q036、q037、q040），billing 出现 3 次，其余各 2 次或更少。真正的信号不是某个对，是 **account 这一个类的边界**。而码本 v1 给 account 写的规则是 `account before billing when the message asks about access, not money`——四次冲突里没有一次是 account 对 billing。规则写在了没有发生冲突的方向上。

这不是巧合。作者写规则时想的是自己脑子里那对邻近的类，实际冲突落在标注员读到的另一侧。频次表的价值就在于它不关心作者想的是哪一对。这几行是上面那条命令的输出：它把 a 与 b 不一致的条目按类目对归并，每对打印次数与前三个举例。60 条里 13 个格子不同：7 条两人给了不同的类、6 条 B 留空；按类目归并后是 7 对，每对 1 次。

## 能合并就别加规则

加规则有个前提：两个类确实要分开。这个前提不总成立。

判据：一个类目对在连续两轮里反复交替（接近一比一），且每一条都能同时给出两句相反的判据。这时优先级什么也不解决——写下的规则只覆盖一半实例，另一半自动变成“违反规则”。**一比一说明这条边界不在数据里，在类目表里。** 两个类名被硬绑在一起，代价是每条实例都要再判一次谁赢，而判据还得重新发明。

本书夹具里没有这样的对，7 对全是 1 次，所以这一条在本仓库是**未测量**：只能给判据，给不出实例。第 14 章的退回表把这一行接回来——`两类长期五五开 → 合并类目`，理由是“五五开说明这条边界在数据里不存在”。那张表按现象分行，而这一行不需要先判断谁对谁错，只需要数比例——它是整张表里最便宜的一行。

## 改规则：升版本、换样本

改完顺序表，码本要升到 v2，旧答案留在 v1 名下，不许混算（第 11 章：混着算出来的系数没有分母）。同一批题上重标，得到的是“两个人重读了新码本”，不是盲测（第 12 章展开）。

本仓库有一处现成的对照，说明这两件事的区别。`round-1` 与 `round-1-clean` 的 60 条题完全相同，A 与 B 的答案逐条相同，C 新增的只有四个理由码（`q004`、`q017`、`q033`、`q048` 填成 `ambiguous`）。改动只在“能否统计”这一层，所以两个目录之间的差别只能证明理由码让验收通过，不能当成“改规则有效”的证据。要证明 v2 更好，必须换一批题。

## 贴进码本的一页

```text
precedence v2
1  refund before billing   : "did the money come back" -> refund | "how was it taken" -> billing
   not applicable: q017 (both criteria hold; needs cancellation time + charge time)
2  delivery before product : complaint about the delivery leg (not arrived / late / misdelivered) -> delivery | about the item itself -> product
   not applicable: q042 (a broken seal is about the goods, not the delivery leg)
3  account before billing  : asks about access -> account | asks about money -> billing
   not applicable: q005 (mentions "account", asks about a fee)
4  abstain only when no named class and no catch-all fits; always with a reason code
```

## 这一章不能证明什么

优先级只能把两可的条目变成可判的，不能证明类目表本身是对的：q060 那种条目，写得再好的顺序表也判不出答案，它需要的是新类目和弃权，不是谁优先。

## 本章小结

1. 顺序要写成有“序、判据、反例”三列的表；形容词（“尽量判最贴切的类”）在页面上不提供任何信息，只把决定权交回直觉。
2. 四层阶梯的顺序本身就是内容：具体 → 一般 → 兜底 → 弃权；先弃权会把覆盖漏洞变成弃权率，先兜底会让 other 吃掉每一类。
3. 频次排名决定先写哪条：这一轮 7 条冲突落在 7 个类目对上、最大频次 1，所以一条规则都不该写；写清触发条件比写规则更重要。
4. 每条规则必须带“本规则不适用的情形”，反例把拍脑袋变成可统计的事件；q017 需要的是取消时间与扣款时间两个字段，不是新规则。
5. 连续多轮里始终一比一的类目对要合并而不是加规则；改规则要升版本并换样本。
