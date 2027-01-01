# Minimum Currency Principle (MCP)
**Author: Daniel Wanderley Pragana**  
**Date: 1 January 2027**  
**Version: 2.0 — Four-year World Cup cycle and historical simulation**

[Português](world-cup/pt-BR.md) · [Monthly data](world-cup/monthly.csv) · [Python replication](world-cup/simulate.py) · [Original proposal](https://github.com/4htnmk2ftg-png/pragana/blob/89dd2832c7a06beaadf4d5c41d9408a97614c6d9/minimum-currency-principle/README.md)

## One country, one currency, one World Cup cycle

Every four years, select the eligible national currency with the lowest nominal value per unit. **The country issuing that currency would host the next men's World Cup.** Its currency would serve as the international payment reference for the four years of preparation. The outgoing host must sit out one selection and may return later. The reference stays in place even if its price rises.

The idea is to direct international payment activity and demand related to the tournament toward the same economy. Whether residents would keep any gains after import costs, currency risk and the cost of hosting is an open question. The aim is international cooperation. This independent proposal is not a bid, an endorsement or a request to change existing host appointments.

## What the simulation found

With historical exchange rates held fixed, four-year commitments reduced changes of issuer **from eight to three** over the same 192 months. The selected currency had the lowest nominal unit value in **99 of those months (51.6%)**. A four-year term makes the identity of the issuer predictable. It does not guarantee exchange-rate stability. The number of distinct issuers fell from five to three.

| Selection | Hypothetical World Cup | Host and currency at selection | Months at the minimum |
|:--|:--|:--|--:|
| June 2010 | 2014 | São Tomé and Príncipe · dobra (STD) | 2/48 |
| June 2014 | 2018 | Iran · rial (IRR) | 46/48 |
| June 2018 | 2022 | Venezuela · bolívar (VEF, later VES) | 24/48 |
| June 2022 | 2026 | Iran · rial (IRR) | 27/48 |

**Incomplete cycle.** In June 2026 the Iranian rial again had the lowest nominal unit value. The rule against consecutive hosts therefore selected Lebanon, issuer of the second-ranked Lebanese pound (LBP), for the hypothetical 2030 edition. The pound was the minimum in 0 of the 7 months through December 2026. Those months are excluded from the four-cycle comparison. [FIFA has already appointed the actual hosts of 2030 and 2034](https://inside.fifa.com/organisation/congress/extraordinary-congress-2024).

## How to reproduce the test

Run `python3 world-cup/simulate.py` from this directory with Python 3.9 or later. The bundled [monthly extract](world-cup/monthly.csv) works offline. Use `python3 world-cup/simulate.py --online` to reconstruct it from the [European Commission's InforEuro accounting rates](https://commission.europa.eu/funding-and-tenders/procedures-guidelines-tenders/information-contractors-and-beneficiaries/exchange-rate-inforeuro_en). Source revisions may change the result.

1. For each currency, let *q* denote local units per euro. One unit is worth *1/q* euros. Rank the available currencies by descending *q*. This measures denomination size. It says little about household income or domestic purchasing power.
2. Select in June every fourth year from 2010. Take the first issuer other than the previous host. There is no exclusion at the first selection. Use fixed June–May windows of 48 months regardless of the tournament's actual dates. A successor currency keeps its issuer's term.
3. Count a match whenever the selected issuer also ranks first that month **with no exclusions**. Compare switches between adjacent months within June 2010–May 2026 only. The full January 2010–December 2026 monthly benchmark covers 204 months and has nine switches.
4. The extract retains the two leading currencies each month because only one issuer can be excluded and the two leaders were distinct. The script resolves overlapping old and new units at the start of each month. It also keeps the post-reform Venezuelan quote for a separate sensitivity test.

**Why the scale matters.** Holding other prices fixed and expressing all Venezuelan quotes from October 2021 in the previous unit multiplies units per euro by one million. The simulated 2030 host then changes from Lebanon to Venezuela. This is a change of units alone. A practical rule would need an agreed procedure for redenominations before any selection.

**What is still untested.** The comparison mechanically replays observed rates. It cannot measure exchange-rate responses to adoption, public costs, net household benefits or effects on peace. Before a real trial, candidate countries would have to consent and demonstrate readiness, including infrastructure, safety, financial capacity and human rights safeguards. The simulation applies no such screening. See [FIFA's published bid evaluations](https://inside.fifa.com/organisation/media-releases/bid-evaluation-reports-for-2030-and-2034-editions-of-fifa-world-cup-tm).

A possible first test would compare settlement costs for identical mock transactions under the proposed reference and existing payment routes, including conversion fees and timing risk. Hosting costs and locally retained income should be measured separately to avoid counting the same spending twice.

## Original monetary proposal

The original proposal explores using the lowest nominal-value currency as a global transactional reference, with the selection changing when a different currency becomes the minimum. The four-year version above tests a fixed term.

The proposed framework has five research priorities.

- Greater monetary accessibility and transaction granularity.
- Interoperability between national currencies and digital payment systems.
- Reduced dependence on dominant international currencies.
- Voluntary adoption, preserving national monetary sovereignty.
- Mechanisms to prevent inflationary incentives, exchange-rate manipulation and financial instability.

An initial experimental implementation could employ a digital settlement unit referenced to the lowest nominal-value currency, while preserving the real economic value of each transaction.

## An invitation to United States leadership

I respectfully propose that the United States voluntarily lead a coordinated, gradual transition away from reliance on dollar hegemony in international settlement. This would be an act of international cooperation and an aspiration toward peace, helping address potential economic sources of geopolitical conflict. The ultimate humanitarian ambition is an end to wars worldwide. Monetary reform alone cannot guarantee that outcome.

The transition should preserve legitimate economic interests, financial stability and monetary sovereignty, and should be negotiated multilaterally rather than imposed on any country.

## Research safeguards

Nominal exchange rates depend on the scale of monetary denominations, and adopting a smaller nominal unit does not itself create economic value or improve purchasing power. A pilot should compare a lowest-unit reference rule with a neutral basket and ordinary decimal subdivision, model transaction costs, volatility, liquidity, redenomination incentives and distributional effects, and use regulated, consent-based settlement.

I propose this concept as a hypothesis for mathematical modelling, economic simulation and international debate.

## Authorship

Daniel Wanderley Pragana, Recife, Pernambuco, Brazil. This publication documents the formulation and attribution, without claiming exclusive rights over related preexisting monetary concepts. No license or assignment of rights is granted by this document.

Reference: IMF, [Real Exchange Rates: What Money Can Buy](https://www.imf.org/en/Publications/fandd/issues/Series/Back-to-Basics/Real-Exchange-Rates).
