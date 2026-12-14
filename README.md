# 标注即测量 · Annotation as Measurement

AI 数据标注的测量与验收。一本中英双语的书，配一套零依赖的代码：书里的每个数字都能用仓库里的命令复算。

*Measuring and accepting AI training data. A bilingual book with zero-dependency companion code: every number in the prose is recomputable from this repository.*

## 这本书在说什么

标注不是「打标签」，是一次测量。因此它既能被做对，也能被证伪。

书只认三种证据：**外部锚**（真值来自标注过程之外）、**盲标信度**（两个人盲标的一致性）、**独立保留集上的增益**。三者之外的一切——覆盖率、字段一致率、零违背率、精确率 1.000——都可以在一层完全没用的系统上成立。

立论的事实基础：Klie、Eckart de Castilho、Gurevych（*Computational Linguistics* 50(3), 2024）人工审了 591 篇提出文本数据集的论文，判定其中 **30%** 的质量管理只能算「不及格」，最常见的两类错误正是误用一致性指标与算错标注错误率。

## 仓库结构

```
src/zh/、src/en/        正文，同名 slug 两个语种（22 页 × 2）
aam/                    配套代码：度量、抽样、打包、分歧三分、聚合、验收
tests/                  47 个测试，含手算用例与反向对照
data/fixture/           贯穿案例（合成夹具，不是证据；见附录 D）
data/terms.tsv          术语对照
docs/OUTLINE.md         大纲与代码映射
docs/templates/         码本卡、抽样表、一致性报告、验收条款、数据集卡
scripts/                gate.py、verify.sh、build.sh、annotate-server.py、build-fixture.py、
                        accept-selftest.py、class-stats.py、probe-decidability.py、sample-size-table.py
runs/                   一次 demo 运行的记录
```

## 跑起来

```bash
bash scripts/verify.sh          # 门禁 + 测试 + 夹具 + demo + 验收双向对照 + 双语构建
python3 -m aam.run demo         # 七个关键数字
bash scripts/serve.sh           # 预览 http://localhost:8080/zh/ 与 /en/
```

环境：Python 3.11+，无第三方依赖。mdBook 由 `flake.nix` 固定；没有 mdbook 时 `scripts/md.sh` 走 `nix develop`。

## 七条命令

| 命令 | 章节 | 得到什么 |
|---|---|---|
| `python3 -m aam.run demo` | 1、13 | 七个关键数字：0.870 / 0.842 / 0.474 / 0.893 / 0.750 / 1.000 告警 |
| `python3 -m aam.run agree data/fixture/round-1` | 3、11 | 原始一致率、κ、AC1、α、区间 |
| `python3 -m aam.run triage data/fixture/round-1` | 12 | 五类分解、弃权码、优先级候选 |
| `python3 -m aam.run spans data/fixture/spans` | 6 | 严格与 ±1 字符两种边界政策 |
| `python3 -m aam.accept data/fixture/round-1` | 14 | 八条检查；此处退出码为 1（设计如此） |
| `python3 -m aam.accept data/fixture/round-1-clean` | 14 | 8/8 通过，退出码 0 |
| `python3 scripts/build-fixture.py --check` | 附录 D | 夹具未漂移 |

可选的标注页面：`python3 scripts/annotate-server.py --port 8787`（一人一 token、答案存服务端、`/status` 是唯一可信计数）。

## 状态

全部 22 页为 `outline`：论点、要点、Lab 命令、以及「这一章不能证明什么」已经落地，正文待写。门禁在 `draft` 之前不计字数，也不许章节悄悄变成 `done`。

## 许可

正文 CC BY-NC-SA 4.0（`LICENSE-BOOK.md`）；代码 Apache-2.0（`LICENSE`）。夹具随代码同许可，为合成数据，不含真实用户信息。

---

## In English

Annotation is a measurement, not data entry — so it can be done right and shown to be wrong. The book accepts three forms of evidence only: an external anchor, blind inter-coder agreement, and a gain on an independent held-out set. Everything else can be true of a layer that does nothing.

The running case is a synthetic fixture (60 support messages, 6 classes, 3 raters, one deliberately uncovered theme). `bash scripts/verify.sh` runs the gate, 47 tests, the fixture check, four acceptance negative controls, a two-rater labelling-page smoke test, and both language builds. The prose quotes no number that a command in this repository cannot reproduce.
