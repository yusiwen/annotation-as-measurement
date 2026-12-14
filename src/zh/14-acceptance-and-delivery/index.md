<!-- status: draft -->

# 第 14 章　验收与交付

> **论点**：交付是一组能返回非零的检查，加上每条检查一句「它证明什么」；报告不能拒绝，就只是说明。
>
> **本章交付**：八条检查的清单与各自的证明句、两次真实运行的退出码、一份验收报告的字段设计、一张数据集卡的必填格，和一条能粘进交付单的条款。

## 这一章讲什么

从「我觉得可以了」到「退出码为 0」。这两句话之间的距离比听上去长，长在三个地方。

第一，**能不能算**：两份答案说的是不是同一批题，有没有条目被跳过还没有理由。第二，**算出来的数站不站得住**：系数有没有过线，过线那个数是不是被一个大类或者一条判断撑起来的。第三，**这些数属于谁**：真值是谁给的，答案用的是哪一版码本。三处任意一处不成立，前面的工作都不作数——不是打折，是不作数。

本章把这三件事做成一串检查，跑在仓库里已有的数据上。全部数字来自 `data/fixture/` 下的合成夹具，是**演示值**，不是任何真实系统的成绩——夹具自己在 `label_provenance` 里就这么写。

还要分清验收和评审：评审问「这一步做了没有」，验收问「这一步的产物能不能被否掉」。所以下面只讨论怎么让说不过去的东西过不去。

## 前三条：这份表能不能算

`aam/accept.py` 一共 164 行，四个常数：`MIN_RATERS = 2`、`KAPPA_FLOOR = 0.667`、`PER_CLASS_FLOOR = 0.40`、`MIN_PER_CLASS = 3`。八条检查共用一个 `add(name, ok, detail, proves)`，于是每条检查都必须回答四件事：叫什么、过没过、为什么、以及**它证明什么**。

### 第一条：two raters

条件只有一行：`len(sheets) >= 2`。detail 打印读到几份表、分别是谁。

它证明什么：**一致性这件事至少存在**。没有第二份答案，κ 没有定义，后面四条检查连算都不用算——代码里它们被包在 `if len(sheets) >= 2:` 里面。所以这条检查真正的作用不是「至少两人」，而是决定这次报告的**分母**：只有一份答案时，报告只打印四条，结论是 `3/4 checks passed`，退出码 1。

我们试过：删掉 clean 目录里的 `ann_b.json` 与 `ann_c.json`，输出正是 `3/4 checks passed`、退出码 1。所以通过率必须写成 x/y，写成百分比就把分母藏起来了。

### 第二条：sheets match packet

`io.check_against_packet` 拿每份表的键和包里的 id 对一遍，报两类缺陷：答案里有、包上没有的 id（重建过包之后的旧表，或者手误），以及包上有、答案里没有的 id。两种在电子表格里都是静默的——单元格空着，没有任何一格会变红。

它证明什么：**这些答案说的是同一批题**。题号对不上时，系数不会报错，只会偏低：程序把两个不同的问题当成同一题的两个分歧。报一个偏低的系数比报错更危险，因为它看起来像一个可以商量的问题。

### 第三条：no unexplained blanks

`triage.abstentions` 逐份表数空值，分成两类：`null` 加一个理由码（`uncovered`／`missed`／`ambiguous`）是一个**决定**；`null` 什么都不带是一个**洞**。前者进「10 abstention(s)」，后者进「4 without a reason」。

这条检查原来的证明句是「the coefficient is computed on items somebody actually judged」，与它能拒绝的东西对不上。夹具里失败的那一轮，系数一分没动——两次运行的 κ 都是 0.842，因为那 4 条无理由弃权属于 C，而系数只算 A 与 B。它真正能拒绝的是：有人的决定没留下理由，于是弃权率不可统计。

证明句已改成 **every item without a label carries a reason we can tabulate**，输出里贴的就是这一句；两条测试守着它：`test_defective_round_fails_on_the_unexplained_blanks` 要求这轮仍被拒，`test_every_check_states_what_it_proves` 要求每条检查都有证明句。规矩不变：证明句要和这条检查**能拒绝什么**对齐，而不是和作者想说什么对齐；对不齐，检查就会在该拦的地方放行。

## 中三条：算出来的数站不站得住

### 第四条：agreement above floor

`metrics.cohen_kappa` 算 A 与 B 的 κ，与 `KAPPA_FLOOR = 0.667` 比。detail 一行给全四个数：`raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667`。

它证明什么：**这套码本能被两个人执行**。不证明标对了——一致性不回答对错，那要外部锚（第 13 章）。

0.667 与 0.800 是 Krippendorff 对 α 的惯例（α ≥ 0.800 可靠，0.667–0.800 仅探索）。本书拿它当绊线，因为它是一条不会因为工期紧而移动的线；但它属于 α，不属于 κ——套到 κ 上会扔掉第 1 章那张 κ=0.474 而 po=0.900 的可用码本（第 11 章）。

detail 里那个 `6 dropped` 值得停一下。60 条里 B 在 6 条上弃权且写了 `uncovered`（q054–q059，就是那批「能不能暂停订阅」），这 6 条被排除，不算成不一致。排除会**抬高**系数，所以它必须写在括号里；不写，0.842 就是个来路不明的数。

### 第五条：per-class reported

`metrics.per_class_kappa` 对每个类目做一次 one-vs-rest 的 κ，低于 `PER_CLASS_FLOOR = 0.40` 或算不出（nan）的进 `weak`，`weak` 非空就不通过。

它证明什么：**没有哪一类是靠合并数字架着走的**。合并的 0.842 可以在一类 0.95、一类 0.10 的情况下成立，而 0.10 的那一类通常正是这份数据要解决的类。

夹具上这条过得太轻松，值得说清它的松弛度。逐类实测 0.730 到 0.936：最弱的是 `other` 0.730 与 `account` 0.733，线却在 0.40。差这么远不是成绩，是这条线本来只用来抓「类目形同虚设」——一类 κ 接近 0，说明两位标注员在这一类上基本各判各的，这个类目对下游没有信息。

还有一个字段级陷阱：这条通过时 detail 只打印 `all classes at or above floor`，一个数都不打。结论有，证据不在。想看数就得另跑一条命令，就是下面那条。

### 第六条：every class has support

把三份表里的非空答案按类归到**条目**上，一个类必须有至少 `MIN_PER_CLASS = 3` 条不同条目（distinct items，不是判断次数）撑着，不足的报 `thin`。通过时它打印 `min 3 item(s) per class`——那个 3 是门槛，不是实测的最小值。

它证明什么：**这个类的数字不是一条判断撑起来的**。κ 是比值，一条判断也能算出 κ——算出 1.000 或者 nan，两者都没有信息。支撑数是「这个数算一次测量」的最低条件。

这条检查写错过一次，值得留在书里。最初它数的是「判断次数」：三份表里出现过多少次这个类。一个人被判三次就是三次判断，于是「某类只出现一条、被三个人各判一次」能通过——而那正是这条检查要拦的情形。改成按条目去重之后，同一件事记 1 而不是 3。`tests/test_accept.py` 里的 `test_a_class_supported_by_one_item_three_times_is_refused` 造的就是这个局面：6 条题、3 位标注员、一个只出现一次的类，检查必须拒绝。

它为什么不能和第五条合并：第五条管「算出来的值高不高」，第六条管「这个值由几条撑着」。一条判断算出的 κ 可能很高，也可能算不出，两种都不该进报告。

夹具上它同样很松：六个类各有 10 到 16 条条目撑着，离 3 很远——演示的是机制，不是余量。

```console
$ env -u PYTHONPATH python3 scripts/class-stats.py
class        kappa  pairs  items  judgements
billing      0.834     54     16          35
refund       0.936     54     12          26
delivery     0.878     54     14          32
account      0.733     54     16          31
product      0.877     54     15          30
other        0.730     54     10          16
```

四列要分开读。`pairs 54` 是两人共同作答的对数，六类都一样，它不是这一类的条数——把 54 读成「有 54 条 other」是这段最常见的误读。`items` 是真正支撑这一类的条目数，`judgements` 是判断次数：一条被三个人各判一次的条目，在这里贡献 1 条条目、3 次判断。`other` 有 10 条条目、16 次判断，两者不等，差别就来自多人重复判同一条。第六条的线是 3 条条目。

## 后两条：这些数属于谁

### 第七条：gold provenance named

`codebook.json` 的 `label_provenance` 非空即通过。夹具的值是一整句否认：`self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system`。

它证明什么：**读报告的人知道这些数字测的是什么**。代码的证明句还带了个括号（alias resolution is not alignment），指的是第 13 章那件事：名字对上了不等于量对上了。

这一条是八条里最容易糊过去的——一个非空字符串就通过。所以正确用法不是让字段非空，而是让字段必须回答三件事：谁给的、样本多大、测的是哪个量。夹具之所以通过，恰恰因为它诚实地说了自己什么也没测。这条检查检的是「有没有说清」，不是「说得值不值钱」。

### 第八条：codebook version pinned

要求两半同时成立：三份答案彼此同版，且与同目录 `codebook.json` 声明的 `version` 一致。detail 两边都打印：`sheets ['v1'], codebook.json v1`。

它证明什么：**这些答案是对着随包交付的那份定义收的**，不是对着某份更早的定义。

这条检查一开始只做了前半，是本章抓到的一个真缺陷：把 `codebook.json` 的 `version` 改成 `v9`、三份答案仍写 `v1`，旧版检查照样 8/8、退出码 0，输出与干净那一轮逐字节相同。它的证明句比它做的事大——而「证明句比代码诚实」正是这本书要防的第一种装饰。

修法两件一起做：把比较对象从「答案之间」扩到「答案与码本」，再补一条反向对照。`scripts/accept-selftest.py` 每次都在干净夹具的副本上造四处破坏，其中第一条就是 v9；任何一条拒绝不了，脚本非零退出，`scripts/verify.sh` 直接红。

```console
$ env -u PYTHONPATH python3 scripts/accept-selftest.py
ok   codebook bumped to v9: codebook version pinned refused (1 failing check(s))
ok   declared class with no items: every class has support refused (2 failing check(s))
ok   a single sheet: two raters refused (1 failing check(s))
ok   stale id from an older packet: sheets match packet refused (1 failing check(s))
```

第二、三条顺带证明另外两件事：声明却没人用的类会被第六条拒绝；只剩一份答案时，第 3 到第 6 条共四条不进报告，结论变成 3/4。

## 退出码是交付物

两条命令，两次真实输出。

```console
$ env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1
[ok  ] two raters               3 sheet(s): ['A', 'B', 'C']
[ok  ] sheets match packet      every id answered, no stale ids
[FAIL] no unexplained blanks    10 abstention(s), 4 without a reason, e.g. ['q004', 'q017', 'q033']
[ok  ] agreement above floor    raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667
[ok  ] per-class reported       all classes at or above floor
[ok  ] every class has support  min 3 item(s) per class
[ok  ] gold provenance named    self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system
[ok  ] codebook version pinned  sheets ['v1'], codebook.json v1

7/8 checks passed
  - two raters: proves agreement can be computed at all
  - sheets match packet: proves the sheets are about the same items
  - no unexplained blanks: proves every item without a label carries a reason we can tabulate
  - agreement above floor: proves the codebook is executable by two people
  - per-class reported: proves no single class is being carried by the pooled number
  - every class has support: proves each class's number is a measurement, not a single judgement
  - gold provenance named: proves the reader knows what the numbers measure (alias resolution is not alignment)
  - codebook version pinned: proves the answers were collected against the definitions delivered with them
$ echo $?
1
```

```console
$ env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1-clean
[ok  ] two raters               3 sheet(s): ['A', 'B', 'C']
[ok  ] sheets match packet      every id answered, no stale ids
[ok  ] no unexplained blanks    10 abstention(s), 0 without a reason, e.g. []
[ok  ] agreement above floor    raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667
[ok  ] per-class reported       all classes at or above floor
[ok  ] every class has support  min 3 item(s) per class
[ok  ] gold provenance named    self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system
[ok  ] codebook version pinned  sheets ['v1'], codebook.json v1

8/8 checks passed
  - two raters: proves agreement can be computed at all
  - sheets match packet: proves the sheets are about the same items
  - no unexplained blanks: proves every item without a label carries a reason we can tabulate
  - agreement above floor: proves the codebook is executable by two people
  - per-class reported: proves no single class is being carried by the pooled number
  - every class has support: proves each class's number is a measurement, not a single judgement
  - gold provenance named: proves the reader knows what the numbers measure (alias resolution is not alignment)
  - codebook version pinned: proves the answers were collected against the definitions delivered with them
$ echo $?
0
```

两次输出只差两行：第三条从 FAIL 变成 ok，末尾计数从 7/8 变成 8/8。退出码从 1 变成 0。

再往下看一层：这两个目录的差别只有一个地方——`ann_c.json` 的 `notes` 里多了四个键（q004、q017、q033、q048，值都是 `ambiguous`）。A 和 B 的两份表逐字节相同，码本、包、60 条题都没动。四个键属于一个不参与系数计算的人。

这就是「退出码是交付物」的意思：交付物不是那份更好的数据，而是「这四条从洞变成了决定」这一个事实，而它被编码成了一个整数。任何人在任何机器上跑同一行命令，拿到同一个整数。

反过来，一条不能拒绝的检查是装饰。检验它有个便宜到不像话的办法：**把它的失败条件故意造出来一次**，这件事做成了脚本（`scripts/accept-selftest.py`）：四处破坏各造一次，任何一次拒绝不了，脚本非零退出，`verify.sh` 直接红。

退出码只承载「能不能交」，不承载「好不好」：0 是下限被满足的信号，不是质量分数。

## 一份验收报告的字段

每条检查写四个字段，三个是给人看的：`check`、`detail`、`proves`。

`check` 是名字，名字要能在合同里被引用。「第三条没过」在交付争议里没有用，`no unexplained blanks` 有。

`detail` 必须带**被比较的两个数和分母**：`raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667`。只写 `ok` 的 detail，半年后没人能判断它当时过得多勉强——0.842 和 0.668 都是 ok，在报告里长得一样。失败时 detail 要给到能直接定位的三个例子（`e.g. ['q004', 'q017', 'q033']`），退回的时候第一个人不用重新跑一遍。

`proves` 是这一章真正的机制。写不出来，说明这条检查没有对应的缺陷类，它在凑数。这条规矩反过来也成立：**一个缺陷类如果没有对应检查，它就只存在于作者脑子里**。八条检查恰好对着八种已经发生过的失败：只有一份表、旧包混进来、有洞没理由、系数过低、某一类形同虚设、某一类只有一条判断、真值说不清、码本与答案错版。

还有两条关于数字的规矩。报 x/y，不报百分比，因为分母会随数据变。区间要跟系数写在一起：`aam.run agree data/fixture/round-1` 打印 `raw 0.870 [0.756, 0.936] over 54 pairs (6 dropped)`；只给 0.842 不给区间，读者会以为它比 0.756 更确定。

## 数据集卡

模板在 `docs/templates/dataset-card.md`，五节：测什么、构念与依据、数据、质量、训练用途边界。它的作用是把上一节那些字段落到一份可以交付的文件上，而不是落在某个人的记忆里。

必填的格与它挡掉的误读：

| 格 | 挡掉什么 |
|---|---|
| 总体与抽样 | 这份一致性是在哪个总体上算的；60 条不是 60 万条 |
| 标注单位 | 分母是条目、句还是 span |
| 码本版本 | 与第八条检查对应 |
| 一致性（含 n 与排除条数） | 0.842 算在 54 对上，不是 60 条 |
| 弃权码分布 | 覆盖漏洞有多大，而不只是有多少噪声 |
| 真值出处 provenance | 机构声明／专家裁定／独立标注／作者自标 |
| 许可 | 下游能不能用，能用到哪一步 |
| 隐私处理 | 是否含个人信息、如何脱敏 |
| 未测量的部分 | 写「未测量」，不要沉默 |

四格最容易写空：总体决定结论能推到哪；一致性不带 n 就退回第 1 章那个 0.87；弃权分布是覆盖漏洞唯一的量化入口；「未测量的部分」留空等于声称什么都测了。

夹具的卡会写：一致性 κ 0.842（n=54，排除 6 条）；弃权 10 条，4 条无理由（round-1）或 0 条（clean）；provenance 自造夹具；测什么——什么都不测。诚实的卡可以这么写，这是夹具的性质，不是卡写坏了。

## 合同条款

模板在 `docs/templates/acceptance-clause.md`，八行，每行一条检查加一句证明什么，可以直接粘进合同或内部交付单。

真正硬的是三个数字：**双人盲标 ≥ 100 条、κ ≥ 0.667、弃权全部带理由**。它们比「我们会认真标注」硬，因为每一句都能被一条命令判定，判定结果是一个退出码，不是一个人的判断；口头承诺在争议里只能被回忆，不能被复算。

但要说清：夹具只有 60 条，过不了「≥ 100」这一句。门禁是仓库的最低线（跑得动、能拒绝），合同是交付的要求（够不够用）；两者混用，一边交出「能跑」的数据，一边让仓库每次都红。

条款里写 κ，不要写「一致率」。一致率的分母可以被空白改写：同一批数据，排除空白 0.870、空白算不一致 0.783、空白算一致 0.883（第 1 章那张表）。写「一致率 ≥ 0.85」的合同，签的是一个三种算法都能满足的条款。

对着标准写时，附录 C 有索引：GB/T 42755-2023、ISO/IEC 5259 系列、EU AI Act 第 10 条（数据治理）与第 53 条（通用模型提供者的数据说明义务）。它们给的是要写什么，不是门槛定在哪；门槛仍要你自己写进交付单。

## 失败退回哪一步

验收的价值一半在「没过」，一半在「没过之后去哪」。没有退回表的验收，最后一定会变成一场关于「要不要通融」的会。

| 现象 | 退回 | 为什么是这里 |
|---|---|---|
| 系数不达标，冲突占多数 | 第 5 章：写优先级规则 | 两类都符合却没有规则，是码本缺一句话 |
| 弃权率高 | 第 12 章：查覆盖漏洞 | 弃权不是错误，是需求没被建模 |
| 大量条目「看不出来」 | 第 7 章：补证据字段 | 不可判定是设计问题，不是标注员的问题 |
| 两类长期五五开 | 合并类目 | 五五开说明这条边界在数据里不存在 |

这张表按**现象**分行，不按检查名分行。检查名是给机器和合同用的，现象是给做决定的人用的：一个项目经理不会说「per-class reported 没过」，会说「有一类谁跟谁都对不上」。

夹具这一轮的失败该退到第 12 章，但要拆成两件事。4 条无理由弃权（q004、q017、q033、q048）落在四个不同的类上，和暂停订阅那一簇无关，它们指向的是「弃权没留理由」——第三条检查的活，补理由码就完了。7 条覆盖漏洞（q054–q060，60 条里的 11.7%）才是第 12 章的活：补上理由码之后退出码变成 0，这 7 条照旧在码本之外，验收替不掉它。

## 版本与变更记录

码本、包、答案三者要么一起升版，要么不许对不上。

机制很朴素：包里每条题有 id，答案按 id 建索引，码本有 `version`，每份答案把头抄一份 `version`。改码本不换版本号会发生什么——旧答案被按新定义解释，于是所有因为定义变了才产生的差异都记在标注员头上。这是一次静默的误判，而且它总是让标注员看起来更差。

第八条检查就是这件事的代码化：它比答案之间，也比答案与码本，`scripts/accept-selftest.py` 每次用一份 v9 副本证明它拦得住。

交付记录的最小形态是三行：码本 version、包生成的时间或哈希、每份答案文件与其 version 字段。三者不一致时退回重标，不要解释。解释留在会议纪要里，不进交付物。

变更记录一行一版，写清四件事：改了什么定义、为什么改、受影响条目清单、重标批次号。缺任何一项，下一个人就无法判断这份数据里哪些条目属于哪一版定义——而这正是第八条检查想拦的东西。

## 本章不能证明什么

验收通过不等于这份数据能训练出好模型。

八条检查没有一条读模型。它们读的是表、系数、支撑数、出处、版本。0.842 说明两位标注员能用这套码本得到同一个答案；它不说明这套标签测到了你想测的构念（第 2 章），不说明这个 60 条的样本能代表总体（第 9 章），也不说明用它训练能提升任何指标。

能证明最后那件事的只有一个实验：用这份数据训练，在一个从未参与标注、也从未被预标注模型见过的保留集上评，报与同预算旧数据的差值（第 13 章）。那是另一个实验，另一个退出码。本章的 8/8 只是机制演示——夹具自己的 `label_provenance` 就写着 `measures nothing about a real system`。

## 本章小结

1. 交付 = 能失败的检查 + 每条的证明句 + 一个退出码；缺一样，验收就退化成一封信。
2. 八条检查分三段：前三条保证表能算，中三条保证数站得住，后两条保证数有主。
3. 证明句要按「这条检查能拒绝什么」写；第三条与第八条最初都对不上（4 条弃权没改变过任何系数；v9 的码本仍 8/8），第八条已补齐代码并用四处反向对照证明，第三条的证明句已改成它真能拒绝的那件事，并有两条测试守着它。
4. detail 要带被比较的两个数和分母，通过率写 x/y，否则报告半年后只剩一句「通过了」。
5. 验收通过只说明这份数据可以被当作一次测量来读，不说明它有用。
