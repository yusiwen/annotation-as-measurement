<!-- status: outline -->

# 附录 E　怎么跑这本书的代码

> **论点**：一条命令出报告，一条命令验全书。

## 这一章讲什么

环境、命令、期望输出。

## 要点

1. 环境：Python 3.11+，无第三方依赖；`bash scripts/verify.sh` 一次跑门禁、测试、夹具与两个语种的构建。
2. 七条命令对应七个章节：demo／agree／triage／spans／accept／plan／build-fixture。
3. 期望输出写在各条命令后面，与正文引用逐字一致。
4. 门禁会校验正文代码块与模块逐字节相同，改代码不改正文会红。
5. `bash scripts/serve.sh` 本地预览双语站点。

## 本章 Lab

`bash scripts/verify.sh`

## 这一章不能证明什么

构建通过不代表内容正确；内容由 REVIEW.md 的冷读负责。
