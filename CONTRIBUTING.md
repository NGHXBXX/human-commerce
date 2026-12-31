# Contributing · 共建指南

[English README](README.md) · [中文说明](README.zh-CN.md)

## Share a lead without writing code

Open an Issue using the [local case form](.github/ISSUE_TEMPLATE/local-case.md). Any language is welcome. Tell us who was affected, link the policy and public statistics, and explain one unit of measurement. If the data count applications, could a person apply twice? Mark unknowns explicitly. A correction to an existing case is just as useful.

## 不写代码也可以参与

用[本地案例模板](.github/ISSUE_TEMPLATE/local-case.md) 提交 Issue。可以用当地语言。说明谁受到影响，给出政策和统计表链接，解释一个计量单位。比如表中统计的是申请次数，同一个人能否申请两次？不确定的地方可以写“待核实”。纠正已有案例也很有价值。

## Reproduce or add a case · 复现或增加案例

1. Copy [the JSON example](cases/uk-heat-pumps.json) under `cases/`. Give it a unique filename. Describe the affected group, dates, mechanism, testable expectation and competing explanations. Disclose if you saw the outcome first.  
   复制 JSON 示例并在 `cases/` 下另存。描述受影响人群、时间、作用机制、可检验预期及其他解释。说明提出假设前是否已经知道结果。
2. Put a UTF-8 CSV in `data/` only when redistribution is allowed. Record the source table, publisher, licence and transformations. Keep private records and credentials out. When in doubt, open a link-only Issue.  
   确认允许再分发后，再把 UTF-8 CSV 放进 `data/`。记录来源表、发布者、许可和清洗步骤。排除私人记录和密钥。权限不明就只提交链接。
3. Run the commands below from the root and open `index.html`. Compare one displayed number to its source. Include the check and any unexpected result in the pull request.  
   从根目录运行下列命令，打开 `index.html`，至少核对一项原始数字。在 PR 中写下核对结果，保留意外发现。

```sh
python3 -m unittest -v
python3 build.py
```

### Monthly data contract · 月度数据要求

| Field / 字段 | Meaning / 约定 |
|---|---|
| `month` | YYYY-MM. One row per month after applying the exact string filters in `where`. 按字符串精确筛选后，每月一行。 |
| `snapshot_published_at` | YYYY-MM-DD. Use a single release after the study window by default. 默认使用观察窗口结束后发布的同一期快照。 |
| `source_url` | HTTPS link to that release. 该期统计的发布页。 |
| `metrics` | In JSON, map each count column to its display name. Use nonnegative integers in CSV. 在 JSON 中把计数列名映射到显示名称。CSV 中用非负整数。 |
| `threshold_pct` | Percent, e.g. 30 means 30%. State how you chose it. 百分比数值，需说明选择依据。 |

The current tool compares the month before the policy took effect, the effective month and the following month against the same three months a year earlier. Supply all six months. For a two-month comparison, sum before dividing. The tool skips growth comparisons when the prior count is zero. Keep annual or quarterly leads in Issues until a suitable comparison exists.

当前工具需要生效前一月、生效月、次月和上年同期，共六个月。两月合计先加总再算同比。上年基数为零时跳过增幅判定。遇到季度或年度资料，可以先用 Issue 留下线索。

For separate monthly releases, set `release_mode` to `monthly_pairs` as in the [US example](cases/us-housing.json). Both rows for each year-over-year comparison must cite the same report, issued after the observation month. Record the table, units, rounding and revisions. See [Japan](cases/jp-travel.json) for a bilingual single-release example. Keep the same metric keys in `metrics` and `en.metrics`. Contributions in one language can start in an Issue.

按月报告可参考[美国示例](cases/us-housing.json)，将 `release_mode` 设为 `monthly_pairs`。每组同比的两行必须来自同一份报告，且发布日期晚于对应观察月。注明表号、单位、舍入和修订方式。单期快照的双语示例见[日本案例](cases/jp-travel.json)。请让 `metrics` 和 `en.metrics` 的键一致。仅有一种语言的材料也可先通过 Issue 提交。

### Review priorities · 优先复核

- Can a second person reproduce the count and interpret the local terminology? 另一位贡献者能否复算并解释本地术语？
- Are revisions, timing and missing groups visible? 数据修订、统计时差和被遗漏的人群是否写清楚？
- Can the submitted work run without a model or network? Models may assist with translation. Check all factual claims against original sources. 结果应能离线复算。可以借助模型翻译，事实仍需回查原文。

## Contribution licences · 贡献许可

By submitting original code, you agree to share it under [Apache-2.0](LICENSE). Original documentation, articles and case commentary are shared under [CC BY 4.0](LICENSES/CC-BY-4.0.txt). For datasets, state the licence and attribution explicitly. Only mark original datasets as CC BY 4.0 if you have the right to do so. Preserve third-party terms and credits.

提交原创代码即表示同意按 [Apache-2.0](LICENSE) 授权。原创文档、文章和案例解读按 [CC BY 4.0](LICENSES/CC-BY-4.0.txt) 授权。提交数据集时，请注明许可和署名要求。只有在拥有相应授权权利时，才可将原创数据集标为 CC BY 4.0。第三方材料请保留原许可和署名。

**Example provenance / 示例来源**  
[Ofgem / DESNZ Table M1.1](https://www.gov.uk/government/statistics/boiler-upgrade-scheme-statistics-november-2023) → [monthly CSV](data/bus.csv). The ODS monthly columns were reshaped into rows by month and technology. Filter to one technology to avoid double-counting the totals. The tool recalculates growth from counts. 原表各月列转为按月份和技术类别排列的记录。只选单一技术类别，避免把合计和分项重复相加。程序直接用笔数重算同比。

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
