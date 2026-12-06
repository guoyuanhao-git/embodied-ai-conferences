# iPPLab · AI Conference Schedule

**English** | [简体中文](README.zh-CN.md)

**Website: [https://ipplab.github.io/embodied-ai-conferences/](https://ipplab.github.io/embodied-ai-conferences/?lang=en)**

Submission deadlines, acceptance trends, and research themes for embodied AI and foundation model researchers—all in one place.

- **Find relevant conferences:** filter by field and subfield, or search topics such as robotics, reinforcement learning, agents, multimodal learning, and NLP.
- **Plan submissions:** see the next two upcoming conferences, with abstract and full-paper deadlines shown together and follow-up eligibility clearly marked.
- **Find open submission opportunities:** choose “First submissions only” to show verified entry deadlines that are still open, excluding follow-up stages for registered or invited authors.
- **Compare your shortlist:** select 2–3 conferences to compare eligibility, deadlines, CCF and TH classifications, the latest available acceptance rate with its edition and scope, and research directions. Share the comparison with a link.
- **Explore conference history:** compare acceptance rates across the last five editions, inspect submission and acceptance counts, and browse research themes from the last three editions.
- **Browse your way:** English and Chinese, light and dark themes, time-zone switching, mobile layouts, and shareable filters.

Includes CoRL, RSS, ICRA, IROS, CVPR, NeurIPS, ICML, ICLR, ACL, and more, with CCF and TH classifications shown side by side.

## A quick look

**Conference overview** — upcoming deadlines, research filters, and acceptance-rate trends. This example shows “First submissions only”.

[![Conference overview filtered to verified first-submission opportunities](docs/images/overview-en.jpg)](https://ipplab.github.io/embodied-ai-conferences/?lang=en&status=first)

**Conference comparison** — review 2–3 submission targets side by side, with eligibility and statistical caveats kept visible.

[![CVPR, RSS, and IROS compared by eligibility, deadlines, classifications, acceptance statistics, and research directions](docs/images/comparison-en.jpg)](https://ipplab.github.io/embodied-ai-conferences/?lang=en&compare=cvpr,rss,iros&view=compare)

**Conference details** — submission stages, recent research themes, and historical statistics with sources.

[![CVPR details with submission dates, research themes, and acceptance statistics](docs/images/detail-en.jpg)](https://ipplab.github.io/embodied-ai-conferences/conference.html?id=cvpr&lang=en)

*Screenshots are examples; visit the website for current dates and data.*

## Sources and contributions

The site regularly checks official conference sources and links to them in the details. Unconfirmed dates and statistics are labeled. Always confirm submission requirements on the conference website; research themes summarize accepted work, not review criteria.

Have a correction or a conference to suggest? Open an [issue](https://github.com/iPPLab/embodied-ai-conferences/issues) or a pull request with the conference name, edition, and source link. Translations and usability improvements are welcome too.

If you find it useful, **[give the project a Star ☆](https://github.com/iPPLab/embodied-ai-conferences)** and share it with your research community.

<details>
<summary>Local preview and development</summary>

```sh
git clone https://github.com/iPPLab/embodied-ai-conferences.git
cd embodied-ai-conferences
python3 -m http.server 4173 --bind 127.0.0.1
```

Open <http://127.0.0.1:4173/>. No model API configuration is needed to browse the site.

Development requires Python 3.11+ and Node.js 20+.

```sh
npm test
npm run check
python3 -m unittest discover -s tests -p 'test_*.py'
npm run build
```

See the [maintenance guide](docs/MAINTENANCE.md) for automated updates and deployment.

</details>

---

Maintained by [iPPLab](https://github.com/iPPLab) · Developers: [YuanhaoGuo](https://github.com/guoyuanhao-git), [HejunZhang](https://github.com/codeofwhite), [WeihaoYu](https://github.com/yuweihao)
