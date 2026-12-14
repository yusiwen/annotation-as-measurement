<!-- status: draft -->

# 附录 E　怎么跑这本书的代码

> **论点**：书里每个数字都该有一条命令、一段能对着看的输出、一个能进 CI 的退出码；但命令全绿只说明结构没坏，不说明内容对。
>
> **本章交付**：一张十四条命令的表（命令 → 章节 → 你该看到什么）、环境上的两个坑、以及门禁红了之后的读法。

## 这一章讲什么

三条命令就能看到全书：`aam.run demo` 出九段读数，`bash scripts/verify.sh` 出全书验收，`bash scripts/serve.sh` 出双语站点。剩下的命令各自对应一章，出的是那一章要用的表或那个要拦的错。

这一章把它们排成一张表，然后只讲三件表里放不下的事：环境怎么算干净、退出码怎么读、红了以后先看哪一行。读数本身不在这里重复论证——每一段输出后面都指回它所属的章节。

## 环境

Python 3.11+，零第三方依赖。`pyproject.toml` 里 `dependencies = []` 不是漏写，是约束：一个读者要先解决依赖树才能读到第一章，他就不会读到第二章。所以没有 `pip install`、没有虚拟环境的仪式，clone 下来就能跑。

两个坑，都会让你怀疑代码而不是怀疑环境。

一，**`python3 -m aam.*` 前面加 `env -u PYTHONPATH`**。仓库根目录的 `aam/` 就是一个包，`python3 -m aam.run` 靠当前目录把它放进 `sys.path`；如果环境变量 `PYTHONPATH` 里挂着另一份 `aam`（比如你另有一份 `pip install -e` 的副本），导入会落到那一份上，于是报错的行号和你手上的文件对不上，或者更坏——静默跑的是旧代码。这一章表里的 `python3 -m aam.*` 命令、以及 `verify.sh` 里跑 Python 的每一行，都带这个前缀；`scripts/*.py` 不必带，因为它们自己把仓库根插在 `sys.path` 最前面。忘了它而结果诡异，先跑 `python3 -c 'import aam; print(aam.__file__)'` 看它从哪儿来。

二，**mdbook 不在 PATH 上也正常**。构建走 `scripts/build.sh`，mdbook 由 flake 固定：`flake.nix` 的 devShell 提供它，版本随 `flake.lock` 走。本机 PATH 上没有 mdbook 时，`scripts/md.sh` 改走 `nix develop --command mdbook`，所以 `bash scripts/build.sh` 两条路都通。`book.toml` 用了 mdbook ≥ 0.5 才认的键，0.4.x 会拒绝反序列化；确切版本在 `flake.lock` 里，`md.sh` 进 dev shell 时会把 `mdbook --version` 打出来（本机跑出来是 0.5.4）。既没有 mdbook 也没有 nix 时，`verify.sh` 会一路跑到 `== build ==` 才失败——构建之前的九段仍然全部有效，因为结构、测试、夹具、验收都不依赖渲染。

## 命令表

| 命令 | 章节 | 你会看到什么 |
|---|---|---|
| `bash scripts/verify.sh` | 全书 | 十段检查加七条构建断言，末行 `verify: all checks passed`；有失败时汇总成 `verify: FAILED -> <段名>; ` 并退出 1 |
| `env -u PYTHONPATH python3 -m aam.run demo` | 1、13 | 九段读数与一条告警（下节全文）：`0.870`、`0.842`、`0.474`、`0.750`、`0.967`、`1.000` |
| `env -u PYTHONPATH python3 -m aam.run agree data/fixture/round-1` | 3、11 | 三行：原始一致率与区间、三个系数、三人 α |
| `env -u PYTHONPATH python3 -m aam.run triage data/fixture/round-1` | 12 | 五格分解、三人弃权码、七对优先级候选 |
| `env -u PYTHONPATH python3 -m aam.run spans data/fixture/spans` | 6 | 两行：`tol=0` 0.750，`tol=1` 0.967 |
| `env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1` | 14 | 八行检查，`7/8 checks passed`，**退出码 1** |
| `env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1-clean` | 14 | `8/8 checks passed`，**退出码 0** |
| `python3 scripts/accept-selftest.py` | 14 | 四行 `ok`，每行是一处破坏被对应的检查拒绝 |
| `python3 scripts/class-stats.py` | 14 | 六行逐类 `kappa / pairs / items / judgements` |
| `python3 scripts/probe-decidability.py` | 7 | 三行探针加一行 `built keys ['id', 'text']` |
| `python3 scripts/sample-size-table.py` | 9 | 四行「半宽 → n」：0.10 要 60 条，0.05 要 245 条 |
| `python3 scripts/build-fixture.py --check` | 附录 D | `fixture: 15 file(s) match the builder` |
| `bash scripts/test-annotate-server.sh` | 10 | 一行 `/status` 计数，末行 `annotate-server: ok (2 raters, every answer stays with its owner)` |
| `bash scripts/serve.sh` | 全书 | 两次构建，然后 `preview: http://localhost:8080/zh/  and  /en/` |

## demo 的全部输出

```console
$ env -u PYTHONPATH python3 -m aam.run demo
== the round ==
  items 60  labels 6  coverage-hole items 7

== agreement, A vs B ==
  raw 0.870  [0.756, 0.936]  pairs 54 (dropped 6)
  cohen kappa 0.842   gwet AC1 0.845   alpha (A,B) 0.844   alpha (3 raters) 0.695
  per class: billing 0.834  refund 0.936  delivery 0.878  account 0.733  product 0.877  other 0.730

== blanks ==
  {'agreed': 47, 'label_vs_label': 7, 'blank_left': 0, 'blank_right': 6, 'both_blank': 0}
  abstentions: a {} uncoded 0; b {'uncovered': 6} uncoded 0; c {} uncoded 4

== disagreement triage ==
  label-vs-label 7  precedence candidates 7
  top pairs: ['account', 'other']x1  ['billing', 'delivery']x1  ['account', 'product']x1

== the kappa paradox, hand-built ==
  n 50  raw 0.900  kappa 0.474  AC1 0.893

== spans (order id) ==
  strict exact 0.750  {'exact': 45, 'near': 0, 'overlap': 13, 'none': 2}
  tol=1 exact 0.750  agrees 0.967  {'exact': 45, 'near': 13, 'overlap': 0, 'none': 2}

== aggregating ==
  raters {'a': 0.943, 'b': 0.906, 'c': 0.857}
  majority 1.000  ties 2  dawid-skene 0.962
  DS-estimated rater accuracy {'r0': 0.936, 'r1': 0.9, 'r2': 0.794}
  smoothing (the prior is not free): 0.05 -> r0 0.936 r1 0.900 r2 0.794  0.50 -> r0 0.761 r1 0.724 r2 0.647  1.00 -> r0 0.627 r1 0.606 r2 0.544
  over all 60 items (holes included) {'r0': 0.835, 'r1': 0.902, 'r2': 0.784}  -- the order flips: DS is fitting the seven items nobody could code
  alarms: accuracy is exactly 1.000: the gold set is almost certainly a copy of the judged system's output

== how many to double-code ==
  245 items for a +/-0.05 interval (408.33% of this corpus)

== acceptance ==
  round-1 fails: ['no unexplained blanks']
  round-1-clean fails: []
```

`runs/demo/report.md` 是同一份文本，`runs/demo/report.json` 是同一批读数的结构化版本（第 9 章用的是它的 `plan` 段）。注意 `runs/` 是**一次运行的记录**，不是构建产物：`verify.sh` 把 demo 写到 `tmp/verify-demo/`，就是为了让记录和构建互不覆盖。所以跑完 `verify.sh`，`git status` 里不会多出 `runs/` 或 `book/` 的改动。

## 两段短输出

`agree` 的三行，是第 11 章整章的入口：

```console
$ env -u PYTHONPATH python3 -m aam.run agree data/fixture/round-1
pair a vs b: raw 0.870 [0.756, 0.936] over 54 pairs (6 dropped)
cohen kappa 0.842  gwet AC1 0.845  alpha(pair) 0.844  over 54 pairs
alpha(3 raters) 0.695  over all 60 items
```

第三行的分母故意和上面不同：60 而不是 54。三人 α 用得上 C 的答案，A 与 B 的配对用不上；两个数放在一起，正好演示第 1 章那条「后面跟括号」的规矩。

`accept` 在两个目录上的差别只在一处检查上，其余逐字相同：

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
```

这一段的三个细节值得记：`[FAIL]` 里带的是条目 id，不是一句「数据有问题」；最后一行 `[ok]` 里带的是夹具自己的否认，说明这条检查检的是「有没有说清」而不是「说得值不值钱」；`7/8 checks passed` 之后还有八行逐条「这条检查证明什么」，这一段没贴——它在那儿是给人读的，删掉也不影响退出码。

## 退出码怎么读

| 命令 | 通过 | 拒绝 | 拒绝时打印什么 |
|---|---|---|---|
| `aam.accept` | 0 | 1 | 至少一行 `[FAIL]`，以及 `n/8 checks passed` |
| `scripts/build-fixture.py --check` | 0 | 1 | `fixture drift:` 加每处 `differs …` / `missing …` |
| `scripts/gate.py` | 0 | 1 | 类别名（`[code]`、`[length]`…）加逐条问题 |
| `scripts/accept-selftest.py` | 0 | 1 | 哪一处破坏没有被拒绝 |
| `bash scripts/verify.sh` | 0 | 1 | `verify: FAILED -> <段名>; ` |

三个容易读错的地方。

一，**`accept` 的 0 和 `--check` 的 0 不是同一句话**。前者是「这份数据能交」，后者是「这份数据和生成器一致」。一本书里两个 0 挨着出现，最容易被读成一句「都没问题」。夹具可以既通过验收、又已经漂移——只要漂移发生在 accept 不查的地方。

二，**`accept-selftest.py` 的 0 是四个「拒绝」都成立**。它做的是反向：在干净副本上每次只破一处，然后要求对应的检查必须拒绝。四行 `ok` 里任何一行变成 `FAIL`，说明有检查已经不会响了——一个不会响的检查会让它之后的每一步都汇报成功，所以它排在测试与夹具之后、demo 之前（`verify.sh` 的顺序是 gate selftest、gate、tests、fixture、accept selftest）。

三，**`verify.sh` 不早停**。`run` 把失败的段名记进 `FAILED` 继续往下跑，最后一次性打印 `verify: FAILED -> gate; build; ` 并退出 1。所以你看到的是一份完整清单，不是第一处；本地调试想看第一处，就单跑那一条命令。这个设计在 CI 里更值钱：一次修完几条，而不是修一条等一轮。

## 构建与预览

`bash scripts/serve.sh` 两件事：先 `scripts/build.sh`（同步主题资源，然后两个语种各跑一次 mdbook，输出到 `book/zh` 与 `book/en`），再 `python3 -m http.server 8080 --directory book`。换端口用 `PORT=9000 bash scripts/serve.sh`。

只用 `mdbook serve` 也行，但它只服务一个语种，页面上的语言按钮会自己禁用。机制很直白：`theme/lang.js` 把路径里正好等于 `zh` 或 `en` 的那一段换成另一个，找不到这一段就返回空、不生成链接——`mdbook serve` 从 `book/zh` 起服务，路径里没有 `zh` 段，于是按钮禁用而不是跳到 404。要检查按钮，就得走 `serve.sh` 这条从 `book/` 起服务的双语路径。

## 红了怎么读

| 症状 | 类别 | 修法 |
|---|---|---|
| `code blocks differ between editions (1 zh, 0 en)` | code | 两个语种的同一块代码不再逐字节相同；注释、空行、`$` 提示符都算内容 |
| `NNN zh units, below 3000` | length | 章低于字数带；`outline` 不计数，附录不设带 |
| `first line must be <!-- status: ... -->` | status | 状态标记必须在第一行第一字符，前面不许有空行 |
| `term '...' is missing from the page` | terms | 附录 A 漏了 `data/terms.tsv` 里的词 |
| `SUMMARY links a missing page` / `slug ... exists in zh but not en` | structure | 改 slug 必须同时改 SUMMARY 与两个语种 |
| `fixture drift: differs round-1/ann_c.json` | 夹具 | 改了夹具没跑 builder，或者跑了 builder 没提交 |
| `[FAIL] build`，日志里有 `command not found`（找的是 `mdbook` 或 `nix`） | 环境 | 装 mdbook 或装 nix；构建之前的九段不受影响 |

门禁（`python3 scripts/gate.py`）只查五类：structure、status、length、code、terms。它自己也会被验：`python3 scripts/gate.py --selftest` 造五个场景，前四个要求对应的检查必须报错，第五个要求一棵干净的树一条都不报——少了最后一条，一个「对什么都报错」的门禁也能拿到四个 ok。

## 小结

1. 环境两个字：Python 3.11+、零依赖；`python3 -m aam.*` 前面加 `env -u PYTHONPATH`，不然你可能在跑另一份 `aam`。
2. 十四条命令各自指回一章；每段输出都能在 `runs/demo/` 或它自己的终端里重放。
3. 0 的语义按命令不同：`accept` 的 0 是数据能交，`--check` 的 0 是夹具没漂移，`accept-selftest` 的 0 是检查还会响。
4. `verify.sh` 汇总而不早停，所以它的失败清单是完整的。

## 这一章不能证明什么

构建通过不代表内容正确。门禁查的是结构：两个语种的代码块是否逐字节相同、字数带、状态标记、术语表与附录 A 是否对得上、slug 是否配平。它查不了这一章开头那句论点有没有被证明，也查不了 0.842 后面有没有写分母——一个论点空转、数字没有来路的章节，只要结构完整，照样全绿。所以全绿之后还有一遍人工，就是 `REVIEW.md` 的单章七查：论点可证、数字可追、反例在场、命令真跑过、「不能证明什么」具体到能限制结论、名词首次出现带英文原词、随便删三段读者不受影响。两件都过了才算写完；只过门禁，只是一份排版正确的手稿。
