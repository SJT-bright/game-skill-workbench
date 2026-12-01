---
name: cocos-game-to-english
description: "把可运行的中文 Cocos 游戏英化，保留玩法、关卡和画风。支持“结合最新的skill优化这个游戏的侧栏”，个人主页回访和桌面快捷方式先开三步图文引导，确认才跳转。先交中文原版试玩，完成适用制作与检查后交同版英文试玩及 H5 清单。接手源码和测试包时复用有效记录。口令“出完工交接包”汇总测试 ZIP、源码、回执与检查记录。"
---

中文来源游戏在可编辑工作副本一开始（原版预览见加载动画或首页即删，禁留到翻译后，COPY-01/COPY-02）彻底清除原游戏的隐私/用户/服务协议、软著/著作权/版号、健康游戏忠告/适龄提示、加载卡顿提示及任何公告（含中英文译文、开屏弹窗、按钮、勾选框、专用图文资源和等待分支）。删除协议不得写入虚假同意状态，平台自身的授权接口按实际功能保留。

首轮英文试玩按[美工验收](../cocos-english-pack/remake-art/references/first-trial-art.md)实点本作入口、引导、广告与普通领取，核字效，修完已报问题再交链接。中文原版按阶段 1 先交。

用户说“结合最新的skill优化这个游戏的侧栏”“优化侧栏”“整改侧边栏”，直接执行[侧栏优化专项](../cocos-english-pack/remake-core/references/tiktok-home-growth.md#侧栏优化专项)（含个人主页回访与桌面快捷方式两套引导的美术、接线、返修和实点验收；旧约定与旧回执仅供定位）。

用户说“出完工交接包”或交付外包完工游戏时，按[完工交接包](../cocos-english-pack/remake-core/references/completion-handoff.md)执行。正式交付 CLI 成功回执后自动汇总；单独补交直接用原回执与本次源码并核外层清单。


# Cocos 游戏英化

开工用 `run_skill.py kickoff record` 记录选择。失败续玩和结算双倍各自可选，缺省不新增。见[英化广告与经济](../cocos-english-pack/cocos-game-to-english/references/english-ad-integration.md)。

先确定唯一来源和工作副本，再按五阶段确定性命令流执行。原工程、原始 ZIP、玩家存档和已有有效证据保留。整包版本与指纹以根目录 `distribution-manifest.json` 为准，各子包 `PROVENANCE.json` 核同版来源；历史见[版本历史](../cocos-english-pack/cocos-game-to-english/版本历史.md)。

遇授权内故障，按[自动返修](../cocos-english-pack/remake-core/references/execution-policy.md#当前任务中的自动返修)当轮修复复验并继续；重试命令在原因修正后执行。

**美工阶段不停下汇报（ART-12）**：首轮美工到英文试玩之间只跑 `run_skill.py art-until-done --project <工程>`，按 `[EXACT_NEXT_COMMAND]` 修并复跑直至 `[ART_DONE]`，再走试玩入口；中途不汇报、不提问，只交通过美工检查的链接。见[美工入口](../cocos-english-pack/remake-art/SKILL.md)。

**试玩链接遇阻直接修好再交（PREVIEW-03/04）**：给试玩链接遇门禁拦截直接按[遇阻自修](../cocos-english-pack/remake-core/references/user-phone-preview.md#试玩链接遇阻直接修好再交)在副本修源码、重建同版复验，不中途空手停下请确认，修通发链再列阻碍；只给本机链接在当前软件内预览，严禁打开外部 Google Chrome。

## 零主观判断执行铁律

1. **首步运行自动驾驶状态机**：仅预览完工交接包或测试包直跑下方 `quick-preview`；仅优化侧栏执行上述专项。其余英化或交接修改，首条命令运行 `python <skills>/cocos-game-to-english/scripts/run_skill.py next "<目标路径>"`（别名 `status` / `autopilot`），锁定唯一路由（`source_fresh` / `source_in_progress` / `handoff` / `preview_or_package_only`）、阶段（`1`～`5`）、引擎与钱包策略；**严格执行 `[EXACT_NEXT_COMMAND]`，禁跳步**。
2. **禁伪造证据、允许授权内最小兼容修补**：不在工程 `docs/`、`qa/` 手写一次性测试、改账本脚本或手拼 `known-issue-review.json` 指纹；审查包用 `run_skill.py build-review-bundle` 生成。遇已复现的命令失败或路径兼容问题，先核日志与配置，允许只读查阅并在授权范围内对独立候选做最小修补后复验，不降门槛。要求仅交 ZIP 时只改独立副本，不覆盖安装。
3. **完工交接包真机同效预览**：仅预览 `*_完工交接包.zip`、测试 `.zip`、含包或 `game.js` 目录时，直跑 `run_skill.py quick-preview "<路径>" --open`，自动验包体、大小写与约 5 秒冷启动首屏，免拆源码逆向 `mouse-plan`；本地修改跑 `next` 继承计划与账本。
4. **接图前核 Native 能开局（不挡生图与看图）**：新中文工程第 1 阶段跑 `native-preflight`；未完成时美工照常生图并交 Gemini CLI（`visual_review_agy.py` 10 路并发，不可用切 Codex CLI）看图，禁本地 OCR、不自看，图留工作目录（`art-factory` 退出码 6），通过后原命令复跑接图。同一诊断 Native 核主包、分包、总包字节与触摸进关，同版沿用；第 3 阶段先 `web-mobile` 过中文与美工检查，再单次导出同版 ByteDance。

## 开工与共用规则

首页先按[双入口接线](../cocos-english-pack/remake-core/references/tiktok-home-growth.md#首页设计时接好两个平台入口)接通 PROFILE 与 SHORTCUT；首个集成 Native 包实点验证任务 SDK 晚到后的两条路径，零请求、错调或重复直接修、重建、复测。

- 新中文源码运行 `run_skill.py start --input "<源码.zip或目录>" --work "<工作副本>" --route source` 解包，先交中文原版试玩再开工；已有工作副本先看只读计划，核对后加 `--apply`，见[开工调度](../cocos-english-pack/cocos-game-to-english/references/start-project.md)。缺 Python 或引擎按[环境准备](../cocos-english-pack/cocos-game-to-english/references/portable-environment.md)。
- `docs/checks/workflow.json` 记录 `route`：从零制作用 `source`，已完成源码与同版 ZIP 用 `handoff`（`run_skill.py start --input "<工程>" --route handoff` 核身份并写 `docs/handoff-baseline.json`）。后者先核身份、复用有效记录，不重做中文原版。旧项目按 `tiktok_finalize.py decide` 判定标准件。
- [共享执行规则](../cocos-english-pack/remake-core/references/execution-policy.md)管增量复验、视觉交接、最终 ZIP 与计时；[浏览器规则](../cocos-english-pack/remake-core/references/browser-testing-policy.md)管 Ego 与试玩（禁非空 `keep`/`handOff` 留窗，临时脚本走 `run_skill.py ego-run`，完必关本轮空间并核消失，CHECK-09）。**禁本地 OCR 看图**，识字与验片经 `vision_gateway.py` 走 Gemini CLI（10 路并发，不可用切 Codex CLI）。
- 默认保留原玩法、关卡、声音和数值，不补关；用户明确要求新增玩法时另立范围并只验新增。

## 九项固定修改

适用范围与实施见[制作范围](../cocos-english-pack/cocos-game-to-english/references/scope-and-fixed-work.md)、[入口细则](../cocos-english-pack/cocos-game-to-english/references/fixed-entries.md)。

| 项 | 工作与结果 |
|---|---|
| 1 | 中文字符串、Label、图片字改自然英文；首轮照原画风重做按钮和图片字。句子用英文字体；LEVEL/Level/Beginner、SCORE、货币等固定词、动态数字与符号按同套画风整组做图片字与位图字。任何首页禁现英文游戏名，不留游戏名、版本号或 Credits。 |
| 2 | 首页加个人主页回访和添加桌面，原按钮不挪。各自先开引导，确认才调用平台入口；对应入口回来核资格，点击领取且保存成功才到账，不重复发奖，普通切回前台不提示。奖励与无钱包替代按货币规则。 |
| 3 | SFX、BGM 独立开关、十格与实时百分比，立即生效并持久保存；按固定入口的 AUDIO-01 核实际输出。 |
| 4 | 删除分享、更多游戏、联网排行榜；核心分享奖励改激励视频，局内本地名次按固定入口的例外保留。 |
| 5 | 修复真实的点击、触摸和操作缺陷，保持玩法。 |
| 6 | 结算双倍可选。已接入时核 Watch Ad x2 与下方一行可点的免费 Claim；未选时保留原结算流程。 |
| 7 | 失败续玩可选。已接入时检查完整观看后恢复本局。 |
| 8 | 按开工决定：`none` 不加板块；点名的板块走[父子级选择](../cocos-english-pack/ad-boost/references/hierarchical-choices.md)按 choice_plan 实施。 |
| 9 | 每个模式关内有暂停/设置入口，暂停窗含 Continue、Restart、Home；开窗时计时、物理和生成暂停。复用平台页面与原版暂停函数。 |

## 五阶段

中途问进度走 `run_skill.py status <工程>`，逐项给标题、原结果与待处理项后继续。启动或运行时复测按[原账本的逐项计划](../cocos-english-pack/remake-core/references/incremental-checks.md#浏览器与制作写包使用相同计划)，修正 `scope_required` 指出的实际依赖后再续跑。首轮总审只建立一次实际覆盖，失败后接续已有记录，按真实依赖补对应项。每次交正式试玩写明首轮美工结果或未覆盖范围，出链速度不做通过依据。

| 阶段 | 现在做什么 | 细节 |
|---|---|---|
| 1 盘点 | 跑 `run_skill.py next` 锁定路由并安全接收原版。新中文工程先构建或沿用原始 Web，实际开局后发中文原版手机试玩链接（同条附上开工决定几题），发完立即继续做开工准备和内部 Native 首页与进关验证。列中文素材、实际页面、平台、存档、声音与奖励待办。 | [盘点与原版试玩](../cocos-english-pack/cocos-game-to-english/references/workflow-stage-1.md) |
| 2 修改 | 完成九项固定修改。先定英文内框、字符集、显示槽和共享用途，首件接真实页面确认后再批量生成；改完跑 `run_skill.py stage2` 单写者静态排雷与接图闭环。 | [制作与接入](../cocos-english-pack/cocos-game-to-english/references/workflow-stage-2.md) |
| 3 英文试玩 | 先构建 `web-mobile`，合并完成本轮美工并通过中文专项、完整美工总审与真实页面复核，再单次构建同版 Native；核实启动、输入和候选身份后交第一个正式同版试玩＋H5 清单。 | [候选与试玩](../cocos-english-pack/cocos-game-to-english/references/workflow-stage-3.md) |
| 4 反馈 | 同批反馈一次改完，按单端 Web 复验后再补同版 Native；只补变化影响的页面与检查。新链接绑定新候选；同事交接或已交付局部返工按增量基线处理。 | [反馈与返工](../cocos-english-pack/cocos-game-to-english/references/workflow-stage-4.md) |
| 5 核包交付 | 用户确认后只读核功能、平台、中文与包体覆盖，跑 `prepack` 与 `build-review-bundle`，只补这些范围的缺项并复用有效记录；不执行美工或静态视觉布局检查。最终写包与重新读回 ZIP 查体积和分包，同条回复交 ZIP、可用试玩与本版 H5。 | [补缺与交付](../cocos-english-pack/cocos-game-to-english/references/workflow-stage-5.md) |

**“最后全量测试”只指第 5 阶段的功能、平台与包体验证，不回跑前置美工**；已交正式试玩后美工阶段不倒退，细则在第 5 阶段页。

试玩、广告接入、反馈 `stage2` 和预检共用[同一阶段规则](../cocos-english-pack/remake-core/references/check-stages.md)。原画风适用标签不代表用户新增了视觉返工范围。

## 每轮制作回收问题

按 [RSI 迭代流程](../cocos-english-pack/cocos-game-to-english/references/rsi-workflow.md) 记录本轮 Skill 和候选身份，随制作留复现证据，并按已变输入选择主风险及适用的历史盲区。先以触发机制判断项目、版本或平台分支、共享检查三个层级。通用修复进入下一版隔离候选，用不同输入和健康对照核实适用范围，再从已有责任节点生效。制作与交付沿用现有检查账本。

## 按需读取

- 第一轮美工：[美工入口](../cocos-english-pack/remake-art/SKILL.md)、[Codex 多进程并发美工流水线](../cocos-english-pack/remake-art/references/codex-concurrent-art-pipeline.md)、[英文界面重建](../cocos-english-pack/cocos-game-to-english/references/english-ui-rebuild.md)、[分数与奖励行](../cocos-english-pack/cocos-game-to-english/references/score-reward-production.md)。采集先按[少返工的制作与采集](../cocos-english-pack/remake-art/references/art-iteration-workflow.md)合并路线并判定旧图能否沿用；首件不代替其他真实状态。
- 广告按[英化模式](../cocos-english-pack/ad-boost/references/localize-mode.md)和所选板块实施。新 TK 包按[展示开关](../cocos-english-pack/remake-ads/references/ad-display-switch.md)默认开启，核远端源、现有入口、已赚取权益与免费路径。
- SDK 回退：[固定顺序](../cocos-english-pack/cocos-game-check/references/tiktok-fixed-adaptation.md#tiktok-sdk-fallback)在开工、适配及实际 Native 交付时必检，适用于全部新旧游戏。
- 手机布局兼容：涉及胶囊、安全区、窄屏或触摸的新增界面与局部修复，按[五视口布局与触摸复验](../cocos-english-pack/remake-core/references/tiktok-mobile-layout-compatibility.md)记录同版基础、失败对照及浏览器/真机证据；不扩大已授权范围。
- 平台：按 [TikTok 固定适配](../cocos-english-pack/cocos-game-check/references/tiktok-fixed-adaptation.md)读取当前阶段涉及的小节，标准件由脚本安装；检查报到哪项再读对应细节，不在开工重读全部手册。
- 用户试玩交接：[真实鼠标检查](../cocos-english-pack/remake-core/references/real-mouse-preview.md)。中文原版、英文试玩、重开和最终交接都保留真实鼠标开局及代表操作门禁；由试玩入口执行本次观察，不另外手动重复跑一遍鼠标门禁。
- 反馈与交付：[返工交付](../cocos-english-pack/remake-core/references/returned-art-delivery.md)、[人工画面清单](../cocos-english-pack/remake-core/references/manual-visual-review.md)、[同页 H5](../cocos-english-pack/cocos-game-to-english/references/playtest-h5.md)。
- 计时与协作：[阶段与节点计时](../cocos-english-pack/cocos-game-to-english/references/phase-timing.md)、[并行分工](../cocos-english-pack/cocos-game-to-english/references/parallel-production.md)、[源工程排雷与单通道极速流水线](../cocos-english-pack/cocos-game-to-english/references/raw-game-conflict-shield.md)。美工工厂与广告生图共用同一整机锁，默认和上限为 15；主线程统一构建和交接，任务少时不用子 Agent。
- 第一轮美工必读[美工首轮：先出一张沿用原画风的优化主页图](../cocos-english-pack/cocos-game-to-english/references/art-first-round.md)；用户要求重设计时也读它。未用板块、历史事故与维护测试非必读。
