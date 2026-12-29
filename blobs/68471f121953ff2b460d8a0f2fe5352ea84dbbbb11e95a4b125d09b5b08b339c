---
name: cocos-game-to-english
description: "把可运行的中文 Cocos 游戏英化，保留玩法、关卡和画风。纯接 TikTok 原生 Revisit Rewards（禁自绘回访/加桌面按钮、三步引导与旧 4 接口），支持批量清理旧入口。先交中文原版试玩，完工交同版英文试玩与 H5 清单。（当前版 B10.3）"
---

中文来源游戏在可编辑工作副本一开始（原版预览见加载动画或首页即删，禁留到翻译后，COPY-01/COPY-02）彻底清除原游戏的隐私/用户/服务协议、软著/著作权/版号、健康游戏忠告/适龄提示、加载卡顿提示及任何公告（含中英文译文、开屏弹窗、按钮、勾选框、专用图文资源和等待分支）。删除协议不得写入虚假同意状态，平台自身的授权接口按实际功能保留。

首步前[带着问题试玩](../../cocos-english-pack/remake-core/references/first-play-question.md)，先复现，修后同路再走一步。首轮英文试玩按[美工验收](../../cocos-english-pack/remake-art/references/first-trial-art.md)实点本作入口、引导、广告与普通领取，核字效，修完已报问题再交链接。中文原版按阶段 1 先交。

用户说“结合最新的skill优化这个游戏的侧栏”“优化侧栏”“整改侧边栏”，直跑[重访奖励与旧入口清理专项](../../cocos-english-pack/remake-core/references/tiktok-home-growth.md#侧栏优化专项)（清除旧按钮/引导/旧4接口，纯接 `RevisitRewardService`）。

**总管本机专享版交付铁律**：本机只收不产完工交接包，最终交付一律只出 TikTok 测试包（`*_TikTok_vN.zip`）与同版预览，严禁生成 `*_完工交接包.zip`；验交接包走 `cocos-skill-director`。


# Cocos 游戏英化

仅适配反重力（Antigravity）与 Codex（排除 Cursor）。阶段 1 至 5 除阶段 3/4 交出过门禁的正式英文试玩链接等反馈外，不中途停下、不发阶段汇报、不反问停工（ART-12）。首轮美工必跑 `run_skill.py art-until-done --project <工程>` 直至 `[ART_DONE]`（见[美工入口](../../cocos-english-pack/remake-art/SKILL.md)）；编译、分包、代码、美工或回归受阻直接按[自动返修](../../cocos-english-pack/remake-core/references/execution-policy.md#当前任务中的自动返修)在工作副本修复复验；试玩链接受阻按[遇阻自修](../../cocos-english-pack/remake-core/references/user-phone-preview.md#试玩链接遇阻直接修好再交)修源码重建复验，不中途空手停下，修通发本机软件内链接，严禁打开外部 Google Chrome（PREVIEW-03/04）。

开工默认只删不加（除第 8 项）：`start_project.py` 自动落盘 `kickoff-decisions.json` 保持原系统与原画，不增可选广告/经济/皮肤；仅用户点名时用 `run_skill.py kickoff record` 登记，见[英化广告与经济](../../cocos-english-pack/cocos-game-to-english/references/english-ad-integration.md)。保留原工程、原 ZIP、存档与有效证据；版本看 `distribution-manifest.json` 与 `PROVENANCE.json`，历史见[版本历史](../../cocos-english-pack/cocos-game-to-english/版本历史.md)。

## 执行与防连坐路由

1. **首步状态机**：仅预览包直跑 `quick-preview`；仅改侧栏跑上述专项。其余任务（含单张或多张同尺寸换图与局部修脚本 bug）首跑 `python <skills>/cocos-game-to-english/scripts/run_skill.py next "<目标路径>"`（别名 `status` / `autopilot`），自动识别增量改动、刷新单图回执并走零连坐快道，锁定路由（`source_fresh` / `source_in_progress` / `handoff` / `preview_or_package_only`）与阶段（`1`～`5`），严格执行 `[EXACT_NEXT_COMMAND]`。
2. **禁伪造证据、最小修补**：不在 `docs/`、`qa/` 手写一次性测试、改账本或伪造指纹与交接清单；审查包用 `run_skill.py build-review-bundle` 生成。已复现故障核日志并在独立候选最小修补后复验，不降门槛。仅交 ZIP 时不改已装 Skill。
3. **同效预览**：预览 `*_完工交接包.zip`、测试 `.zip` 或导出目录直跑 `run_skill.py quick-preview "<路径>" --open`，自动验包体、大小写与约 5 秒首屏；本地修改跑 `next` 继承账本。
4. **首检与构建顺序**：新工程第 1 阶段跑 `native-preflight`；未完时照常生图并经同源网关看图（禁本地 OCR；无 CLI 出核对码板退 7），图留工作目录（`art-factory` 退 6），通过后复跑接图。第 3 阶段先 `web-mobile` 过中文与美工检查，再单次导出同版 ByteDance。

## 开工与共用规则

融合型小游戏实际超额时默认[保画质先给本机英文试玩](../../cocos-english-pack/cocos-game-to-english/references/composite-web-first.md)。

重访奖励按[纯新 Revisit Rewards](../../cocos-english-pack/remake-core/references/tiktok-home-growth.md#首页设计时接好两个平台入口)纯接 `RevisitRewardService`（禁自绘旧按钮/引导/旧4接口；旧工程用 `run_skill.py upgrade-revisit` 剥离；每出完一个测试包必跑 `run_skill.py sync-revisit-config --status PREVIEW` 完成真实在线推送）。

- 新中文源码运行 `run_skill.py start --input "<源码.zip或目录>" --work "<工作副本>" --route source` 解包，先交中文原版试玩再开工；已有工作副本先看只读计划，核对后加 `--apply`，见[开工调度](../../cocos-english-pack/cocos-game-to-english/references/start-project.md)。缺 Python 或引擎按[环境准备](../../cocos-english-pack/cocos-game-to-english/references/portable-environment.md)。
- `docs/checks/workflow.json` 记录 `route`：从零制作用 `source`，已完成源码与同版 ZIP 用 `handoff`（`run_skill.py start --input "<工程>" --route handoff` 核身份并写 `docs/handoff-baseline.json`）。后者先核身份、复用有效记录，不重做中文原版。旧项目按 `tiktok_finalize.py decide` 判定标准件。
- [共享执行规则](../../cocos-english-pack/remake-core/references/execution-policy.md)管增量复验、视觉交接、最终 ZIP 与计时；[浏览器规则](../../cocos-english-pack/remake-core/references/browser-testing-policy.md)管 Ego 与试玩（禁非空 `keep`/`handOff` 留窗，临时脚本走 `run_skill.py ego-run`，完必关本轮空间并核消失，CHECK-09）。**禁本地 OCR 看图**，识字与验片经 `vision_gateway.py` 按宿主同源优先或双盲核对码原生看图（ART-25）。
- 默认保留原玩法、原关数据、声音和数值，不补关；阶段 1 必判关卡模式：无尽或原生已无限循环的不动，仅有限关卡在取关入口补后半段尾循环（见[制作范围](../../cocos-english-pack/cocos-game-to-english/references/scope-and-fixed-work.md)）。用户明确要求新增玩法时另立范围并只验新增。

## 九项固定修改

适用范围与实施见[制作范围](../../cocos-english-pack/cocos-game-to-english/references/scope-and-fixed-work.md)、[入口细则](../../cocos-english-pack/cocos-game-to-english/references/fixed-entries.md)。

| 项 | 工作与结果 |
|---|---|
| 1 | 默认极简原画（`preserve_original`）：保原画、配色与布局，仅把全部中文及含中文图/按钮改为英文；按钮走 `button_bake_router.py` 三路 1:1 整图防穿模，守穿模/压扁/切割。首页禁游戏名，不留版本号或 Credits。 |
| 2 | 纯新 TikTok 原生 Revisit Rewards：禁自绘回访/加桌面按钮、三步引导与旧 4 接口；仅接 `RevisitRewardService` 查奖写盘读回后发奖并上报原生 Toast（旧按钮一律移除，领奖弹窗自动关闭）。 |
| 3 | SFX、BGM 独立开关、十格与实时百分比，立即生效并持久保存；按固定入口的 AUDIO-01 核实际输出。 |
| 4 | 删除分享、更多游戏、联网排行榜；核心分享奖励改激励视频，局内本地名次按固定入口的例外保留。 |
| 5 | 修复真实的点击、触摸和操作缺陷，保持玩法。 |
| 6 | 结算双倍可选。已接入时核 Watch Ad x2 与下方一行可点的免费 Claim；未选时保留原结算流程。 |
| 7 | 失败续玩可选。已接入时检查完整观看后恢复本局。 |
| 8 | 局内至少 2 个不同激励入口，不够就补（AD-08，复活/结算不算）；其余只删不加，点名才走[父子级选择](../../cocos-english-pack/ad-boost/references/hierarchical-choices.md)。 |
| 9 | 每个模式关内有暂停/设置入口，暂停窗含 Continue、Restart、Home；开窗时计时、物理和生成暂停。复用平台页面与原版暂停函数。 |

## 五阶段

中途问进度走 `run_skill.py status <工程>`，逐项给标题、原结果与待处理项后继续。启动或运行时复测按[原账本的逐项计划](../../cocos-english-pack/remake-core/references/incremental-checks.md#浏览器与制作写包使用相同计划)，修正 `scope_required` 指出的实际依赖后再续跑。首轮总审只建立一次实际覆盖，失败后接续已有记录，按真实依赖补对应项。每次交正式试玩写明首轮美工结果或未覆盖范围，出链速度不做通过依据。

| 阶段 | 现在做什么 | 细节 |
|---|---|---|
| 1 盘点 | 跑 `run_skill.py next` 锁定路由并安全接收原版。新中文工程先构建或沿用原始 Web，实际开局并后台保活中文原版手机试玩服务（写入记录，随正式英文试玩同条附上对照），不等回复，按本轮原话直记 `kickoff record` 后继续开工准备与内部 Native 首页进关验证。列中文素材、实际页面、平台、存档、声音与奖励待办。 | [盘点与原版试玩](../../cocos-english-pack/cocos-game-to-english/references/workflow-stage-1.md) |
| 2 修改 | 完成九项固定修改。先定英文内框、字符集、显示槽和共享用途，首件接真实页面确认后再批量生成；改完跑 `run_skill.py stage2` 单写者静态排雷与接图闭环。 | [制作与接入](../../cocos-english-pack/cocos-game-to-english/references/workflow-stage-2.md) |
| 3 英文试玩 | 构建 `web-mobile` 并完成美工和中文专项。重编先跑 next，按需补查中文。执行 review_art_check.py 完整总审并逐项处理 ART_REVIEW 复核清单（缺采集先补证，几何提示不得直接改图或放行），再单次构建同版 Native；核实启动、输入和候选身份后交第一个正式同版试玩＋H5 清单。 | [候选与试玩](../../cocos-english-pack/cocos-game-to-english/references/workflow-stage-3.md) |
| 4 反馈 | 同批反馈一次改完，按单端 Web 复验后再补同版 Native；只补变化影响的页面与检查。新链接绑定新候选；同事交接或已交付局部返工按增量基线处理。 | [反馈与返工](../../cocos-english-pack/cocos-game-to-english/references/workflow-stage-4.md) |
| 5 核包交付 | 用户确认后只读核功能、平台、中文与包体覆盖，跑 `prepack` 与 `build-review-bundle`，只补这些范围的缺项并复用有效记录；不执行美工或静态视觉布局检查。最终写包与重新读回 ZIP 查体积和分包，同条回复交 ZIP、可用试玩与本版 H5。 | [补缺与交付](../../cocos-english-pack/cocos-game-to-english/references/workflow-stage-5.md) |

**“最后全量测试”只指第 5 阶段的功能、平台与包体验证，不回跑前置美工**；已交正式试玩后美工阶段不倒退，细则在第 5 阶段页。

试玩、广告接入、反馈 `stage2` 和预检共用[同一阶段规则](../../cocos-english-pack/remake-core/references/check-stages.md)。原画风适用标签不代表用户新增了视觉返工范围。

## 每轮制作回收问题

按 [RSI 迭代流程](../../cocos-english-pack/cocos-game-to-english/references/rsi-workflow.md) 记录本轮 Skill 和候选身份，随制作留复现证据，并按已变输入选择主风险及适用的历史盲区。先以触发机制判断项目、版本或平台分支、共享检查三个层级。通用修复进入下一版隔离候选，用不同输入和健康对照核实适用范围，再从已有责任节点生效。制作与交付沿用现有检查账本。

## 按需读取

- 第一轮美工：[美工入口](../../cocos-english-pack/remake-art/SKILL.md)、[Codex 多进程并发美工流水线](../../cocos-english-pack/remake-art/references/codex-concurrent-art-pipeline.md)、[英文界面重建](../../cocos-english-pack/cocos-game-to-english/references/english-ui-rebuild.md)、[分数与奖励行](../../cocos-english-pack/cocos-game-to-english/references/score-reward-production.md)。采集先按[少返工的制作与采集](../../cocos-english-pack/remake-art/references/art-iteration-workflow.md)合并路线并判定旧图能否沿用；首件不代替其他真实状态。
- 广告按[英化模式](../../cocos-english-pack/ad-boost/references/localize-mode.md)和所选板块实施，**激励广告播完强制自动关窗**。新 TK 包按[展示开关](../../cocos-english-pack/remake-ads/references/ad-display-switch.md)默认开启，核远端源、入口、已赚取权益与免费路径。
- SDK 回退：[固定顺序](../../cocos-english-pack/cocos-game-check/references/tiktok-fixed-adaptation.md#tiktok-sdk-fallback)开工、适配及 Native 交付必检，适用全部新旧游戏。
- 手机布局兼容：涉及胶囊、安全区、窄屏或触摸的新增界面与局部修复，按[五视口布局与触摸复验](../../cocos-english-pack/remake-core/references/tiktok-mobile-layout-compatibility.md)记录同版基础、失败对照及浏览器/真机证据；不扩大已授权范围。
- 平台：按 [TikTok 固定适配](../../cocos-english-pack/cocos-game-check/references/tiktok-fixed-adaptation.md)读当前阶段小节，标准件由脚本安装；报错再读细节，不开工全读。
- 用户试玩交接：[真实鼠标检查](../../cocos-english-pack/remake-core/references/real-mouse-preview.md)、[Ego 倍速全场景遍历](../../cocos-english-pack/remake-core/references/ego-full-sweep.md)。中文原版、英文试玩、重开和最终交接都保留真实鼠标开局及代表操作门禁；正式英文试玩前在同版 `web-mobile` 跑通 `full-sweep` 落盘回执，纯换图零连坐复用。
- 反馈与交付：[返工交付](../../cocos-english-pack/remake-core/references/returned-art-delivery.md)、[人工画面清单](../../cocos-english-pack/remake-core/references/manual-visual-review.md)、[同页 H5](../../cocos-english-pack/cocos-game-to-english/references/playtest-h5.md)。
- 计时与协作：[阶段与节点计时](../../cocos-english-pack/cocos-game-to-english/references/phase-timing.md)、[并行分工](../../cocos-english-pack/cocos-game-to-english/references/parallel-production.md)、[源工程排雷与单通道极速流水线](../../cocos-english-pack/cocos-game-to-english/references/raw-game-conflict-shield.md)。美工工厂与广告生图共用同一整机锁，默认和上限为 15；主线程统一构建和交接，任务少时不用子 Agent。
- 首轮默认极简原画 `preserve_original`（保原画与布局，跳过主页稿，按钮走 `button_bake_router.py` 1:1 整图防穿模，只查零中文与穿模/切割）；点名重绘切 `--art-mode art_redesign` 再读[优化主页图](../../cocos-english-pack/cocos-game-to-english/references/art-first-round.md)。
