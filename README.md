# 标注即测量 · Annotation as Measurement

AI 数据标注的测量与验收。一本中英双语的书，配一套零依赖的代码：书里的每个数字都能用仓库里的命令复算。

*Measuring and accepting AI training data. A bilingual book with zero-dependency companion code: every number in the prose is recomputable from this repository.*

## 在线读

- 中文版：https://yusiwen.cn/annotation-as-measurement/zh/
- English edition: https://yusiwen.cn/annotation-as-measurement/en/
- 两版入口：https://yusiwen.cn/annotation-as-measurement/

每次 push 到 `main`，`.github/workflows/pages.yml` 会先在 CI 上跑一遍 `scripts/verify.sh`（门禁、47 个测试、夹具校验、验收双向对照、双语构建），通过才部署。所以在线上读到的那棵树，就是过了门禁的那棵树。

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
python3 -m aam.run demo         # 九段读数，书里所有数字的源头
bash scripts/serve.sh           # 预览 http://localhost:8080/zh/ 与 /en/
```

环境：Python 3.11+，无第三方依赖。mdBook 由 `flake.nix` 固定；没有 mdbook 时 `scripts/md.sh` 走 `nix develop`。

## 九段读数

| 命令 | 章节 | 得到什么 |
|---|---|---|
| `python3 -m aam.run demo` | 1、11、13 | 九段：0.870 / 0.842 / 0.474 与 AC1 0.893 / 0.750 与 0.967 / 多数 1.000 与告警 / DS 0.962 与平滑三行 / 245 条 / 验收两轮 |
| `python3 -m aam.run agree data/fixture/round-1` | 3、11 | 原始一致率、κ、AC1、α、区间（三行两个分母） |
| `python3 -m aam.run triage data/fixture/round-1` | 5、12 | 五类分解、弃权码、七对优先级候选 |
| `python3 -m aam.run spans data/fixture/spans` | 6 | 两种边界政策的 exact 与 agrees 两列 |
| `python3 -m aam.accept data/fixture/round-1` | 14 | 八条检查；此处退出码为 1（设计如此） |
| `python3 -m aam.accept data/fixture/round-1-clean` | 14 | 8/8 通过，退出码 0 |
| `python3 scripts/sample-size-table.py` | 9 | Wilson 与正态近似的样本量表（60/245 对 62/246） |
| `python3 scripts/build-fixture.py --check` | 附录 D | 夹具未漂移 |

可选的标注页面：`python3 scripts/annotate-server.py --port 8787`（一人一 token、答案存服务端、`/status` 是唯一可信计数；`bash scripts/test-annotate-server.sh` 用两个 rater 验它）。

## 状态

22 页 × 2 个语种全部 `draft`：22 个页面（16 章 + 前言 + 5 附录）都有完整论证、可跑命令与「这一章不能证明什么」一节。`bash scripts/verify.sh` 绿，47 个测试通过。尚未做的是逐页 `review` 签字与最终 `done`。

## 这本书没有测的东西（v1）

一本讲测量的书，最该被逐条点出来的是它自己没测的东西。下面每一条都写在正文里（列在「写在哪儿」），这里只是把它们排在一起，免得读者以为漏掉的那几项是被默认证明过的。

| 没测的东西 | 写在哪儿 | 要测它需要什么 |
|---|---|---|
| 真实系统上的一致性 | 第 1、11 章，附录 D | 一份真实（非合成）双盲轮；本仓库的 0.870 / 0.842 / 0.750 / 0.967 全是机制演示值 |
| 预标注的接受率与纠错率 | 第 8 章 | 同一批题的三臂（只有预标注 / 预标注+人工 / 纯人工），夹具里没有带预填的页面 |
| 规则臂与标注臂的增益对比 | 第 16 章 | 同一保留集、同预算、只换标签来源；仓库里没有规则臂 |
| κ 与 α 的区间 | 第 11 章，附录 B | 一个 bootstrap 实现；本书没有，那一格照写「未测量」 |
| 构念效度的统计检验 | 第 2 章 | 一个与标签不同的第二测法；四问只能答成一句可复算的话 |
| 标注单价与成本排序 | 第 16 章 | 供应商报价或自有工时实测；表里的价是「本章假设值」，未做灵敏度分析 |
| 稀有类在 245 条里的配比 | 第 9 章 | 在真实分布上跑一次分层抽样；本书给的是区间宽度推导 |
| 「专家金标其实由作者提供」这一类证据 | 第 13 章 | 一份能证明金标独立性的材料；`alarm_not_independent` 的演示是借位调用 |

规矩只有一条：正文里没测的数，标「未测量」或「假设值」，不许和测过的数长得一样。

## 许可

正文 CC BY-NC-SA 4.0（`LICENSE-BOOK.md`）；代码 Apache-2.0（`LICENSE`）。夹具随代码同许可，为合成数据，不含真实用户信息。

---

## In English

Annotation is a measurement, not data entry — so it can be done right and shown to be wrong. The book accepts three forms of evidence only: an external anchor, blind inter-coder agreement, and a gain on an independent held-out set. Everything else can be true of a layer that does nothing.

The running case is a synthetic fixture (60 support messages, 6 classes, 3 raters, one deliberately uncovered theme). `bash scripts/verify.sh` runs the gate, 47 tests, the fixture check, four acceptance negative controls, a two-rater labelling-page smoke test, and both language builds. The prose quotes no number that a command in this repository cannot reproduce.
