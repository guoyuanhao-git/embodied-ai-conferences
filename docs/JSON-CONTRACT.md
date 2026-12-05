# JSON 样例与 PaperPilot 对接

## 当前兼容格式

`data/catalog.json` 直接采用 PaperPilot `conferences.validate` 的 schemaVersion=2，不额外套 envelope。顶层 revision 为整数；series 按稳定 id；editions 按 year 唯一；updates 保存实际核查结果。现有扩展字段 provenance 标明初始清单、未迁移线上目录及不完整历史。

每届的 abstract/paper 为带偏移 ISO 时间，或使用 abstractDay/paperDay；同一字段不可同时保存两种精度。没有可靠日期则均为 null。zone=UTC 在初始条目中只满足旧格式约束，zoneLabel 为空，不表示官方时区；界面不将其展示为官方时间。

entryKey 指首次提交入口（abstract/paper/null）；paperAudience 为 all/registered/invited。announcement 为 cfp/meeting/unverified；verification 为 verified/notlisted/failed/conflict。初始条目采用现有 notlisted + unverified + checked=null，evidence 明确“尚未核查”，不解释为已查官网但未列出。sourceProofs 未来保存 {url,field,quote}，由提取与证据校验阶段生成；日期与阶段变更不能只通过结构校验。

分类单独读取 classifications.json，不允许模型或目录导入改写。research.json 是新增独立检索资源，PaperPilot 当前尚不消费此格式。

## 读取与迁移边界

未来 Pages 下读取相对路径 data/catalog.json。PaperPilot 已有 JSON 导入入口，可将完整 catalog 提交给现有导入函数；当前没有自动拉取远端 JSON 的实现。本样例 revision=0，只验证空库导入结构；不可拿它覆盖已有账户目录。旧修订、缺系列/届次或清空已知日期应被拒绝，失败保留本地目录。

正式源切换需先导出授权取得的线上目录、保留原修订及所有届次，核对与本地已有修订冲突，设计独立 sourceId/上游修订追踪，不能简单用两个独立来源的整数 revision 判断新旧。本阶段不修改 PaperPilot 业务代码、不执行实际导入。

## 发布前检查

核实 iPPLab 仓库与 Pages 路径；迁移或明确标注旧站历史缺口；复核截止证据、分类目录授权和论文索引覆盖；确认每个可公开文件不含个人关注、账户、模型配置、密钥。执行实际 Pages 子路径与移动端检查。完成可审阅产物后再请用户确认发布；当前未创建发布 workflow。

## 本轮实现补充（2026-12-05）

当前 catalog revision=1，CVPR 2027 已通过真实官方 CFP 证据核对；其他条目仍为初始清单。上文 revision=0 描述的是初始样例。

research.json 现为 schemaVersion=2 索引清单，含 paperCount、coverage 与 shards。各 shards 为相对于 data/ 的 papers/index-NNN.json，每个文件是最多 80 个论文记录组成的数组。网页只在检索页加载分片；PaperPilot 如需研究索引，应显式实现该清单格式，现有会议目录导入不处理它。
