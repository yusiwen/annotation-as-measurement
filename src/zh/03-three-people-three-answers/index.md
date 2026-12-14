<!-- status: draft -->

# 第 3 章　三个人三种答案

> **论点**：第一次算一致性的目的不是拿分，而是拿到一份分歧清单；清单上的分歧几乎都能追到码本的缺口——本轮十三处里十一处——不是标注员的失误。
>
> **本章交付**：一次二十条的就地标注和标完之后看到的东西、一张五类分解、一组带分母的数字、七条冲突的成因分组，以及一条「第二轮必须换样本」的判据。

## 这一章讲什么

第一轮标注结束的那个下午，三个人把答案并排放到一张表上，通常只会发生两件事：你发现原始一致率是 0.95，于是想收工；或者你发现有七条对不上，于是开始讨论谁标错了。

这两种反应共用同一个动作：先看总数，再找人。这一章要把顺序倒过来——先分解成五类，再逐条读原文，系数留到最后算。做完之后你会看到另一张表：七条对不上的里，五条是码本没写——一条缺一个类、三条缺一句边界、一条的规则触发条件差一个词——两条是有人没看全；而那个 0.870 是剔掉六条之后算出来的，剔掉的六条里 A 与 C 全部不一致，且六条全落在无类可归的连续区间（q054–q059）。

本章的数字全部来自 `data/fixture/round-1`：60 条消息、6 个类目、三份答案（A、B、C），是合成夹具的演示值，不是任何真实系统的实测。它之所以还能当教材用，是因为它把「第一轮」压缩成了三条命令；你在自己的数据上按同样的顺序做，会看到同样的形状。

从最小的那个动作开始：标，但不先讲方法。

## 标二十条，先不看方法

规则只有一条：在任何人开口讲「这个应该怎么标」之前，标完二十条。不写判据、不讨论边界、不先看别人的答案。

```bash
python3 - <<'PY'
from pathlib import Path
from aam import io

items = io.load_items(Path("data/fixture/round-1/items.jsonl"))
for key in sorted(items)[:20]:
    print(key, items[key]["text"])
PY
```

这二十条是夹具里的前二十条，也正好是你第一轮该拿的那一批：全是收费与退款的工单，读起来不难，没有一条需要查系统。三个人各标一份：你、同事、一份独立答案。第三个人不参加码本讨论，只看码本——这一点很重要，因为他不会替你们的分类习惯找理由。

标完把三列并排，跑第二条：

```bash
python3 - <<'PY'
from pathlib import Path
from aam import io

fix = Path("data/fixture/round-1")
ids = sorted(io.load_items(fix / "items.jsonl"))[:20]
sheets = {p.stem.replace("ann_", ""): io.load_sheet(p)["answers"]
          for p in sorted(fix.glob("ann_*.json"))}
rows = [k for k in ids if len({sheets[s].get(k) for s in "abc"}) > 1]
print(f"{len(rows)} of {len(ids)} items differ across a, b, c")
for k in rows:
    print(k, "a", sheets["a"].get(k), "b", sheets["b"].get(k), "c", sheets["c"].get(k))
PY
```

输出就是标完之后的全部惊讶，一共六行：

```
6 of 20 items differ across a, b, c
q004 a billing b billing c None
q013 a refund b refund c other
q016 a refund b refund c other
q017 a refund b refund c None
q018 a other b account c refund
q019 a refund b refund c product
```

按惊讶程度排，你会依次看到四件事。

一，你和同事在二十条里十九条一致，原始一致率 0.950、κ 0.909（n=20）。这个数字会让你想收工——它比整轮的 0.870 高 0.080，而整轮的 0.870 本身已经是剔掉六条之后的结果。

二，第三个人一进来，二十条里有六条要处理：四条标签不同，两条空白（q004、q017）。那两条空白没有理由码，事后只能逐条重读，等于六条里有两条连「他为什么没答」都问不出来。

三，四条标签不同里，三条是同一件事。q013、q016、q019 上你和同事都判 refund，独立答案判 other、other、product。你们不是在六个类之间摇摆，是在同一个词上分岔——一个人偏离得这么集中，值得查一查：也许他把 refund 读成了另一个东西，不是「涉及退款的一切询问」，而是「款已经退到账」。这个读法码本里没有一句话排除，所以它是码本的缺口，不是他的失误；但要确认这件事，你需要的不是系数，是问他一句「q016 你会怎么回客户」。

限制一句：夹具里这三条是随机错标生成的（预设准确率 0.80），不是 C 的稳定读法；这一段演示的是该怎么问，不是 C 想了什么。换到真人数据上，这一步才真能读出一个人的读法。

四，q018 是唯一一条三个人三个答案的：`Only one of the two items in ORD-2081 was refunded`。你判 other，同事判 account，独立答案判 refund。三个人都读懂了这句话，三个人给了三个答案——一条消息里有两个物品，只有一个退了，而「部分完成」在这份码本里没有位置。

再把这个 0.950 放回去看：前二十条里 A 的答案只落在三个类（billing 10、refund 9、other 1），B 在 q018 上给了 account；在 A 与 B 的答案里，delivery 与 product 到第二十一条才出现。后四十条的 κ 是 0.766（n=34），和前二十条差 0.143。同一个码本、同两个人、只换了一批题。

所以第一个结论不是「我们一致」，是「我们在这批题上一致」。这句话必须写全，因为它是后面每个数字的前缀，而报告里通常只有后半句。

## 五类，不是一个数

把六十条展开，先分桶。`python3 -m aam.run triage data/fixture/round-1` 的第一行就是这张表：

| 情况 | 条数 | 这一类的修法 |
|---|---|---|
| agreed 两人判得一样 | 47 | 无 |
| label_vs_label 两人都判了但不同 | 7 | 补判据，或补优先级 |
| blank_left 左边空白 | 0 | 查左边那个人 |
| blank_right 右边空白 | 6 | 先查是不是覆盖漏洞 |
| both_blank 两边都空白 | 0 | 最危险，见下 |

五类之和 60，`agreed + label_vs_label = 54`——这 54 就是后面所有系数的分母。

为什么先分桶？因为五类的修法不同，而系数把它们压成了一个数。七条标签冲突要的是「两类都符合时谁赢」，六条空白要的是「这一类到底存不存在」，而两边都空白要问的是「判据是不是根本读不懂」——这一轮是 0 条，所以这第三种诊断用不上，但栏位得留着。这几种病不是一个 0.870 能治的。

`both_blank` 单列一栏，因为它长得像一致：在朴素实现里那一行是 `None == None`，为真，于是记一次一致。本轮它是 0，但这个 0 是运气不是设计——A 答满了全部 60 条。如果 A 也看出那六条没有类可归（一个人能看出的漏洞，另一个人多半也能），两边同时弃权，同一批数据在「空白算一致」的口径下就是 53/60 = 0.883；如果剩下 54 条全一致，这个口径会一路填到 1.000。第 1 章那个「两人各跳一半、跳的是同一半、一致率 1.000」就是这么长出来的。

要判断一个实现有没有这个毛病，不用读代码，看它印出几栏。只印「一致／不一致」两栏的实现，`both_blank` 是看不见的——它不是一个偏低的数，它是一个没有的数。分解的第一个用处，是让零变成可检查的零。

顺带说一句为什么是三个人而不是两个。两个人一致的时候，你分不清那是「都对」还是「错得一样」，这正是一致性与正确性之间的那道缺口。第三个人给一个不同的答案，至少证明这不是唯一读法：本章三个人三个答案的三条（q018、q050、q060）全靠第三份答案才现形——只有你和同事的话，q018 只是「你判 other、他判 account」，两个人各执一词，谁也没法说这题有两个可辩护的答案。代价在系数上：两个人用 κ 就够，三个人得换 α，两个数不同分母，不可比（第 11 章）。所以第三份答案的价值不在提高分数，在于把「唯一读法」这个假设打掉。

## 0.870 和 0.842，各自的分母

```bash
python3 -m aam.run agree data/fixture/round-1
```

```
pair a vs b: raw 0.870 [0.756, 0.936] over 54 pairs (6 dropped)
cohen kappa 0.842  gwet AC1 0.845  alpha(pair) 0.844  over 54 pairs
alpha(3 raters) 0.695  over all 60 items
```

第一行：原始一致率 0.870 是 47/54；方括号是 Wilson 区间，半宽 0.090——六十条的数据，小数点后第一位在 7 与 9 之间还没定，第二位更不用谈。

第二行：κ 0.842 用的是同一个 54 对，换的只是「扣掉机会一致」这一步；AC1 0.845 与 α 0.844 也在 54 对上，三个数差不到 0.003。

第三行是另一个分母：三个人、全部 60 条、α 0.695。它和第二行不可比，不许写进同一个句子。这两行并排，是 `agree` 命令有意做成的形状：每一行自己带人数和条目数。

这一节只留一句本章要记住的规矩：**每个系数后面跟一个括号，写清 n、排除了几条、几个人、哪一对**——κ 0.842（n=54，排除 6 条空白，a×b）。写不出来，说明这个数字来路不明。

## 被排除的六条，全在七个漏洞里

现在回到那六条空白。第三条命令把计数和覆盖漏洞放进同一次运行：

```bash
python3 - <<'PY'
from pathlib import Path
from aam import io, triage

fix = Path("data/fixture/round-1")
ids = sorted(io.load_items(fix / "items.jsonl"))
sheets = {p.stem.replace("ann_", ""): io.load_sheet(p)["answers"]
          for p in sorted(fix.glob("ann_*.json"))}
print(triage.split(sheets["a"], sheets["b"], ids)["counts"])
holes = [r["id"] for r in io.read_jsonl(fix.parent / "keys" / "round-1.truth.jsonl")
         if r["truth"] == "unlabelled"]
dropped = [k for k in ids if sheets["a"].get(k) is None or sheets["b"].get(k) is None]
print(f"holes {len(holes)}  dropped {len(dropped)}  dropped that are holes {sum(k in holes for k in dropped)}")
PY
```

```
{'agreed': 47, 'label_vs_label': 7, 'blank_left': 0, 'blank_right': 6, 'both_blank': 0}
holes 7  dropped 6  dropped that are holes 6
```

七个覆盖漏洞，六条被排除，六条全在漏洞里。

这七条问的是同一件事，七种说法：`Can I pause my subscription for two months while I travel`、`I want to skip the next three deliveries`、`Is it possible to suspend the plan instead of cancelling it`、`Please hold my subscription until September`、`I would like to pause the monthly box, not end it`、`Can the subscription be put on hold for one billing cycle`、`How do I temporarily stop deliveries without losing my discount`。码本 v1 的六个类里没有「暂停」，而 other 是兜底——拿兜底去接一个明确要求动作的请求，等于把这个需求藏起来。

B 在这六条上弃权，并给了理由码 `uncovered`，所以这六条事后可统计。A 与 C 没有弃权：A 判了 account、account、billing、other、billing、product，C 判了 other、product、delivery、account、other、delivery。六条，六次不一致，一次都没撞上。

这是本章的转折。0.870 是在剔掉这六条之后算出来的，而这六条是这一轮里两个没有弃权的标注员从头到尾没一致过的一段连续区间。被「排除空白」顺手拿掉的，不是噪声，是争议最大的那部分；而且没有任何提示：报告上写的是 0.870，不是 0.870（剔掉的那六条全是一个没人定义的类）。

第七个漏洞条目 q060 还留在分母里，因为 B 没有弃权，硬把它判成了 billing。这一条上三个人给的是 product、billing、delivery。同一件码本没有的事，落在两个标注员身上会长成两种形状：一个人弃权，可统计、会被排除；一个人硬塞，不可统计、留在分母里、还降系数。第 12 章会把这两种形状做成三分法。

## 七条冲突，四种成因

七条标签冲突，逐条读原文再分堆。`triage` 会把七对全部印出来，每对附一个例子；七对并列，各出现一次：

| 条目 | 原文（截断） | A | B | C | 成因 |
|---|---|---|---|---|---|
| q018 | Only one of the two items in ORD-2081 was refunded | other | account | refund | 规则差一个词 |
| q028 | … can it be expedited | delivery | billing | delivery | 边界没写 |
| q036 | My account was locked after three attempts … | account | product | account | 找不到落点 |
| q037 | The app logged me out on every device … | account | refund | account | 找不到落点 |
| q040 | Someone changed my password, I did not receive a notification | delivery | account | account | 边界没写 |
| q050 | The battery in ORD-4380 drains within an hour | billing | other | product | 边界没写 |
| q060 | How do I temporarily stop deliveries without losing my discount | product | billing | delivery | 缺一个类 |

**缺一个类的一条（q060）**：q060 是暂停订阅的第七条，溢到标签空间里来了。三个人三个答案，三个答案都能从原文里找出理由——这正是覆盖漏洞的标志：不是有人错了，是三个人的「最接近」各自不同。

**边界没写的三条（q028、q040、q050）**：码本里关于 delivery 的文字只有一条优先级——「complaint is about arrival, not the item」；q040 的 delivery 指的是「通知没有送达」，arrival 能不能扩到通知送达，没人写过。q028 的 expedite 是催单，码本里连这个词都没有。这两条是词的边界。q050 是另一层：原文只有一句「电池一小时耗尽」，判 `product` 站得住，但 `product` 与 `billing` 之间没人写过「什么时候算商品缺陷、什么时候算收费争议」，于是三个人各取了不同的「最接近」——billing、other、product。它不是漏洞条目（漏洞是 q054–q060 那七条暂停请求），是一条没人写过的类间边界。

**规则只对了一半的一条（q018）**：码本 v1 第一条优先级是「billing before refund when the message asks about a charge that was not refunded」——它管「没退」，而这条是「退了一半」。规则在，触发条件差一个词；再加上 A 用 other 收尾，规则根本轮不到被调用。

**找不到落点的两条（q036、q037）**：q036 的原文里没有任何 product 的词，q037 里没有任何 refund 的词。这两条上同事给了一个在原文里无迹可寻的答案——这不是码本的问题，是这一轮里仅有的两处该找人的地方。

分完堆，有件事比分组更值得看。码本 v1 写了三条优先级（billing 先于 refund、delivery 先于 product、account 先于 billing），而七条冲突的对是 other×account、billing×delivery、account×product、account×refund、account×delivery、billing×other、billing×product。三对规则，七对冲突，交集是零。

这不是巧合，是优先级规则的通病：它们被写成「哪一类先」的形式，而实际发生的冲突落在另一些类之间。写规则的人脑子里先有了「billing 和 refund 容易混」，现实给的是「account 和 product 容易混」。还有一层：这七对没有一对重复，每对只出现一次（`precedence_candidates` 里全是 x1），所以「按频次排序该先写哪条」在这一轮根本没有可排的东西——七条并列第一。清单的作用于是从排序变成了分组。所以第一轮的交付物不是「再加一条优先级」，而是一张按原因分的表：哪两条缺一个类，哪两条缺一句判据，哪一条规则差一个词，哪两条是人。

至于怎么分堆，操作标准只有一句：**这个答案能不能在原文里找到落点**。找得到，说明码本给了两个入口，改码本；找不到，说明这个答案在原文里没有落点，找人。按这一条，七条冲突里五条归码本、两条归人；加上六条空白全部归码本，十三处要处理的行里，十一处是码本。

这个分法有它的粗糙处：q028 的 billing 未必完全无据（加急多半要收费），q036 的 product 也能勉强辩一句「他说的是 App」。我把这两条记在人这边，因为它们的答案在原文里找不到对应的名词；换一个读者可能把 q028 记在码本这边。分组是读完原文的判断，不是测量，这也是为什么后面必须把它写成规则，而不是留在某个人脑子里。

## 第二轮换样本，不换题

改完码本，下一个冲动是在同一批题上重标一遍，看新的 κ 有没有上来。

不能。同一批题重标是校准轮（calibration round），不是盲测。三个人已经读过这批题、讨论过其中七条、记得自己上一轮写的是哪个类；测出来的不是「新判据能不能被执行」，是「他们记不记得上一轮的答案」。第 10 章的盲法靠一人一页、答案存服务端，重标同一批题时这个隔离在物理上已经不成立。

第二轮要换的是样本：

一，同一总体、同一配额重新抽，条数按第 9 章算，不要沿用本轮。±0.05 的区间需要 245 条，是本轮 60 条的 408%；60 条买不到比 ±0.090 更窄的东西。

二，七个漏洞条目进已知集。它们已经知道无类可归，别再拿它们考人；改成定向题——「码本加了 pause 这一类之后，这七条各落到哪」，测的是新类的判据，不是信度。

三，上一轮的题进排除集，或只用于校准。校准轮的结论只能写「改过的句子两个人读得一样了」，不能写成「码本可用」。

四，第二轮报三个数，缺一个都不算：原始一致率带区间、五类分解、逐类 κ。第二轮的数字本章没有——`data/fixture/` 只有一轮，这里写「未测量」。

## 这一章的命令

```bash
python3 -m aam.run triage data/fixture/round-1
python3 -m aam.run agree data/fixture/round-1
python3 -m aam.run demo
```

`triage` 给五类分解和冲突对，`agree` 给带分母的三个系数，`demo` 把它们和别的章节的数字并排放一遍。三条都在合成夹具上跑，输出里每个数字都能在上面逐条对上。

## 这一章不能证明什么

六十条不能证明码本能推广；它只证明这 60 条上两个人读的是同一套定义——而这套定义在七个条目上根本没有定义。本章的 0.870 与 0.842 是合成夹具的演示值，不能作为任何真实系统的一致性证据。

## 本章小结

1. 第一轮的产出是分歧清单，不是分数：47 一致、7 冲突、6 条右侧空白、左空白 0、双方空白 0，五类之和 60。
2. 系数跟着分母走：0.870 是 47/54；被排除的 6 条全在 7 个覆盖漏洞里，A 与 C 在这六条上全部不一致。
3. `both_blank` 长得像一致，所以要单独一栏；只印「一致／不一致」的实现看不见它。
4. 七条冲突里五条能在原文找到落点、两条不能；三条已有优先级规则与七对冲突零交集——该改的是判据，不是再加一条优先级。
5. 改完码本重标同一批题是校准轮；第二轮必须换样本，否则测的是记忆。
