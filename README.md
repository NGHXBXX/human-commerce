# Human Commerce · 人类商业

**Understanding how societies evolve through everyday commerce**

English · [简体中文](README.zh-CN.md) · [Reproduce the study](#reproduce-the-study) · [Contribute a local case](CONTRIBUTING.md)

When a family changes how it heats its home, who has to learn a new trade? Who can afford the switch? Who still has to wait?

Human Commerce is a global, open research project about how people meet everyday needs, from heating their homes to getting around and caring for others. We trace how changes in policy, technology and population shape household decisions, the work people do, and the goods and services available to them.

A transaction can tell us that a family bought a heat pump. It takes local knowledge to explain who installed it, who paid up front and who waited through another winter. **Whose needs never show up as purchases?**

## Our vision

**Understand the past. Observe the present. Explore possible futures.** We want people around the world to build a history of social change that anyone can check. We also want communities to spot emerging needs as they arise and anticipate where workers, tools or services may fall short.

| Research area | A question about home heating | Our approach |
|---|---|---|
| Historical research | How did applications and payments change after a grant increase? | Reconstruct the path from policy to delivery using archived announcements, reporting and statistics. |
| Real-time analysis | As applications rise, are households waiting longer for installers? | Track public notices, local reporting and industry indicators as sources update. Show both the period covered and the publication date. Label estimates of current conditions while official figures are pending. |
| Forecasting | How likely are payments next month to exceed the count a year earlier? | Publish probabilities, evidence and evaluation rules in advance. Check each forecast when data arrive and keep the misses on record. |

> **Available today** — One retrospective study, an offline viewer in Chinese, and a Python tool for comparing monthly counts. Live monitoring, nowcasting, probabilistic forecasting and cross-country comparisons are planned.

## One policy, three different signals

On 21 September 2023, the UK government [announced a higher heat pump grant](https://www.gov.uk/government/publications/boiler-upgrade-scheme-changes-to-grant-levels/changes-to-the-boiler-upgrade-scheme-october-2023), effective 23 October. We looked at **air source heat pumps in England and Wales**. Did applications and payments rise together?

| Stage | Oct–Nov 2022 | Oct–Nov 2023 | Year-over-year change |
|---|---:|---:|---:|
| Applications received | 3,190 | 5,666 | +77.6% |
| Vouchers issued | 2,968 | 4,385 | +47.7% |
| Redemptions paid | 2,358 | 2,144 | −9.1% |

**Change the window and the story changes.** Payments fell 73.0% year over year in October alone, then rose 54.4% in November. The new grant covered only part of October. Processing time and shifts in when people applied could both matter. The counts at each stage can cover different households, so dividing payments by applications would give a misleading completion rate.

The [official release, table M1.1](https://www.gov.uk/government/statistics/boiler-upgrade-scheme-statistics-november-2023), appeared on 21 December 2023. We use it to examine outcomes after the event. This comparison alone cannot establish what the grant caused or what anyone could have predicted in September.

**What would help next?** A local installer could explain what must happen before a payment clears. A researcher could find records of waiting times. Both would help us distinguish a delay in processing from a shortage of installers.

## How we investigate change

1. **Start with people.** Name a place, a group and a need. Describe who might be missing from market records, including people doing unpaid work or unable to pay.
2. **Follow the dates.** Separate the announcement, the effective date and the first public release of each measure. Keep the source, version, units and reuse terms.
3. **State a testable expectation.** Choose a baseline, an observation window and a result that would challenge the explanation. Label choices made after seeing the data. The demo’s 30% threshold is illustrative.
4. **Test competing explanations.** Compare the same months a year apart and check adjacent windows. Keep flat and negative results. A causal claim needs a credible estimate of what would have happened without the change.
5. **Invite replication.** Publish sources, calculations and instructions. In historical backtests, use only data versions available at each forecast date. Report hypotheses chosen after seeing the outcomes separately.

### How we plan to evaluate forecasts

Consider a forecast for air source heat pumps in England and Wales. Will next month's grant payments outnumber those in the same month a year earlier?

1. **Before the month begins**, publish a timestamped probability, the evidence and key assumptions. Specify in advance that each month's first official count will determine the outcome. Save any forecast updates as separate versions.
2. **When results arrive**, show the original prediction alongside the outcome. Record later data revisions separately so readers can still check the first evaluation.
3. **Over many months**, compare forecasts against a simple baseline using the Brier score (lower is better). One baseline is the share of past months with year-over-year growth in payments, using only figures available at forecast time. Check calibration too. Did events assigned a 70% probability happen about seven times in ten?

## Reproduce the study

Download the project and open [index.html](index.html) locally. Switch from **生效月** (effective month) to **次月** (following month), then **生效月＋次月** (combined). The chart compares each period with the same months a year earlier.

To rebuild from the [case definition](cases/uk-heat-pumps.json) and [monthly data](data/bus.csv), run these commands from the project directory with Python 3.9 or later.

```sh
python3 -m unittest -v
python3 build.py
```

Open the regenerated `index.html`. Both commands run offline using the standard library. No model, API key or GPU is required.

## Bring one observation from where you live

**Is there a local programme where applications and delivery tell different stories?** A link to a public notice, a table and a sentence explaining what one row counts are enough to start. Original-language sources are welcome.

- **Know the place?** Explain a local term, eligibility rule or delay that outsiders might miss.
- **Following a change as it unfolds?** Suggest a local indicator, how often it updates, how long publication takes and what it might help us anticipate.
- **Work with data?** Reproduce a result, challenge the comparison or submit a case where the expected change never came.
- **Write code or translate?** Add a validation test or help make the viewer available in another language.

Use the [case proposal template](.github/ISSUE_TEMPLATE/local-case.md) in a GitHub Issue or follow the [contribution guide](CONTRIBUTING.md) for a pull request. If redistribution rights are unclear, share a source link only.

## Licensing and attribution

- **Software** — The Python tools, tests, web templates and sample code are licensed under [Apache-2.0](LICENSE).
- **Original content** — Original documentation, research articles and case commentary are licensed under [CC BY 4.0](LICENSES/CC-BY-4.0.txt). This also covers original datasets the project has the right to license and explicitly marks as CC BY 4.0. Credit the authors, cite the source, link the licence and indicate any changes.
- **Third-party material** — Data, quotations and other third-party materials retain their own terms. In the generated viewer, the code, commentary and data each keep their respective licences.

The UK [monthly data](data/bus.csv) are adapted from Ofgem / DESNZ’s [November 2023 Boiler Upgrade Scheme statistics, table M1.1](https://www.gov.uk/government/statistics/boiler-upgrade-scheme-statistics-november-2023). Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
