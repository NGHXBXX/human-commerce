# Shovel Radar

**How societies change, seen through everyday commerce**

English · [简体中文](README.zh-CN.md) · [Reproduce the study](#reproduce-the-study) · [Contribute a local case](CONTRIBUTING.md)

When a family changes how it heats its home, who has to learn a new trade? Who can afford the switch? Who still has to wait?

Shovel Radar is a collaborative research project about how people meet everyday needs. We follow changes in policy, technology and population through household decisions, the work people do, and the goods and services that become available. Over time, we want to build a public, reproducible history of these changes across places and generations.

The name comes from the people who supplied tools during gold rushes. Looking at the shovel sellers brings the wider economy into view. It also raises a question that sales figures alone cannot answer. **Whose needs never show up as purchases?**

> **Current scope** — One retrospective study, an offline viewer in Chinese, and a small Python tool for comparing monthly counts. The tables below reproduce the key findings in English. Cross-country comparisons and forecasting are research goals.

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
5. **Invite replication.** Publish enough to repeat the calculation. For a future prediction, record the rule before outcomes arrive and use only information available at the decision date.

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
- **Work with data?** Reproduce a result, challenge the comparison or submit a case where the expected change never came.
- **Write code or translate?** Add a validation test or help make the viewer available in another language.

Use the [case proposal template](.github/ISSUE_TEMPLATE/local-case.md) in a GitHub Issue or follow the [contribution guide](CONTRIBUTING.md) for a pull request. If redistribution rights are unclear, share a source link only.

### Data credit

The example adapts Ofgem / DESNZ’s November 2023 Boiler Upgrade Scheme statistics. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). This attribution applies to the example data. A project code licence has yet to be selected.
