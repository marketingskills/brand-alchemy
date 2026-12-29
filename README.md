# Brand Alchemy

Find a reason for buyers to choose your brand. Compare what competitors promise with what buyers struggle to do. Choose a position and design a small test before changing the brand.

[Marketing Skills](https://marketingskills.net/skills/brand-alchemy/) · [Install](#install) · [Try it](#try-it) · [Related skills](#related-skills) · [Licence](LICENSE)

## Install

```bash
npx skills add marketingskills/brand-alchemy
```

## Try it

> Use $brand-alchemy to position a mobile bike repair service for commuters. Which problem do other shops overlook? Give me one experiment to run this week.

The decision tree draws on Rory Sutherland’s talk [*Give Me 25 Minutes, I'll Make You Disgustingly Good At Marketing*](https://www.youtube.com/watch?v=m0nDEOUj88k) and the books and essays he cites.

## Sources it encodes

Every node in the tree maps back to a specific principle from the talk and Rory's cited sources:

| Source | Principle encoded in the tree |
|---|---|
| **Rory Sutherland**: [*Give Me 25 Minutes*](https://www.youtube.com/watch?v=m0nDEOUj88k) & *Alchemy* | Rewrite the category question; test the opposite of a good idea; remove non-price friction; catch the option-to-obligation trap; think like Darwin, not Newton |
| **Roger L. Martin**: *"Benchmarking is for Losers"* (*Playing to Win*) | Stop copying competitor benchmarks that turn comparison metrics into shared targets; explicitly refuse three industry metrics |
| **Will Guidara**: *Unreasonable Hospitality* | **Reverse benchmarking**: find what category leaders neglect, do lazily, or are culturally incapable of doing |
| **Guru Madhavan**: *Wicked Problems* | Own unglamorous maintenance and reliability where willing buyers stall for months while rivals chase flashy innovation |
| **Byron Sharp** (& Jenni Romaniuk): *How Brands Grow* | Build **mental availability** (Category Entry Points), **physical availability** (multi-context access), and **Distinctive Brand Assets**; protect existing recognition when repositioning |
| **Charles Darwin** (Galápagos method) | Observe weird extreme categories (luxury watches, cruise ships, fine dining, parish classifieds) bottom-up and run real-world behavioral experiments instead of focus groups |
| **Lord Richard Layard** (*Happiness*) & Rory's *The Spectator* essays | Design **symbiotic tiers** across different competitive sets (where premium funds frequency and off-peak access) and positive-externality longevity |

See [references/sources-and-principles.md](references/sources-and-principles.md) for exact video timestamps and full source lineage.

## How the decision tree works

```mermaid
flowchart TD
    N0["Node 0: Reality Lock & Entry Fork"] -->|New brand| PA["Path A: Greenfield"]
    N0 -->|Existing brand| PB["Path B: Repositioning Triage (B1-B4)"]
    PA --> N1["Node 1: Rewrite the Question"]
    PB --> N1
    N1 --> N2["Node 2: Reverse Benchmarking + 3 Refused Metrics"]
    N2 --> N3["Node 3: Friction & Option-to-Obligation Check"]
    N3 --> N4["Node 4: Mental Space, CEPs & <=20-Word Sign"]
    N4 --> N5["Node 5: Keep vs. Name + 2-3 Locked DBAs"]
    N5 --> N6["Node 6: Symbiotic Tiers / Scarcity + Biodiversity"]
    N6 --> N7["Node 7: Darwinian Stress-Test & Experiments"]
```

What makes it different from generic positioning prompts:

- **Splits greenfield from repositioning upfront.** Existing brands first lock their working Distinctive Brand Assets (so they do not destroy years of earned memory) and diagnose which failure mode hit them (B1 convergence, B2 efficiency bleed, B3 trapped equity, B4 price war).
- **Enforces real gates, not vibes.** Rewritten questions cannot merely rephrase the default question; reverse benchmarking requires refusing at least three real industry metrics; the Call Ron / Brunch Sign caps at 20 words; era-hostage names (`i-Whatever`, `-ify`, `-ly`) are flagged; failed logo-swap tests force a loop back; opinion surveys and focus groups are rejected in favor of observable behavioral experiments.
- **Ships a zero-dependency Python CLI state machine** (`scripts/decision_tree.py`) so agents or humans can run, validate, and export reproducible JSON or Markdown blueprints.

## More examples

Invoke the skill in your coding or marketing agent:

```text
Use $brand-alchemy to position and name a new mobile bicycle repair service in
Bristol. I have one electric cargo van, £1,200, and 9 years as a mechanic.
```

Or audit and reposition an existing brand:

```text
Use $brand-alchemy to reposition our 14-year-old regional accounting firm. We
copied cloud-accounting rivals with "AI insights" and replaced our phone line
with a portal, and growth stalled.
```

### Run the deterministic CLI (optional)

Inspect every node's schema and valid branch options:

```bash
python3 scripts/decision_tree.py describe
```

Walk a session step by step (pass `-` to read from stdin):

```bash
python3 scripts/decision_tree.py start start.json > session.json
python3 scripts/decision_tree.py advance advance.json > session.json
python3 scripts/decision_tree.py finalize session.json --format markdown > blueprint.md
```

## Worked examples

- [New brand walkthrough (Path A)](examples/new-brand-walkthrough.md): Launching **Doorstep Spoke**, a mobile commuter bike-repair brand built around the maintenance gap, kerbside friction removal, and symbiotic tiers.
- [Repositioning walkthrough (Path B)](examples/repositioning-walkthrough.md): Turning around **Harborline Books**, a regional accounting firm trapped in benchmarking convergence and portal-only efficiency bleed, while protecting its Red Folder brand asset.

## Repository layout

```text
brand-alchemy/
├── SKILL.md
├── README.md
├── LICENSE
├── agents/
│   └── openai.yaml
├── references/
│   ├── decision-tree.md
│   └── sources-and-principles.md
├── scripts/
│   └── decision_tree.py
├── examples/
│   ├── new-brand-walkthrough.md
│   └── repositioning-walkthrough.md
└── tests/
    └── test_decision_tree.py
```

The CLI uses only the Python 3 standard library.

## Test

```bash
python3 -m unittest discover -s tests -v
```

## Related skills

- [Creative Multiverse](https://github.com/marketingskills/creative-multiverse) · Explore several ways to tell the same story.
- [LadderFunnel Architect](https://github.com/marketingskills/ladder-funnel) · Turn a first purchase into a recurring offer.

## License

[MIT](LICENSE)
