# Reproducible Charts — First Principles Manufacturing

Every data and thesis chart in [First Principles Manufacturing](https://www.firstprinciplesmfg.com) is computed and rendered in `matplotlib` using [`fpm_style.py`](./fpm_style.py) (hand-drawn stroke style, colorblind-safe blue `#2a78d6` + safety orange `#eb6834`).

## Usage

```bash
cd charts
uv run --with-requirements requirements.txt python make_033_charts.py
```

Outputs are written to `charts/out/`.

## Published Chart Scripts (20)

| Script | Essay | Description |
|---|---|---|
| [`make_033_charts.py`](./make_033_charts.py) | [Is Manufacturing at Dusk or Dawn?](https://www.firstprinciplesmfg.com/p/is-manufacturing-at-dusk-or-dawn) | Physical AI funding, precision gap, agent 90-day timeline, LLMflation, and Demo-vs-Process map. |
| [`make_t04_charts.py`](./make_t04_charts.py) | [The Shape of Organizations](https://www.firstprinciplesmfg.com/p/the-shape-of-organizations) | Cross-industry automation rate vs. variety/flexibility map and IFR robot density chart. |
| [`make_mhs_chart.py`](./make_mhs_chart.py) | [MHS: Three Questions, One and a Half Answered](https://www.firstprinciplesmfg.com/p/mhs-three-questions-one-and-a-half) | Three-layer control-loop frequency ladder showing where MHS operates. |
| [`make_036_charts.py`](./make_036_charts.py) | [Two Ledgers, One Price](https://www.firstprinciplesmfg.com/p/two-ledgers-one-price) | China manufacturing trade surplus, PPI thermometer, PV price-war trajectory, and two-chain comparison. |
| [`make_039_charts.py`](./make_039_charts.py) | [Amortize or Defer](https://www.firstprinciplesmfg.com/p/amortize-or-defer) | Amortize-vs-defer exponential axes plus P1 constraint-novelty and P2 latency-crossover curves. |
| [`make_037_charts.py`](./make_037_charts.py) | [Engineering the Map](https://www.firstprinciplesmfg.com/p/engineering-the-map) | How engineering moves high-consequence tasks into the automatable quadrant. |
| [`make_cognex_chart.py`](./make_cognex_chart.py) | [I Saw This Startup Three Times at IMTS](https://www.firstprinciplesmfg.com/p/i-saw-this-startup-three-times-at) | Stack ownership diagram for Cognex x RealSense and industrial 3D vision. |
| [`make_040_charts.py`](./make_040_charts.py) | [The Millennium Problem Was the Easy Part](https://www.firstprinciplesmfg.com/p/the-millennium-problem-was-the-easy) | AI math timeline, capped-work compression, and capped-vs-open work map. |
| [`make_schneider_ptc_chart.py`](./make_schneider_ptc_chart.py) | [Schneider's $22.6B Bet](https://www.firstprinciplesmfg.com/p/schneiders-226b-bet-who-gets-to-be) | Digital thread ownership map for Schneider Electric and PTC. |
| [`make_schneider_ptc_charts2.py`](./make_schneider_ptc_charts2.py) | [Schneider's $22.6B Bet](https://www.firstprinciplesmfg.com/p/schneiders-226b-bet-who-gets-to-be) | Industrial software M&A deal sizes, read-vs-write path split, and verification loop. |
| [`make_brain_charts.py`](./make_brain_charts.py) | [The Brain Has Arrived](https://www.firstprinciplesmfg.com/p/the-brain-has-arrived) | Humanoid shipments, OSWorld partial vs. strict scores, and brain-spine-wiring stack. |
| [`make_saas_dead_alive_chart.py`](./make_saas_dead_alive_chart.py) | [SaaS Is Dead. Free Killed It.](https://www.firstprinciplesmfg.com/p/saas-is-dead-free-killed-it) | Three things free code killed vs. three things that survive. |
| [`make_smlib_vs_occt_chart.py`](./make_smlib_vs_occt_chart.py) | [SaaS Is Dead. Free Killed It.](https://www.firstprinciplesmfg.com/p/saas-is-dead-free-killed-it) | Author benchmark (Oct 13, 2026) comparing NVIDIA SMLib (USD BRep) against OpenCascade. |
| [`make_two_ledgers_origin_charts.py`](./make_two_ledgers_origin_charts.py) | [Where the Two Ledgers Come From](https://www.firstprinciplesmfg.com/p/where-the-two-ledgers-come-from) | Two first pictures of price and two textbook causal chains. |
| [`make_two_ledgers_coverage_chart.py`](./make_two_ledgers_coverage_chart.py) | [Where the Two Ledgers Come From](https://www.firstprinciplesmfg.com/p/where-the-two-ledgers-come-from) | US states requiring an economics course for high-school graduation (CEE historical survey). |
| [`make_two_textbooks_table.py`](./make_two_textbooks_table.py) | [Where the Two Ledgers Come From](https://www.firstprinciplesmfg.com/p/where-the-two-ledgers-come-from) | Side-by-side comparison table of identical economic terms across two textbook traditions. |
| [`make_047_charts.py`](./make_047_charts.py) | [Factories Won't Buy the Next MES](https://www.firstprinciplesmfg.com/p/factories-wont-buy-the-next-mes) | One-order-one-harness architecture and how rework compounds into standing rules. |
| [`make_048_charts.py`](./make_048_charts.py) | [Two Agents Can Close a Deal in Thirty Seconds](https://www.firstprinciplesmfg.com/p/two-agents-can-close-a-deal-in-thirty) | 2025 agent payment rails timeline, missing verification gap, photo vs. probe record, and locked vs. neutral trust. |
| [`make_050_charts.py`](./make_050_charts.py) | [Meta's Muse Is Half a Personal Superagent](https://www.firstprinciplesmfg.com/p/metas-muse-is-half-a-personal-super) | AI glasses weight comparison, China retail volume, and ecosystem positioning. |
| [`make_051_charts.py`](./make_051_charts.py) | [The Water Level Didn't Rise. The Ground Got Flatter.](https://www.firstprinciplesmfg.com/p/the-water-level-didnt-rise-the-ground) | China AI short-drama supply flood and global trade/origin-rule walls timeline. |
