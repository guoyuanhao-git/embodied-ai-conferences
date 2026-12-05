# iPPLab · 具身智能与大模型会议日程

面向具身智能与大模型研究者的会议日程网站，集中查看投稿截止时间、会议分级、历届录用统计与研究侧重，帮助你安排投稿计划。

**[在线使用](https://ipplab.github.io/embodied-ai-conferences/?lang=zh)** · [English](https://ipplab.github.io/embodied-ai-conferences/?lang=en) · [反馈与建议](https://github.com/iPPLab/embodied-ai-conferences/issues)

## 可以做什么

- **快速找到相关会议**：按具身智能、大模型筛选，进一步选择机器人、视觉与多模态、学习与决策、自然语言处理等方向，也可直接搜索会议或研究关键词。
- **掌握投稿进度**：顶部展示接下来截止的两场会议，同时呈现摘要与全文日期；摘要截止后，仍可查看后续全文提交窗口及资格要求。
- **比较历届录用情况**：首页展示近五届录用率趋势，详情页提供投稿数、录用数及统计来源。
- **了解会议研究侧重**：查看近三届录用内容的方向概括，辅助选择适合的会议。
- **按自己的习惯浏览**：支持中英文、明暗主题、时区切换与手机访问；已截止会议可收起，筛选结果可通过链接分享。

CCF 与 TH 分级并列展示，便于参考。会议涵盖 CoRL、RSS、ICRA、IROS、CVPR、NeurIPS、ICML、ICLR、ACL 等研究社区。

## 数据与更新

网站定期核查会议官方来源，并在详情页提供参考链接。日期、录用统计尚未确认时会明确标注；投稿前请以会议官网的最新通知为准。研究侧重是对录用内容的概括，不代表审稿标准。

## 参与贡献

欢迎通过 [Issue](https://github.com/iPPLab/embodied-ai-conferences/issues) 或 Pull Request 补充会议、修正日期、完善统计及翻译。提交数据修正时，请附上会议名称、届次和来源链接。

如果这个网站对你有帮助，欢迎 **[给项目点个 Star ☆](https://github.com/iPPLab/embodied-ai-conferences)**，也欢迎分享给同学和同行。

<details>
<summary>本地运行与开发</summary>

克隆仓库后，在项目目录启动静态服务器：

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

由 [iPPLab](https://github.com/iPPLab) 维护 · Developer: [YuanhaoGuo](https://github.com/guoyuanhao-git), [HejunZhang](https://github.com/codeofwhite), [WeihaoYu](https://github.com/yuweihao)
