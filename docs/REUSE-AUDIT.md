# 只读梳理 · 2026-12-04

## 界面

旧站 `public/style.css` / `public/app.js` / `src/page.html`：深绿 spotlight、浅底卡片、方向筛选、时区显示、收起已截止、唯一关注、届次详情、来源更新记录。PaperPilot `web/conferences/` 将这些移入 Shadow DOM，关注改为账户存储，增加独立评级与近五届主会录用率。独立站无需 Shadow DOM；此次沿用色彩、布局与卡片，详情改为可直接链接的静态页面。时区切换、录用率趋势留待有核实数据后接入，原型未展示伪造倒计时。

## 投稿规则

`web/conferences/logic.mjs` 已原样复用，测试一并移植：仍可首次投稿的较近届优先；只公布会期的新届不替换旧届 CFP；强制摘要注册之后的全文、获邀全文不进入默认可投稿重点区；唯一关注跨届保留；日期只有日粒度时，按跨民用时区区间判断，不虚构时刻。用户关注优先，其他按首次截止排序，评级不参与排序。

`paperpilot/conference_update.py` 的 validated_editions 对每个字段核对官方原文、会议名/年份、阶段、钟点与时区。AoE 必须 UTC-12；无钟点/时区依据降为日期。结构输出错误/证据校验最多修复一次。它比仅 JSON 格式校验更强，应作为后续公共校验模块提取的基础，不能只复制前端规则就称核查已实现。

## 数据分层

| 材料 | 实际内容 | 本阶段处理 |
|---|---|---|
| PaperPilot conference_registry.json | 13 系列元信息、官网入口、起始查询年份；无截止日期 | 用作 catalog 初始清单 |
| 旧站 src/seed.json | 实际 13 系列、14 届、revision=0、updates=[]；含历史 verified 标记与日期 | 隔离为 reference，未纳入当前日期 |
| 旧 research/README.md | 写 12 系列/13 届，与当前 seed 不一致 | 以实际文件计数，记录文档漂移 |
| 旧站线上 R2 conference-catalog-v2.json | API 代码指向的线上实际目录，含 editions 与最多 60 次核查日志 | 未访问私有站、未取得，不能断言当前修订或完整历史 |
| PaperPilot 当前账户目录 | SQLite 账户存储，非源码初始清单 | 本次未读取个人账户库 |
| conference_acceptance.json | 随项目提供的主会统计快照，有来源 | 可后续单独迁移，未声称最新或完整 |
| conference_ratings.py | CCF 2026 第七版、TH-CPL 2019-08-13，独立来源/页码 | 提取已核对快照，注明未重新核 PDF |
| 新 research.json | CoRL/CVPR 2025 四篇题名检索样本 | CoRL 官方日程读取成功；CVPR 官方搜索索引可见，详情读取失败 |

“源码中标为 verified”“本次读取官方网页”“旧站线上已核实目录”是三个不同层次。当前没有取得第三类。来源缺失不得把日期清空、推算或标为官网未公布。旧站原数据未改。

## 核查流程

旧站 `app/api/catalog/route.ts` 从 R2 读写；POST 检查 baseRevision，完整目录校验，以 ETag 原子写入，冲突返回 409，日志最多 60 次。`src/updater.md` 定义周日北京时间 10:00 云任务流程，写后读回、冲突最多两次重试。API 写权限依赖原站 owner-private 边界，不能直接搬到公开站。此次没有调用该私有 API、读取令牌或沿用旧云任务。

PaperPilot `conference_sources.py` 对 HTTPS 官方域和跳转目标做白名单校验，每系列最多 6 页；`conference_update.py` 统一模型提取、原文核对和缓存；`conferences.py` 本地每周时段补查、前台任务优先，GET 不启动核查，POST 进入任务队列。缺日期与冲突保留旧届；核查期间目录变化不覆盖新资料。录用统计与投稿日期、评级目录分别管理。

GitHub Pages 后续方案：受控本地任务或 GitHub Actions → 官方来源快照 → 提取（模型须另有明确授权）→ 公共证据校验 → 与上一修订合并（保留系列、届次和日期）→ 输出候选变更 → 原子 Git 提交 → Pages 静态发布。前端只读。核查日志区分 lastRunAt 与 checked；失败记录独立于原成功日期依据。完整历史应追加保存不可变快照，不能把原 API 的最近 60 条日志称为全部历史。

## 近届方向检索样板

按会议系列、年份、题名、人工方向标签检索。论文身份来源与方向标签依据分开；主会、workshop 分开收录。2025 样本不是 2026 年末最新全量目录，也不用于趋势计数或判断领域热度。扩展时按届逐一取得官方主会目录，记录 coverage、发现/核查时间、来源、稳定 paper ID，去重并保留来源变更日志。摘要可作为后续检索输入，但此次未复制全文或推断模型效果。

来源：CoRL https://2025.corl.org/program/main-conference；CVPR 两个官方详情链接见 data/research.json。核查日期使用本次客户端日期 2026-12-04。
