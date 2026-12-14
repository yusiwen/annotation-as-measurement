<!-- status: draft -->

# 第 12 章　分歧三分法与改码本

> **论点**：低分是诊断：弃权多先查覆盖，标签冲突多先写优先级；只有第三类才是定义模糊。
>
> **本章交付**：一张把 17 行异常分到六个出口的分诊单、三个理由码与各自的修法、一次对理由码本身的复核（10 条弃权里几条站得住）、一个覆盖漏洞变成新类候选的排队方式、一条按类目对计数而不是按冲突条数写优先级的判据，和一份改完码本之后旧标签的处置清单。

## 这一章讲什么

第 3 章把这一轮摊在了桌上：60 条、三份答案、13 处对不上。这一章不重分那 13 条，只回答下一个问题——知道哪里不对之后，先动哪一处。

因为"低分"这个词是有名的无能。同一个 0.870 可以拆成至少四种病：码本里根本没有那个类；码本里有，人没找到；两类都符合，没人写过谁先；判据写对了，但那一条被两个人都跳过了。药方分别是加一个类、改页面的入口、写一句优先级、换人重做一段。开错药不会报错，只会让下一轮的分数更低，而且低得没有信息。

有一个结构上的事实要先说，否则后面的数对不上。第 3 章那张五类表是**按对**算的：只走 a 与 b 两条序列，第三份答案的 4 条空白根本不在表里。q004、q017、q033、q048 在 a×b 里全记成"一致"——A 与 B 都判了同一个类，C 各自跳过。报告里也没有地方写这件事，因为报告算的是那一对。所以这一章要处理的是 13 + 4 = 17 行，不是 13 行；那 4 行只在按人统计弃权时才现身。

把 17 行按出口排一遍，就是本章的分诊单：

| 出口 | 条数 | 哪几条 | 修完动哪里 |
|---|---|---|---|
| 加一个类 | 7 | q054–q059、q060 | 码本类目表 |
| 第二个漏洞候选 | 1 | q050 | 加类，或写进拒收清单 |
| 改一句判据 | 4 | q018、q028、q040、q048 | 优先级表的判据列 |
| 改页面入口 | 2 | q004、q033 | 列表排序与分组 |
| 加一个字段 | 1 | q017 | 包结构（第 7 章） |
| 复核这个人 | 2 | q036、q037 | 不动码本，找人 |

十七行、六个出口。如果"低分"只被读成一个数，这几种修法会被压成一句"再仔细点"——那句话对 2 行有效，对其余 15 行无效。本章就是把这 15 行分开。

## 先算三个数，再决定先翻哪一页

诊断的第一步不是读原文，是算三个比率，因为它们决定你先动哪一栏。三个都必须带分母：

- 带码的弃权占全部弃权的比例：6/10 = 0.60；
- 弃权率：6/60 = 0.100（`triage.split` 的 `blank_rate`）；
- 标签冲突占可用对的比例：7/54 = 0.130，可用对 54 = 47 + 7。

第一个数决定这一轮能不能被诊断。0.60 的意思是十条弃权里四条没有理由，这四条不指向任何一栏：它们既可能是覆盖漏洞（coverage hole，像 B 那六条），也可能是人跳过了（像 C 那四条）。所以在做任何归因之前，唯一的动作是把那四条原文重读一遍，问一句"当时为什么没答"，把它补成码。成本是四条原文；跳过它，最后会变成报告脚注里那句"这几条可能是边界问题"。

后两个数决定先翻哪一页。0.130 与 0.100 都在 0.1 量级，谁高谁低不足以定序——定序的是第三个判断：这两栏是不是同一个病。这一轮是。7 个覆盖漏洞产出 6 条空白，外加 q060 那条硬塞——A 判 product、B 判 billing、C 判 delivery，三个人三个方向；它没进空白，所以留在分母里。13 处里 7 处同源。所以先查覆盖，再查冲突，定义模糊留到最后——不是因为定义不重要，而是因为它最贵：改一句判据要动历史标签，改一个类只要动类目表。

顺序反过来会怎样，也可以算：若先写优先级，这一轮七对冲突各出现一次，写下的规则只覆盖一对，另外六对自动变成"违反规则"，下一轮的分歧会以"没读码本"的样子回来。

## 三个码，三种修法

先讲机制。弃权（abstention）不是"没有答案"，是一个决定——"这条我不判"。决定必须带理由，理由必须从封闭集合里选，否则统计不了。`aam/triage.py` 里这个集合是三个：

```python
NOTE_CODES = {
    "uncovered": "no class in the codebook fits this item",
    "missed": "a class exists but I could not find it in the list",
    "ambiguous": "the item genuinely supports two or more classes",
}
```

三个码对应三种修法，且修的东西在三个不同的地方：

| 码 | 什么时候该用 | 修哪里 | 这一条之后 |
|---|---|---|---|
| uncovered | 六个类逐个试过都不成立，连 other 也装不下 | 加一个类，或把某个类的判据写宽 | 从弃权变成有答案 |
| missed | 类在列表上，我没找到 | 改入口：排序、分组、一屏几行 | 还是同一个类，只是不用找 |
| ambiguous | 两类都成立，且我说得出两句相反的判据 | 写一句"Y 的判据成立时不许用 X"；字段不够就加字段 | 变成可判，或进待判清单 |

第三行有两种下场，别混。一种靠一句话解决（优先级），一种靠一个数据字段解决：q017 需要"取消时间"与"扣款时间"，v1 的包里只有 id 与正文（第 7 章）。把两种混成一种，就会在码本里写下"以业务实际为准"这种在页面上不提供任何信息的句子。

missed 那一行最容易被写成"培训"。不是。类在列表上而人没找到，改的是页面：六个类排成一列，滚动条以下的三个类没人点，这是排序问题。本章夹具里 missed 一个都没被写出来——但这不等于没有，下一节会看到两个。

三个码还规定了这一章要回答的问题：10 条弃权里，几条 uncovered、几条 missed、几条 ambiguous。答案是 6、0、4；而 0 与 4 都不是真的，因为 4 条没有码。

## 裸 null：那一格不是空白，是没有数据

```bash
env -u PYTHONPATH python3 -m aam.run triage data/fixture/round-1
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

第一行是第 3 章那张表，末七行是类目对。中间三行才是这一章的入口：每份答案单独统计弃权。

b 那行：6 条，全带 `uncovered`。c 那行：4 条，`by_code` 是空的，四个 id 进了 `uncoded`。`abstentions` 把这两类分开存不是洁癖——带码的直接进队列，不带码的只能逐条重读。

一个裸 null 的代价分三层，一层比一层贵。

**分母**：你不知道分母里那 4 条是什么，于是弃权率只能报 6/60，而这个 0.100 只在"另外 4 条不算弃权"这个假设下成立。缺的 4 条恰好是同一个量的一部分。

**方向**：归因要回答"这条去哪个出口"，而裸 null 四个出口都可能。B 的 6 条是覆盖漏洞，C 的 4 条读一遍就跨了两栏（下一节）——同一个文件里两种病，长得一模一样。

**可复算**：带码的弃权，别人拿到文件就能重建队列；不带码的，必须回到写答案那个人的记忆里，而下一轮没有人记得。

所以验收里有一条硬检查：

```bash
env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1
```

```text
[ok  ] two raters               3 sheet(s): ['A', 'B', 'C']
[ok  ] sheets match packet      every id answered, no stale ids
[FAIL] no unexplained blanks    10 abstention(s), 4 without a reason, e.g. ['q004', 'q017', 'q033']
[ok  ] agreement above floor    raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667
[ok  ] per-class reported       all classes at or above floor
[ok  ] every class has support  min 3 item(s) per class
[ok  ] gold provenance named    self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system
[ok  ] codebook version pinned  sheets ['v1'], codebook.json v1

7/8 checks passed
```

`10 abstention(s), 4 without a reason` 这一行值得多看一秒：它数的是弃权总数 6 + 4，报的是没理由的 4，并把前三个 id 举出来。八条检查各自的证明句在第 14 章，这一章只用这一条。

它只查"有没有"，查不了"对不对"——一个真读出来的 `ambiguous` 和一个为了过检查补上的 `ambiguous` 在这条检查面前完全一样。下一节处理这件事。

## 码是断言，不是判决

理由码不是备注，是一条可以被反驳的断言："这条没有任何类装得下。"反驳它的成本很低：看另外两个人判了什么。如果两份答案都给出了同一个具名类，那么"装不下"至少被削弱了一次——两个读者各自找到了落点。

```python
import sys
sys.path.insert(0, ".")
from pathlib import Path
from aam import io, triage

fix = Path("data/fixture/round-1")
sheets = {p.stem.replace("ann_", ""): io.load_sheet(p) for p in sorted(fix.glob("ann_*.json"))}
for name in ("b", "c"):
    report = triage.abstentions(sheets[name])
    for key in sorted([*sheets[name].get("notes", {}), *report["uncoded"]]):
        others = [sheets[o]["answers"][key] for o in "abc" if o != name]
        print(f"{name} {key} {str(sheets[name]['notes'].get(key)):<9} others={others} agree={len(set(others)) == 1}")
```

```text
b q054 uncovered others=['account', 'other'] agree=False
b q055 uncovered others=['account', 'product'] agree=False
b q056 uncovered others=['billing', 'delivery'] agree=False
b q057 uncovered others=['other', 'account'] agree=False
b q058 uncovered others=['billing', 'other'] agree=False
b q059 uncovered others=['product', 'delivery'] agree=False
c q004 None      others=['billing', 'billing'] agree=True
c q017 None      others=['refund', 'refund'] agree=True
c q033 None      others=['account', 'account'] agree=True
c q048 None      others=['product', 'product'] agree=True
```

两半的读数完全不同。

B 的 6 条 `uncovered`，另外两人没有一条意见相同：A 判 account、account、billing、other、billing、product，C 判 other、product、delivery、account、other、delivery。三个人三个方向，没人说出"这就是那个类"。这个码站得住。

C 的 4 条，另外两人四次全部一致。四条里没有一条是 uncovered。读原文再分：q004 是"账单上有一笔我没下过的单"（billing 的判据成立，A 与 B 都判了 billing），q033 是"把我的账号删掉"（account，A 与 B 都判了 account）——这两条是 missed，类在列表上，人跳过了。q017 是"取消后仍被扣款"，第 5 章已经把它记成第 1 行优先级的反例：两条判据同时成立，v1 的字段分不开，所以它是 ambiguous，但药方是一个新字段。q048 是"收到的型号不对，盒子写的和里面不一样"，第二个落点是 delivery（发错货），落在 product 与 delivery 的边界上，第 5 章第 2 行管这一对，但那条判据里的"送错"没细分。

所以 4 条裸空白的正确分诊是 2 missed + 2 ambiguous。而 `round-1-clean` 里补的四个码全是 ambiguous，一条 missed 都没有。

这个分布不该被当成巧合。事后补码有一个偏向：写 `uncovered` 与 `ambiguous` 都是"码本的错"，写 `missed` 是"我的错"，而补码的人就是跳过那一条的人。这不是道德问题，是激励方向的问题——和第 1 章那种"做得漂亮和做得对在报表上长得一样"同源。第 5 章说"补上理由码，这一轮的弃权才第一次可统计"是对的；但可统计不等于对，补码解决"有没有"，这一节解决"对不对"。

三条使用规则，今天就能执行：

1. 码在按下弃权的那一秒写，不许事后补；补的要标 `posthoc`，不进新类队列。
2. 每个码配一句原文引用（"六个类里没有 pause"），否则码只是一个态度。
3. 每轮做一次交叉验算：码与另外两人答案矛盾的行全部挑出来，数量不为零就说明码在替人背锅。

## 覆盖漏洞：7 条、11.7%，一个类

```python
import sys
sys.path.insert(0, ".")
from pathlib import Path
from aam import io, triage

fix = Path("data/fixture/round-1")
items = io.load_items(fix / "items.jsonl")
holes = [r["id"] for r in io.read_jsonl(fix.parent / "keys" / "round-1.truth.jsonl")
         if r["truth"] == "unlabelled"]
queue = triage.coverage_holes(set(holes), {k: v["text"] for k, v in items.items()})
print(queue["count"], len(queue["sample"]), f"{queue['count'] / len(items):.1%}")
print(queue["sample"][0]["id"], queue["sample"][0]["text"])
```

```text
7 7 11.7%
q054 Can I pause my subscription for two months while I travel
```

`coverage_holes` 只返回两个字段：`count` 与 `sample`。这个形状本身有话说。

**第一格是分母**：`7` 后面必须跟 60。11.7% 说的是"这一轮里有多少请求无类可归"，不是一个抽象条数。同样 7 条，在 60 条样本里是 11.7%（新类候选），在 600 条里是 1.2%（长尾噪声）。条数不说话，比例说话。

**sample 按 id 排序，不按重要性**。这是为了重跑可比：换人、换天重跑，顺序不变，两次输出的差异只能来自数据。队列要排序，排在 id 前面的东西必须是你写下来的判据，不是函数的默认。

**函数不做主题归并，因为它做不了**。7 条原文是七种说法——pause、skip、hold、suspend、temporarily stop——说的是一件事："在不取消的前提下暂停"。归并只能人做，做完要落成一句能判的类目定义：用户明确要求暂停、跳过或延后订阅（或某次配送），且不要求取消。

排队按三条判据，顺序不能换：

1. **够不够量**。第 14 章要求每个类至少有 3 个不同条目撑（`MIN_PER_CLASS = 3`）。7 条够一个类，不够两个：按主题拆成"暂停／挂起"与"跳过某次配送"是 5 条与 2 条，后者低于下限，验收会挂；而且两个新类一出现，它们的边界立刻要再判一次（第 5 章的判据：接近一比一的类目对要合并）。所以加一个类，不加两个。
2. **会不会吃掉现有的类**。看 A 在这六条上的答案：account、account、billing、other、billing、product，散在四个类里。现有类已经在抢这批条目，加类不是发明需求，是把"抢"变成"归位"。反过来，只把 billing 的判据写宽到"涉及订阅费用"，这 7 条会被 billing 吞掉，而暂停与钱无关的那一半仍然判错。
3. **哪些旧条目会改判**。这是下一节要结的账：加一个类会改掉每份旧答案的边界，不只是这 7 条。

`q050` 是七个之外的第二个候选：原文只有"电池一小时耗尽"这一句，质量缺陷是明确的，保修责任是推断、原文没写；六个类里没有一个是它，但答案键没把它记成 unlabelled。这类条目进队列时标"读出来的"，与"答案键记的"分开，否则分母会被悄悄放大。

新类写进码本时，判据与边界要一起写。判据是上面那一句；边界要写清与 delivery（跳过某次配送）、billing（暂停期间是否计费）的关系，以及"取消"仍是另一件事——否则新类会扩张成"任何订阅相关请求"，7 条变成一个谁也判不开的桶，而每条都要重判边界。

## 标签冲突：按对计数，不按条数

"标签冲突多就先写优先级"是对的，但它的前提常被跳过：冲突要多到同一个类目对上。这一轮 7 条冲突落在 7 个不同类目对上，每对一次（`precedence_candidates` 里全是 x1，第 5 章）。一对只出现一次，可能是笔误、判错、也可能是真边界——一条实例分不开这三种。

所以这一栏的产出不是规则，是触发条件：同一个类目对在下一轮再出现至少一次、来自不同条目、两侧都能说出各自判据时，才写下"Y 的判据成立时不许用 X"。这一轮写 0 条规则不是失败，是这一栏的正确读数；错的是不写下来，下一轮再从零想一次。

计数单位是"对"而不是"条"，这一点比数本身重要。按条计数，7 条冲突会读成"冲突很多，该写规则了"；按对计数，7 条落在 7 对上，读成"每一对都只有一条证据"。同一天的数据，两个读法导出相反的动笔决定。所以 `precedence_candidates` 的输出列的是对，不是条目——函数的形状就是判据。

这一栏的交付物于是有三种合法形态，只有第一种是"规则"：

| 形态 | 什么时候 | 这一轮 |
|---|---|---|
| 写下的优先级 | 同一对 ≥2 条、来自不同条目 | 0 条 |
| 触发清单 | 同一对只出现一次 | 7 对全进清单，条件是第 5 章那三条 |
| 找人 | 答案在原文里没有落点 | 2 条（q036、q037） |

一行"0 条规则 + 7 对触发清单 + 1 个新类候选 + 2 处找人"就是这一轮交付物的核心。它不是分数，但它比分数有用：下一轮开始时，你知道动笔的条件是什么，而不是重新争一次"要不要加规则"。

完整的交付物是五行，少一行，报告就退回成一个数：

1. 弃权统计：三码各几条，带分母，带 `uncoded` 的条数；
2. 覆盖队列：条数、比例、归并后的新类判据一句、边界一句；
3. 优先级或触发清单：写了几条，为什么是 0；
4. 重标决定：换不换样本、排除集里有什么、这一轮定位是盲测还是校准；
5. 版本处置：旧标签重标还是保留，写在数据集卡的哪一行。

把五行的内容填进一张表格，比写一段"本轮质量总体良好"费力得多，也难蒙过去得多。

## 改完码本之后

三件事同时发生，缺一件就不可比。

**一，旧答案不能混算。** 这批答案的 `codebook` 字段是 v1。码本升到 v2 之后，同一个目录里放着 v2 的定义和 v1 的答案，验收直接拒绝。把 `codebook.json` 的 `version` 改成 `v2` 再跑一次，通过数从 7 掉到 6，多出来的是这一行：

```text
[FAIL] codebook version pinned  sheets ['v1'], codebook.json v2 — sheets and codebook disagree
```

它不拦人，只让"混着算"没法悄悄发生。

**二，同一批题不许再当盲测。** 重标是校准轮：三个人读过这批题、讨论过其中七条、记得自己上一轮写过哪个类，测出来的是记忆。机器能拦住一半——`sampling.draw` 的 `exclude` 是排除集，重叠直接抛错，不是悄悄换一条：

```python
import sys
sys.path.insert(0, ".")
from pathlib import Path
from aam import io, sampling

items = io.load_items(Path("data/fixture/round-1/items.jsonl"))
rows = [{"id": k, "stratum": "s"} for k in sorted(items)]
sampling.draw(rows, {"s": 10}, "stratum", seed=7, exclude=[r["id"] for r in rows])
```

```text
ValueError: stratum 's': 10 burned id(s) re-issued, e.g. ['q001', 'q003', 'q018']
```

`draw` 没有把撞上的 id 过滤掉，而是 assert。理由是过滤会改变你报出去的分层比例：被换掉的那一条本来属于某个配额，悄悄补一条，配额就变了，而表上还是那个数。

**三，改码本就改了被测量的量。** 加一个 pause 类之后，那 6 条从"不可统计"变成"可统计"，分母变了，v2 的 κ 与 v1 的 κ 不是同一把尺子。v2 的数不能支持 v1 的结论，反过来也一样。

旧标签有三条路，选一条写进数据集卡（第 14 章）：

1. **重标**：拿得到人力就重标全量，旧答案归档为 v1，两份不并表。
2. **只升不回填**：旧标签保留，卡上写明"v1，无 pause 类，7 条 unlabelled"。任何用到这份数据的模型都得知道那 11.7% 不在里面。
3. **局部回填**：只重标受影响的 7 条及其邻居，卡上写"v1 + 7 条 patch"。

三条都不做，等于让下一批人拿 v2 的码本去读 v1 的答案，而他们不会知道。

## 这一章不能证明什么

改完之后的一致性不能回头支持改之前的结论：改的是被测量的量，不是误差。

## 本章小结

1. 低分是分诊单，不是判决：17 行要分到六个出口，六个出口的修法互不替代。
2. 弃权的三个码里只有 `ambiguous` 指向定义；这一轮 10 条弃权里 6 条 uncovered、4 条补码后应是 2 missed + 2 ambiguous。
3. 码是断言，可以用另外两人的答案反驳：6 条 uncovered 站得住；4 条事后补的码与另外两人的一致答案全部冲突，重读后只有 2 条真是 ambiguous。
4. 两栏各有自己的计数单位：覆盖漏洞按比例（7/60 = 11.7%，够一个类不够两个），冲突按类目对（7 条落在 7 对上，产出是 0 条规则加一张触发清单）。
5. 改码本就改了被测量的量：旧标签要么重标，要么在数据集卡写明版本；混着算出来的系数没有分母。
