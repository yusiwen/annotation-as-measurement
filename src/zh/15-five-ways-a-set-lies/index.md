<!-- status: draft -->

# 第 15 章　五个反例

> **论点**：五种假证据都能在报表上成立，每一种都有一条能跑的命令；而每条命令的能量只到它抓得住的那一格为止。
>
> **本章交付**：五条探针、五份真实输出、每一格「它抓不住什么」，以及一条新探针进 CI 时必须同时交的五件东西。

## 这一章讲什么

第 1 章回答的是「为什么会自证」——激励方向、缺的那一栏、以及五个故事各自怎么长出来的。本章不重述那五个故事中的任何一个，只做另一件事：把它们剪成一张可以照着跑的目录，每一格 = 一个症状、一条命令、一份真实输出、一句它抓不住什么。

这么分工是因为两件事的作用不同。故事让你认得出来，探针让你在别人不认的时候拿出证据。前者讲一次就够，第二次讲会让人以为你只会讲；后者可以反复用，因为它每次都吐出同一行字，而这行字可以被别人复现。

五格的形状先摆出来，细节在后面逐格给：

| 形态 | 命令 | 输出里那一行 | 抓不住 | 对应第 1 章 |
|---|---|---|---|---|
| 自标自评 | `python3 -m aam.accept <round>` | `gold provenance named` | 字段非空，不是说得对 | —（第 1 章无这一格） |
| 模型输出当真值 | `aam.run demo` | `majority 1.000` + 告警 | 金标独立而恰好 1.000 | 第一种 |
| 均值掩盖分层 | `truth.alarm_pooled_masks_strata` | `averages strata from …` | 某一层勉强能用 | —（第 1 章无分层） |
| 空白算一致 | `aam.run agree` | `54 pairs (6 dropped)` | 排除得对但排除很多 | 第四种 |
| 预标注锚定 | 无 | 无 | 仓库里未测量 | 第一种（预标注那一支） |

一张表里两格是空的，这不是排版失误。第五格在本仓库里没有命令可跑，本章会把它写成未测量并给出可测的设计，而不是拿一个演示值填上。最后一列说的是同一件事：两串清单本来就对不齐——第 1 章那五种是自证的形状，本章五格只收能跑探针的那几种，第二、第五种在这里没有独立探针。

读这张表有一个前提要先立起来：**探针的合法性来自它能开红灯，不来自它存在**。一条永远返回 ok 的检查与一条正确的检查，在报表上长得一样；差别只在有人故意把它该抓的东西放进去的那一次。本章每一格都会提到这一次。

## 一、自标自评：这个分数是谁给的

症状一句话：标签由写标签的人自己评，而报表上只有「有金标、有准确率」。句子的主语被省略了，省略的位置恰好是唯一能判断这个数用处的地方。

本仓库里这一格的探针是验收清单的第七条检查，跑起来是这样：

```bash
python3 -m aam.accept data/fixture/round-1
```

八条检查里第七条是它：

```
[ok  ] gold provenance named    self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system
```

这句话是这本书对自己每一个数字下的判决，也是这一章所有夹具数字的出处说明：合成夹具的演示值，演示机制，不测任何真实系统。

第 14 章说过，这一条是八条里最容易糊过去的：一个非空字符串就通过。本节把那一次跑出来——实现只有一行 `bool(provenance)`。把干净夹具复制一份，只改这一个字段：

```bash
mkdir -p tmp/junk15 && cp -r data/fixture/round-1-clean/. tmp/junk15/
sed -i 's/"label_provenance": "[^"]*"/"label_provenance": "x"/' tmp/junk15/codebook.json
python3 -m aam.accept tmp/junk15 | grep -E 'provenance named|checks passed'
```

```
[ok  ] gold provenance named    x
8/8 checks passed
```

八条全过，退出码 0。一份写着一个字母 `x` 的出处说明，与上面那句「不测任何真实系统」在机器眼里等价。这不是 bug，是检查的边界写在脸上：它查的是「有没有写」，不是「写得对不对」。所以这条检查的位置是对的，把它当成结论用才是错的。

它抓不住什么，具体到三条：

一，字段非空。`"x"` 能过，`"详见附录"` 能过，一份 self-authored 的金标配一句「ICD-10 官方映射」也能过。后半句比前半句危险得多，因为它读起来像是外部锚。

二，这句话与 `answers` 里实际发生了什么是否一致。同一份 codebook 里，`label_provenance` 是一句话，`answers` 是六十条判断；检查只读前者。一句写着「两位临床医生独立裁定」的 provenance，配一份单人标完的表，机器分不开。

三，版本错配。provenance 住在 `codebook.json` 里，而 codebook 会换版本。同一份报告里，v1 的 provenance 不能给 v2 的标签签字——这件事由第八条 `codebook version pinned` 管，两条检查必须一起读，单看任何一条都漏。

可执行的那一半在这句话的写法上：把 provenance 写成三段式——谁给的、n 多少、测的是哪个量。三段缺一，评审当场退回，因为缺的那一段正是读者要引用的那个数的主语。验收清单每一行下面还印着一句 `proves`，这一行是 `proves the reader knows what the numbers measure (alias resolution is not alignment)`：别名对齐不是测量对齐，一句话把这一格说完了。

## 二、模型输出当真值：1.000 是谁给的

这一格的探针是 `aam.truth.alarm_perfect`，它在 demo 里自然触发：

```bash
python3 -m aam.run demo
```

`== aggregating ==` 那一段：

```
  raters {'a': 0.943, 'b': 0.906, 'c': 0.857}
  majority 1.000  ties 2  dawid-skene 0.962
  DS-estimated rater accuracy {'r0': 0.936, 'r1': 0.9, 'r2': 0.794}
  smoothing (the prior is not free): 0.05 -> r0 0.936 r1 0.900 r2 0.794  0.50 -> r0 0.761 r1 0.724 r2 0.647  1.00 -> r0 0.627 r1 0.606 r2 0.544
  over all 60 items (holes included) {'r0': 0.835, 'r1': 0.902, 'r2': 0.784}  -- the order flips: DS is fitting the seven items nobody could code
  alarms: accuracy is exactly 1.000: the gold set is almost certainly a copy of the judged system's output
```

同一次运行里两个数：多数投票 1.000，Dawid-Skene 0.962。两个数的分母不同（51 与 53，第 13 章算过这笔账），数值本身不可比；能比的只有「告警是否触发」——一个响、一个不响。这条对照值得停一下，因为它说明告警抓的是「恰好」这个算术巧合，不是「来源」。换一个聚合器，同一个缺陷就不响了——这是坏消息：探针的灵敏度取决于你选了哪个聚合器，而你选聚合器的理由通常与来源无关。

三个直接调用把边界量出来：

```bash
python3 - <<'PY'
from aam import truth

print("1.000 ->", truth.alarm_perfect(1.0))
print("0.999 ->", truth.alarm_perfect(0.999))
print("0.983 ->", truth.alarm_perfect(0.983))
PY
```

```
1.000 -> accuracy is exactly 1.000: the gold set is almost certainly a copy of the judged system's output
0.999 -> None
0.983 -> None
```

它抓不住什么，两条，第二条比第一条重要。

一，反向情形：金标确实独立，六十条全对，也告警。这时告警是对的（「未被证明独立」），但它不区分原因，于是你没法用它来洗清自己——只能靠 provenance 那句话，而那句话的检查只查非空（上一格）。两条探针在这里是接力关系，不是替代关系。

二，阈值本身。`alarm_perfect` 的条件是 `>= 0.9999`，所以 0.999 一条不响：一份抄来的金标只要在六千条里错六条，就完全逃逸。这不是理论，上面第二行就是它返回 `None` 的实测。

还有一个数必须跟 1.000 一起报，否则「恰好」与「真的很准」在你手上是同一个数：n。六十条全对的 Wilson 区间下界是 0.940，意思是这套系统至少有 0.94；1.000 配 n=6000 是另一件事。同一句里报三个东西——准确率、n、区间——读者才有办法判断这个 1.000 是成绩还是缺陷。第四个东西是 provenance 那句话；它缺席时，1.000 一律按缺陷处理，这也正是告警选的默认假设。

## 三、均值掩盖分层：0.884 过了一切门槛

这一格需要一个构造例，因为夹具没有分层字段。构造例要简单到能口算：两种语言，拉丁字母九十条、西里尔字母十条；前者准确率 0.98，后者 0.02。

```
pooled = (0.98 × 90 + 0.02 × 10) / 100 = 0.884
```

0.884 过 0.800 的门槛，也过 0.667 的门槛，写进报告是一个让人放心的数。而其中一档基本没在工作。探针：

```bash
python3 - <<'PY'
from aam import truth

pooled = (0.98 * 90 + 0.02 * 10) / 100
print(f"pooled {pooled:.3f} ->", truth.alarm_pooled_masks_strata(pooled, {"latin": 0.98, "cyrillic": 0.02}))
print("milder spread ->", truth.alarm_pooled_masks_strata(0.94, {"latin": 0.98, "cyrillic": 0.62}))
PY
```

```
pooled 0.884 -> pooled 0.884 averages strata from 0.020 to 0.980; report the strata, not the mean
milder spread -> None
```

第二行是这条探针的边界，比第一行有用。两档 0.98 与 0.62，按 90 比 10 加权后 pooled 0.944：0.62 已经不是能用的数，探针不响。原因是它的触发条件写死成两条同时成立——最大值与最小值相差 0.3 以上，且最小值低于 0.5。它抓的是「整层死掉」，不是「某层勉强能用」。

还有三条它抓不住，前两条都是沉默型的：

一，分层变量得先存在。导出表里没有 `language` 列，`strata` 就是一个空字典，函数返回 `None`——和「分完层、每一层都很好」的返回值一模一样。这是本章最该记住的一句话：`None` 不是通过，是没查。一个把 `None` 印成「无异常」的报告，是探针在替它撒谎。

二，三层的情形。0.95、0.88、0.79 三层各三十条，均值 0.873，最低的一层比最高的一层低 0.16，探针不响，因为没有一层低于 0.5。这种形态比第一档更常见，也更容易被接受，因为每一层单看都像能用。

三，加权方向。pooled 由 n 加权，稀有层的 n 小，压不动均值；而做决策的恰恰常常是稀有层——那一层出错的代价最高，样本最少，被均值盖得最严。怎么按比例抽样会漏掉稀有类，第 9 章算过。

可执行的那一半：报分层表，不只报 pooled；每一层后面写 n；层内条目数少于十条时不报层系数，报条数。一个层要多大才够报一个系数，第 11 章在讨论门槛时给过判断依据——门槛属于系数，样本量属于层，两件事都要写在括号里。

## 四、空白算一致：dropped 后面那个数字

这一格 `aam.run agree` 已经把探针的一半印出来了：

```bash
python3 -m aam.run agree data/fixture/round-1
```

```
pair a vs b: raw 0.870 [0.756, 0.936] over 54 pairs (6 dropped)
cohen kappa 0.842  gwet AC1 0.845  alpha(pair) 0.844  over 54 pairs
alpha(3 raters) 0.695  over all 60 items
```

三个口径——排除空白 0.870、空白算不一致 0.783、空白算一致 0.883——第 11 章已经逐条算过，本章不重算（合成夹具的演示值）。本节只补它没补的那一半：`6 dropped` 后面那六个是谁。

```bash
python3 - <<'PY'
from pathlib import Path
from aam import io

FIX = Path("data/fixture")
ids = sorted(io.load_items(FIX / "round-1" / "items.jsonl"))
sh = {p.stem.replace("ann_", ""): io.load_sheet(p)["answers"]
      for p in sorted((FIX / "round-1").glob("ann_*.json"))}
hole = {r["id"] for r in io.read_jsonl(FIX / "keys" / "round-1.truth.jsonl")
        if r["truth"] == "unlabelled"}
dropped = [i for i in ids if sh["a"].get(i) is None or sh["b"].get(i) is None]
print(f"dropped {len(dropped)} of {len(ids)}  dropped that are holes {sum(i in hole for i in dropped)}")
print(f"holes {len(hole)}  holes kept because a rater forced a class {len(hole - set(dropped))}")
PY
```

```
dropped 6 of 60  dropped that are holes 6
holes 7  holes kept because a rater forced a class 1
```

第一行是这条探针真正要说的话：排掉的六条全部是覆盖漏洞。所以这不是「挑掉难看的题」，是「码本装不下的条目不进分母」——排除得对。第 11 章那三个口径里，0.870 之所以是本书采用的那一个，理由就在这里：它排除的是一类有名字的条目，不是一个更难的理由。

第二行留了一个尾巴：七个漏洞里有一个没被排除，因为有人硬塞了一个类。它不进 `dropped`，却进了分母。也就是说，60 条里有 6 条被正确地请出去，剩下 1 条以错误的方式留在里面。这一条的错误方向是抬高还是压低，取决于它塞得对不对，而探针不知道。

排除得对，还需要第二半：空白得带理由码。没有理由码的空白，排除它就没有辩护，因为你不知道你请出去的是「码本装不下」还是「这人懒得判」。round-1 恰好在这一条上失败：

```
[FAIL] no unexplained blanks    10 abstention(s), 4 without a reason, e.g. ['q004', 'q017', 'q033']
```

十次弃权，四次没写理由。这一行是 `aam.accept` 八条检查里唯一一条在夹具上失败的，而它失败得正是地方：其余七条都能在一个没人说得清为什么弃权的轮次上通过。

它抓不住什么：排除得对但排除很多。六条是 10%；如果某一轮弃权率三成、每一条都带 `uncovered`、每一条都与覆盖漏洞吻合，那么上面所有检查都会过，系数只在剩下的七成样本上成立，而那七成恰好是码本最拿手的那部分。这时正确的句子不是「一致率 0.87」，是「码本覆盖 70% 的样本，在这 70% 上一致率 0.87」。探针能算出这两个数，但报告里写哪一句，它不管。

可执行：报排除率，报排除的条数与覆盖漏洞条数之比，弃权必须带理由码。排除率超过 10% 时，系数只当下界读。

## 五、预标注锚定：仓库里没有这一格

这一格没有命令，没有输出，而这件缺席可以查。三处一起看：

```bash
python3 - <<'PY'
import json
from pathlib import Path
from aam import io, packet

FIX = Path("data/fixture/round-1")
items = io.load_items(FIX / "items.jsonl")
print("item keys", sorted(items["q001"]))
print("codebook keys", sorted(json.loads((FIX / "codebook.json").read_text(encoding="utf-8"))))
print("blocked keys", sorted(packet.BLOCKED_KEYS))
PY
```

```
item keys ['id', 'text']
codebook keys ['abstain', 'label_provenance', 'labels', 'name', 'precedence', 'version']
blocked keys ['annotator', 'answer', 'bucket', 'cluster', 'confidence', 'correct', 'gold', 'label', 'labels', 'pred', 'prediction', 'rater', 'score', 'similar', 'similarity', 'truth']
```

三行各有含义。条目只有 `id` 与 `text`，没有给模型留字段，所以「模型建议过什么」在数据里不存在。码本六个键里没有一处记模型版本，所以即便接受率存在，它也没有主语。`pred` 与 `prediction` 在 `BLOCKED_KEYS` 里，意思是这本书的页面构建器会把一个预填字段判成答案泄漏，发不出一张带预填的页面。

三处合起来，接受率在数据落地的那一刻就已经丢了，事后无法重建——这不是本仓库偷懒，是这类数据的性质：一个标签是「人自己判的」还是「人没改动一个默认值」，在导出文件里是同一个字节串。第 8 章把这件事讲透了，也给出了修法的四条界面要求。

所以这一格给的是设计，不是探针：同一批题随机分到三个臂上——只有预标注、预标注加人工、纯人工；纯人工臂不小于整批一成、每类至少五条；报接受率与纠错率，并在同一句里写清纠错率的参照是谁；第三个数是两臂对同一外部锚的准确率之差。

它抓不住什么：这一格连探针都没有，所以它抓不住任何东西。而这一格的空白本身就是结论：本章五格里四格能跑，第五格只能设计，而读者最容易把「设计好了」写成「测过了」。未测量写成未测量，比写一个演示值有价值，因为演示值读起来与真测值一样。

## 探针要进 CI

不进 CI 的探针是文档。本仓库的入口只有一个：

```bash
grep -n '^run ' scripts/verify.sh
```

```
22:run "gate selftest"   env -u PYTHONPATH python3 scripts/gate.py --selftest
23:run "gate"            env -u PYTHONPATH python3 scripts/gate.py --quiet
24:run "tests"           env -u PYTHONPATH python3 -m unittest discover -s tests -t . --quiet
25:run "fixture"         env -u PYTHONPATH python3 scripts/build-fixture.py --check
28:run "accept selftest" env -u PYTHONPATH python3 scripts/accept-selftest.py
31:run "demo"            env -u PYTHONPATH python3 -m aam.demo --quiet --out tmp/verify-demo
35:run "accept is honest" bash -c 'env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1 >/dev/null 2>&1; test $? -eq 1'
36:run "accept passes"   env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1-clean
37:run "server smoke"    bash scripts/test-annotate-server.sh
38:run "build"           bash scripts/build.sh
```

十行里有三类反向对照，形状各不相同，值得分开看。

一，门禁自检，四加一。四个构造错误加一棵干净树：

```
ok   missing en page is reported
ok   unknown status is reported
ok   short draft is reported
ok   code drift between editions is reported
ok   clean tree passes every check
```

最后一行的作用常被低估：前四行证明检查会响，第五行证明它不会对着一棵干净的树乱响。少了它，一个把每条都判错的检查也能拿到四行 ok。`verify.sh` 里这一行排在最前面，注释的意思是「一个悄悄失去报警能力的检查，会让它之后的每一步都汇报成功」。

二，验收自检，四个控制。每一个在干净夹具的副本上只破一处，断言具名检查拒收：

```
ok   codebook bumped to v9: codebook version pinned refused (1 failing check(s))
ok   declared class with no items: every class has support refused (2 failing check(s))
ok   a single sheet: two raters refused (1 failing check(s))
ok   stale id from an older packet: sheets match packet refused (1 failing check(s))
```

括号里那个计数本身是断言。破了码本版本之后应当是**一条**检查失败；如果是两条，说明这次改动碰到了别的检查，控制项测的就不再是它声称的那一件事。

三，单元测试。四十七个测试里，`tests/test_truth.py` 给每条告警配了正反两条：`alarm_perfect(1.0)` 必须不是 `None`，`alarm_perfect(0.93)` 必须是 `None`。少了后一条，把函数体换成 `return "..."` 也能全绿。

这里有一个诚实的缺口要写下来，但它不在 provenance 上。四个验收控制碰的是第 1、2、6、8 条；第 3 条由 `round-1` 加 `accept is honest` 这一对兜住；第 5 条被「声明类无人用」顺带打红（那条控制一次红两条检查）。真正没有反向对照的是**第 4 条（agreement above floor）与第 7 条**：没有哪个控制能让系数掉到线下，而第一节那个写 `"x"` 也 `8/8 checks passed` 的调用，就是第 7 条漏过去的证据。本书没有补，因为补第 7 条要先定「什么算说得对」，那件事目前没有便宜的机器判据；只查字符数或关键词的控制会让这一格看起来被守住，比缺口更坏。

## 新增一条探针时要同时交什么

五件，缺一件这条探针就是装饰。它们的分工不是仪式，每一件都对应一种已经发生过的失效。

一，一条能在旧代码上失败的测试。正例断言探针亮灯，反例断言它不亮；两个断言都要能在「没有这条探针的那一版」上红。如果测试在旧代码上也是绿的，你交的是文档，不是探针。

二，一条验收自检形的控制。在干净副本上只破这一处，断言具名检查拒收，并断言失败条数是 1。第 11 章那次「一条输出行里混两个分母」的修复留了同样的先例：修好之后仍然有人能在一次重构里改回去，所以那条测试是修复的一部分，不是附赠。

三，`scripts/verify.sh` 里一行 `run`，名字与章里那条命令逐字一致。名字对不上，半年后没人能把报告里的数字对回 CI 日志——而这一章每一格的价值都建立在「这行字别人能复现」上。

四，docstring 里一句「它抓不住什么」，与本章同一句。探针的边界不写下来，下一个人会把它当成定理用；写下来，它就是一个有已知盲区的工具，可以拿去和别的探针拼。

五，输出行必须带分母，有分母的断言要进测试。`raw 0.870 over 54 pairs (6 dropped)` 是这个形状的样板：数字、分母、排除条数在同一行。只印 `ok` 的行，半年后没人知道它当时过得多勉强。

五件里最容易被跳过的是第一件，因为它要求你先写一个会红的测试，而「会红」在提交的那一刻看不见任何收益。本章能给的唯一反驳是：你写的探针里，只有那一条会红的测试决定了它明天还能不能响。

## 这一章不能证明什么

这一页覆盖的是五种已经在 `aam/` 与 `tests/` 里留下痕迹的形态。第六种形态的探针要等第六次失败先发生，而那次失败现在既不在代码里，也不在 CI 里——本章没有任何办法告诉你它长什么样。

## 本章小结

1. 探针的合法性来自它能开红灯，不来自它存在。五格里四格能跑，第五格（预标注锚定）在本仓库里是未测量，能给的是三臂设计，不是数字。
2. 每条探针的能量只到它抓得住的那一格：provenance 只查字段非空（写 `"x"` 也 8/8 通过），`alarm_perfect` 只抓「恰好 1.000」而 0.999 就逃逸，`alarm_pooled_masks_strata` 要求某一层低于 0.5，`dropped` 计数分不出「排除得对但排除很多」。
3. `ok` 与 `None` 都不是「没问题」：`ok` 是没触发，`None` 常常是没查。分层字段不存在时，那条告警返回 `None`，与每一层都很好一模一样。
4. 新探针成套交付：会红的测试、只破一处的控制、`verify.sh` 一行、一句边界、带分母的输出。第 4 条（系数达线）与第 7 条（真值出处）在 CI 里都没有反向对照，是本书现存的缺口。
