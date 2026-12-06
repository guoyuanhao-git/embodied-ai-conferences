# iPPLab · 具身智能与大模型会议日程

[English](README.md) | **简体中文**

**网站：[https://ipplab.github.io/embodied-ai-conferences/](https://ipplab.github.io/embodied-ai-conferences/?lang=zh)**

面向具身智能与大模型研究者，集中查看投稿截止时间、历届录用统计与研究侧重，帮助你安排投稿计划。

- **找到相关会议**：按领域和方向筛选，也可搜索机器人、强化学习、智能体、多模态、自然语言处理等研究关键词。
- **掌握投稿进度**：顶部展示接下来截止的两场会议，同时呈现摘要与全文日期，并标明后续提交的资格要求。
- **筛选首次投稿机会**：选择“只看可首次投稿”，仅显示首次入口已核实且尚未截止的会议，排除仅限已注册或获邀作者的后续阶段。
- **对比投稿目标**：选择 2–3 场会议，并排查看投稿资格、截止日期、CCF 与 TH 分级、标注届次和统计口径的最近可用录用率，以及研究方向；对比结果可通过链接分享。
- **了解会议历史**：比较近五届录用率，查看投稿数、录用数与来源，浏览近三届研究侧重。
- **按习惯浏览**：支持中英文、明暗主题、时区切换和手机访问；已截止会议可收起，筛选结果可通过链接分享。

涵盖 CoRL、RSS、ICRA、IROS、CVPR、NeurIPS、ICML、ICLR、ACL 等会议，CCF 与 TH 分级并列展示。

## 页面预览

**会议总览** — 一眼查看临近截止、研究方向筛选与录用率趋势。下图以“只看可首次投稿”为例。

[![会议总览：筛选已核实且仍可首次投稿的会议](docs/images/overview-zh.jpg)](https://ipplab.github.io/embodied-ai-conferences/?lang=zh&status=first)

**会议对比** — 并排比较 2–3 个投稿目标，同时查看资格限制和统计口径。

[![CVPR、RSS 与 IROS 对比：投稿资格、截止日期、分级、录用统计和研究方向](docs/images/comparison-zh.jpg)](https://ipplab.github.io/embodied-ai-conferences/?lang=zh&compare=cvpr,rss,iros&view=compare)

**会议详情** — 查看投稿阶段、近期研究侧重，以及附有来源的历届统计。

[![CVPR 详情：投稿日期、近三届研究侧重和历届录用统计](docs/images/detail-zh.jpg)](https://ipplab.github.io/embodied-ai-conferences/conference.html?id=cvpr&lang=zh)

*截图仅作功能示例，最新日期与数据请查看网站。*

## 来源与贡献

网站定期核查会议官方来源，并在详情页提供参考链接。尚未确认的日期和统计会明确标注；投稿前请以会议官网的最新通知为准。研究侧重是对录用内容的概括，不代表审稿标准。

欢迎通过 [Issue](https://github.com/iPPLab/embodied-ai-conferences/issues) 或 Pull Request 补充会议、修正数据、完善翻译及体验。提交数据修正时，请附上会议名称、届次和来源链接。

如果这个网站对你有帮助，欢迎 **[给项目点个 Star ☆](https://github.com/iPPLab/embodied-ai-conferences)**，也欢迎分享给同学和同行。

<details>
<summary>本地运行与开发</summary>

```sh
git clone https://github.com/iPPLab/embodied-ai-conferences.git
cd embodied-ai-conferences
python3 -m http.server 4173 --bind 127.0.0.1
```

打开 <http://127.0.0.1:4173/> 即可预览，浏览页面无需配置模型 API。

开发环境：Python 3.11+、Node.js 20+。

```sh
npm test
npm run check
python3 -m unittest discover -s tests -p 'test_*.py'
npm run build
```

自动更新与部署配置见 [维护文档](docs/MAINTENANCE.md)。

</details>

---

由 [iPPLab](https://github.com/iPPLab) 维护 · Developers: [YuanhaoGuo](https://github.com/guoyuanhao-git), [HejunZhang](https://github.com/codeofwhite), [WeihaoYu](https://github.com/yuweihao)
