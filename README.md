# Human Commerce · 人类商业

[![If we could map the history of human commerce, could we predict what comes next?](assets/cover.jpg)](https://nghxbxx.github.io/human-commerce/?lang=en)

[Open the dashboard](https://nghxbxx.github.io/human-commerce/?lang=en) · [简体中文](README.zh-CN.md) · [Reproduce the study](#reproduce-the-study) · [Starter tasks](https://github.com/NGHXBXX/human-commerce/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)

**If we could map the history of human commerce, could we predict what comes next?**

We want to build **a public atlas of human commerce that lets anyone replay the past, observe the present and explore possible futures**. Imagine a century of policy decisions, newspapers, prices, job ads and household budgets on a shared timeline. We want to understand how societies evolve by tracing how people live and earn a living.

Try asking the atlas, “Who takes care of older people at home?” As populations age, one city might see home care agencies and shift scheduling software emerge first. Another might see meal delivery and home adaptations. Elsewhere, a family member might give up half a day of paid work to care for a parent. **A transaction that never happens can still tell us how society is changing.**

> **Available today** — [Three reproducible historical studies](https://nghxbxx.github.io/human-commerce/?lang=en) in English and Chinese, with offline access. The world map, live monitoring and probabilistic forecasts are planned.

## Our vision · Move the timeline one year forward

If a city expands care subsidies while staffing stays flat, what happens to waiting times in six months? What if the city also funds training? Residents should be able to compare scenarios, inspect assumptions, see where models disagree and learn what evidence would change a forecast.

We want to build three public resources together.

1. **A global history anyone can check.** Contributors working in their own languages would trace how policy, technology and demographic shifts reshape household choices, occupations and supply chains. Each account would keep its sources, local interpretations and counterexamples.
2. **A map of emerging needs.** We would track announcements, hiring, prices and delivery times to spot growing demand and potential shortages of workers, tools or services. Observations, estimates and gaps would be clearly marked.
3. **An open experiment in forecasting.** Using quantitative indicators and rolling backtests, competing models would make predictions from the same information available at the time. Rewind a year to see what people expected, what they knew and where they were wrong.

In ten years, we hope anyone can trace how an industry emerged, which early signals preceded it and which equally promising signals led nowhere.

## Start with how a family heats its home

| Research area | A question about home heating | Our approach |
|---|---|---|
| Historical research | How did applications and payments change after a grant increase? | Reconstruct the path from policy to delivery using archived announcements, reporting and statistics. |
| Real-time analysis | As applications rise, are households waiting longer for installers? | Track public notices, local reporting and industry indicators as sources update. Show both the period covered and the publication date. Label estimates of current conditions while official figures are pending. |
| Forecasting | How likely are payments next month to exceed the count a year earlier? | Publish probabilities, evidence and evaluation rules in advance. Check each forecast when data arrive and keep the misses on record. |

Our first milestone is to [document 100 changes with communities around the world](https://github.com/NGHXBXX/human-commerce/issues/4). A local notice, a table or a sentence explaining what one row counts can start a study.

## Pick a question and explore the data

| Study | Two months compared with a year earlier | What would you check? |
|---|---|---|
| [England and Wales · Heat pump grants](https://nghxbxx.github.io/human-commerce/?lang=en&case=uk-heat-pumps&w=3) | Applications rose 77.6% while payments fell 9.1%. | Why does the picture change in the second month? |
| [Japan · Border reopening](https://nghxbxx.github.io/human-commerce/?lang=en&case=jp-travel&w=3) | Visitor arrivals rose from 42,795 to 1,433,100. | The 2021 baseline was low. How does 2019 compare? |
| [United States · Housing permits](https://nghxbxx.github.io/human-commerce/?lang=en&case=us-housing&w=3) | Authorized units fell 2.3% in single-unit buildings and 13.9% in buildings with five or more units. | How many projects broke ground? |

Switch months, inspect the source tables and share a specific language, study and window using **Link to this view**.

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

Download the project and open [index.html](index.html) locally. Select English and the heat pump study. Switch from **Effective month** to **Next month**, then **Effective + next**. The chart compares each period with the same months a year earlier.

To rebuild from the [case definition](cases/uk-heat-pumps.json) and [monthly data](data/bus.csv), run these commands from the project directory with Python 3.9 or later.

```sh
python3 -m unittest -v
python3 build.py
```

Open the regenerated `index.html`. Both commands run offline using the standard library. No model, API key or GPU is required.

## One World, 100 Changes

Help document 100 local changes. [Suggest a case](https://github.com/NGHXBXX/human-commerce/issues/new?template=local-case.md) or [take a starter task](https://github.com/NGHXBXX/human-commerce/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22). A correction or a counterexample is welcome.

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

The [Japan series](data/jp-travel.csv) comes from 日本政府観光局 (JNTO) / JAPAN NATIONAL TOURISM ORGANIZATION, [November 2022 release, p. 3](https://www.jnto.go.jp/news/20221221_monthly.pdf#page=3). Figures for 2022 are provisional or estimated. The [US series](data/us-housing.csv) uses the Census Bureau and HUD reports for [February](https://www.census.gov/construction/nrc/pdf/newresconst_202002.pdf#page=3), [March](https://www.census.gov/construction/nrc/pdf/newresconst_202003.pdf#page=3) and [April](https://www.census.gov/construction/nrc/pdf/newresconst_202004.pdf#page=3). We multiplied each unadjusted US figure in Table 1b by 1,000 to convert thousands of units to units.

[Logo](assets/mark.svg) · [Bilingual cover](assets/cover.jpg) · [Cover source](assets/cover.html)
