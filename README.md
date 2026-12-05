# 具身智能与大模型会议日程 · AI Conferences

独立的 iPPLab 会议日程。公开仓库：[iPPLab/embodied-ai-conferences](https://github.com/iPPLab/embodied-ai-conferences)；GitHub Pages 已发布：[查看网站](https://ipplab.github.io/embodied-ai-conferences/?lang=zh)。

## 本地运行

需要 Python 3.11+、Node.js 20+，运行页面无需安装第三方依赖。

```sh
python3 -m http.server 4173 --bind 127.0.0.1
```

打开 `http://127.0.0.1:4173/`。会议详情为 `conference.html?id=corl`；`research.html` 仅保留旧索引链接兼容。支持 `lang=zh/en`、`domain=embodied/foundation` 与 `category=robotics/nlp/...`，会议筛选与论文筛选状态保存在 URL，语言、时区和主题仅存当前浏览器；公共站不提供个人关注。

## 已实现

- 24 个会议系列：具身智能 / 大模型两级筛选，下设机器人、视觉与多模态等 8 个小类；强化学习、agent、仿真 benchmark、视频生成等跨类关键词检索。
- 顶部随筛选展示接下来截止的两场会议，按下一项摘要 / 全文截止排序，每场同时显示已有的两种日期。摘要截止后继续显示后续全文，明确仅已注册 / 仅获邀资格；全文截止后才归入可收起的已截止列表。ARR commitment、终稿、rebuttal 和期刊录用资格日期不参与顶部排序。日期精度不足不显示精确倒计时。
- 首页卡片默认显示近五届录用率折线图，未知项断开；卡片精简为名称、等级、关键日期和趋势。
- 独立详情页：届次选择、官方证据、投稿阶段、全部 24 个会议的近五届录用统计表；不足五届按实际届次列出，数值缺项与初步结果明确标注。
- 已截止会议默认显示，以灰色区分；可勾选“收起已截止会议”，筛选状态可分享与刷新恢复。
- 详情页按近三届概括研究侧重，不展示逐篇论文。已归纳 53 / 72 届，其余保留待核查；规则、来源口径和限制见 [研究侧重说明](docs/RESEARCH-THEMES.md)。
- 旧 CoRL / CVPR 题名索引继续兼容已有链接，已从主要导航移除。
- 中英文界面、明暗主题、手机布局、键盘焦点、可分享 URL。
- schemaVersion=2 JSON 供 PaperPilot 读取；目录分类、统计、论文索引和 `preferences.json` 主题概括各自独立。
- 官方域名受限采集、PaperPilot 原文证据校验、修订冲突检测、旧日期保护、静态构建和 CI。

## 数据边界

`data/catalog.json` 中尚无依据的条目仍为初始清单，不能解释为官网未公布。已核查条目有 checked 和 sourceProofs。旧站线上完整历史尚未迁入，源码 seed 仅保存在 `docs/legacy-seed.reference.json` 作为参考，不进入站点构建。

原有分类沿用 PaperPilot 已保存的公开来源快照。录用统计保留既有来源记录，并补充论文集前言、主席报告和官方投稿系统证据；尚未取得的统计留空。完整覆盖数、来源类型与未完成项见 [录用统计核查记录](docs/ACCEPTANCE-AUDIT.md)。新增 11 场会议的分类单独核对了相同版本的 CCF 与 TH 完整目录。分类不参与截止排序。旧题名索引的检索标签与新近三届主题概括分别维护。主题概括只基于已取得的官方录用题名，不宣称审稿偏好、录用概率或方向热度。

分类边界、新增会议证据和未完成项详见 [范围与扩充记录](docs/SCOPE-AND-EXPANSION.md)。分类依据长期研究范围，可跨大类；小类与标签不保证本届每个方向均征稿。

## 验证与构建

```sh
npm test
npm run check
python3 -m unittest discover -s tests -p 'test_*.py'
npm run build
```

`dist/` 只包含可公开的页面、assets 和 data，不包含采集证据工作区、旧 seed、文档、测试或配置凭据。

## 数据维护

```sh
python3 -m pipeline.check --series cvpr
python3 -m pipeline.research
python3 -m pipeline.apply work/reviewed.json
```

采集只输出 `work/check.json`，不会将“抓取成功”标为“日期已核实”。`pipeline.apply` 校验审阅后的候选，输出 `work/catalog.candidate.json`；核对差异后才替换公开目录。成功日期的证据与失败尝试独立保存，失败不会清空旧日期。`pipeline.research` 只更新两个指定官方 2025 目录，失败保留旧索引。

`.github/workflows/check.yml` 执行验证并上传预览构建产物。`sources.yml` 仅支持手动采集；`update.yml` 管理已授权的 DeepSeek 定时核查：每日全量日期、临近截稿每六小时、每周官方入口与论文索引、每月统计与研究侧重。密钥仅从本仓库 Actions Secrets 读取；设置 `AUTO_UPDATE_ENABLED=false` 可暂停定时核查。详见 [维护说明](docs/MAINTENANCE.md)。

## 发布与迁移

`docs/pages-workflow.yml.example` 保留早期发布模板。已启用 `.github/workflows/pages.yml`；Pages 来源设为 GitHub Actions。静态资源均使用相对路径。仓库已转移至 iPPLab，网站及数据接口统一使用 `https://ipplab.github.io/embodied-ai-conferences/`；旧 Pages 地址不会自动重定向。界面不展示 JSON 下载入口，公开数据接口保留，兼容格式见 [JSON 合约](docs/JSON-CONTRACT.md)。

觉得有帮助，欢迎在 [GitHub 给项目点个 Star](https://github.com/iPPLab/embodied-ai-conferences)，帮助更多研究者发现它。

## 来源与贡献

会议选择/排序规则、schema v2 校验、证据校验和历史统计来自用户自有 PaperPilot 模块。此次未修改 PaperPilot 或旧 embodied-deadlines 仓库，也未读取账户数据库。提交修正时请附官方链接和具体届次；不要提交个人数据、论文全文、密钥或模型登录配置。

可选浏览器回归：安装开发依赖 `npm install`，启动本地服务器后执行 `mkdir -p work && npm run test:browser`。浏览器回归包含实际目录与合成时间推进场景，检查摘要 / 全文交错排序。测试使用已安装的 Chrome 独立临时会话，不复用用户登录状态。页面语言仅切换界面与状态说明；会议名、论文题名和原文证据保留原文。
