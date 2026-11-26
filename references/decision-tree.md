# Brand Alchemy Decision Tree Reference

Use this guide when walking a user interactively through the tree, writing payloads for `scripts/decision_tree.py`, or diagnosing a stalled brand strategy.

## Contents

- Full routing map
- Node-by-node diagnostic questions and exit criteria
- CLI state-machine JSON formats
- Common failure modes and loop-back recovery

## Full routing map

```mermaid
flowchart TD
    N0["Node 0: Reality Lock & Entry Fork"] -->|New brand| PA["Path A: Greenfield"]
    N0 -->|Existing brand| PB["Path B: Repositioning Triage"]

    PB -->|B1: Sea of sameness| N1["Node 1: Rewrite the Question"]
    PB -->|B2: Efficiency bleed / friction| N3["Node 3: Friction & Contextual Availability"]
    PB -->|B3: Hero-SKU or dated trend| N4["Node 4: Mental Space & CEPs"]
    PB -->|B4: Price-war commoditization| N1
    PA --> N1

    N1 -->|Same question, slightly better| N1R["Apply 4 Reframing Moves"] --> N1
    N1 -->|Concrete new question| N2["Node 2: Reverse Benchmarking"]

    N2 --> G2A["2A: Neglect Gap (Guidara)"]
    N2 --> G2B["2B: Cultural Incapability Gap"]
    N2 --> G2C["2C: Maintenance Gap (Madhavan)"]
    G2A & G2B & G2C --> N3

    N3 -->|Option became obligation| N3R["Restore Multi-Context Access"] --> N4
    N3 -->|Access already multi-context| N4

    N4 -->|Substitutable category| G4D["Win on Distinctiveness (Sharp)"] --> N5["Node 5: Naming & DBAs"]
    N4 -->|Real model difference| G4B["Pair Differentiation + DBAs"] --> N5

    N5 -->|Path B with strong equity| G5K["Keep Name + Sharpen DBAs"] --> N6["Node 6: Tiers & Biodiversity"]
    N5 -->|Path A or trapped name| G5N["Pick 1 of 4 Naming Routes"] --> N6

    N6 -->|Shared capacity, mixed needs| G6S["Symbiotic Tier Architecture"] --> N7["Node 7: Darwinian Stress-Test"]
    N6 -->|Status / craft / luxury| G6L["Scarcity & Externality Rules"] --> N7

    N7 -->|Any gate fails| LOOP["Loop back to failing node"]
    N7 -->|All 4 gates pass| DONE["Brand Alchemy Blueprint + Experiments"]
```

Note on **Path B priority routing**: every brand visits all 8 nodes before finalizing, so no blind spot is missed. The Path B sub-branch sets **which node is treated as the primary diagnostic bottleneck** and flags existing Distinctive Brand Assets to protect before anything is changed.

## Node-by-node diagnostic questions and exit criteria

### Node 0: Entry fork and reality lock

Ask the user:
1. Are you starting a new brand from scratch (`new_brand`), or repositioning an existing brand (`repositioning`)?
2. What do you actually deliver, to whom, and under what fixed constraints (budget, geography, regulation, physical packaging, or channel limits)?
3. If repositioning: which existing recognition cues (name, color, mascot, packaging shape, slogan, founder face) do current buyers already recognize you by? Which failure mode hurts most right now:
   - `benchmarking_convergence` (B1: look and sound just like competitors)
   - `efficiency_bleed` (B2: forced buyers into one "efficient" channel and lost conversions)
   - `trapped_equity` (B3: boxed in by one hero product or a dated naming trend)
   - `price_commoditization` (B4: stuck fighting on price along the same axis)

**Exit criterion:** Facts and constraints are locked. Protected assets are named if repositioning.

### Node 1: The question gate

Ask:
1. What is the single default question every competitor in your category is trying to answer?
2. If you stripped away adjectives, are you answering that exact question 10% better, or answering a different question altogether?

If answering the same question, force one of the four reframing moves:
- `shift_moment`: Move from the core delivery to waiting, booking, paying, setup, or post-purchase relief (Uber: waiting and paying for a taxi).
- `felt_experience`: Move from functional specs to what the customer feels while using it (Steve Jobs / Apple).
- `invert_flaw_to_proof`: Turn an apparent negative into visible evidence the product works (Dyson clear dust bin).
- `opposite_rule`: Invert the category's most sacred assumption (Studio Underd0g vs. Swiss solemnity; small expensive medicinal Red Bull vs. big cheap sweet soda).

**Exit criterion:** You have both the `default_question` and `rewritten_question`, plus a concrete operational consequence (`forced_change`) that competitors are not doing.

### Node 2: The blind-spot gate (Reverse benchmarking)

Ask:
1. Which 3-5 metrics do competitors and consultants compare in this category? (Notice how comparison metrics silently turn into shared targets.)
2. Which gap can you credibly own?
   - `neglect_gap` (2A): Something leaders do lazily or treat as an afterthought (Eleven Madison Park coffee and beer sommeliers).
   - `cultural_incapability` (2B): Something incumbents cannot do without breaking their margin model, ego, or committee culture (builders refusing small jobs -> *Call Ron*).
   - `maintenance_gap` (2C): An unglamorous repair, upkeep, or continuity job buyers dread while rivals chase flashy innovation (Guru Madhavan).

**Exit criterion:** One chosen gap with a real operational commitment, plus **at least 3 refused benchmark metrics** you will deliberately stop chasing.

### Node 3: The friction and availability gate

Ask:
1. **Cracked Washbasin Test:** Where do willing buyers procrastinate for months even though they can afford the price? What non-price friction stops them (effort, coordination, awkwardness, uncertainty, setup)?
2. **Option-to-Obligation Check:** Has the category (or your own ops team) replaced a human/direct option with a mandatory app, portal, form, or self-serve flow?
3. What are the distinct buying contexts (e.g., hurried buyer who wants to ask a human vs. self-conscious buyer who prefers a screen)?

**Exit criterion:** One primary non-price friction removed via a concrete flow change, plus an explicit multi-context availability plan (if an option became an obligation, restore the missing path).

### Node 4: The mental space gate

Ask:
1. Name 2-4 **Category Entry Points (CEPs)**: the exact everyday moments, frustrations, or triggers when a buyer should recall your brand.
2. Can you maintain genuine functional or business-model differentiation, or is the product largely substitutable in buyers' eyes?
   - If substitutable -> route to `distinctiveness_first` (invest in unmistakable sensory, visual, character, or tonal assets rather than fake USPs).
   - If genuinely different -> route to `differentiation_plus_distinctiveness` (pair the real difference with unmistakable recognition cues).
3. Write the **Call Ron / Brunch Sign**: one line of **20 words or fewer** stating the owned space, the unasked-question answer, and the action.

**Exit criterion:** 2-4 concrete CEPs, an explicit routing call, and a sign that passes the 20-word limit.

### Node 5: The naming and asset gate

Ask:
1. If repositioning with working recognition: does the current name actively trap you in the wrong category or a dated era? If no, choose `keep_name`.
2. If naming or forced to rename, pick one of the four routes:
   - `action_cta`: The name itself tells the buyer what to do (*Call Ron*).
   - `unasked_question`: Name or sign answers the decisive buyer question upfront (*Brunch: where dogs are always welcome*; *I Can't Believe It's Not Butter!*).
   - `category_inversion`: Deliberately breaks the category's solemnity or naming rules (*Studio Underd0g*).
   - `concrete_anchor`: Vivid, drawable, non-generic anchor paired with a mascot/visual asset (*Octopus Energy*).
3. Check medium constraints (box size, street sign, phone readout, word of mouth) and screen out era-hostage patterns (`i-`, `-ify`, `-ly`, generic compound buzzwords).
4. Lock **2-3 permanent Distinctive Brand Assets** (color, character/symbol, verbal/tonal cue).

**Exit criterion:** Keep/rename verdict, chosen naming route (if naming), anti-trend verification, and 2-3 locked DBAs.

### Node 6: Value architecture and distribution gate

Ask:
1. **Tiering check:** Can one shared product/infrastructure serve two buyer groups with different preoccupations and **different competitive sets** (like First Class rail competing with driving a Jaguar while Standard competes with the coach)?
   - If YES -> `symbiotic_tiers`: define at least two tiers, naming each tier's buyer preoccupation, real competitive set, and how the premium tier subsidizes availability, frequency, or off-peak access for everyone else.
   - If NO (pure luxury, collector, or craft brand) -> `scarcity_and_longevity`: specify how you avoid single-SKU hostage risk (Nautilus rule), handle availability psychology, and create positive externalities (durability, resale, or shared social amenity).
2. **Biodiversity check:** Does your positioning depend on a sharp, unconventional niche insight?
   - If YES -> `niche_first`: launch via influencers, creators, or specialist communities before mass spend (Microlino model).
   - If NO -> `broad_availability`: prioritize wide mental and physical reach across light buyers (Byron Sharp).

**Exit criterion:** Clear tier/scarcity model plus explicit distribution launch route.

### Node 7: Darwinian stress-test

Pass all four gates:
1. **Galápagos analogy:** Name one weird/extreme category outside yours and the exact behavioral mechanism you stole from it.
2. **Spreadsheet discomfort:** Name at least one core decision an orthodox CFO or benchmarking consultant would resist as "illogical" or "too banal."
3. **Logo-swap test:** Confirm that putting your top competitor's logo on your rewritten question and one-line sign breaks or looks absurd (`passed: true`). If `false`, loop back to Node 1 or Node 2.
4. **Darwinian experiments:** Specify 2-3 cheap, fast real-world experiments with a concrete behavioral metric (calls, clicks, orders, table bookings, conversions: not focus-group opinions).

## CLI state-machine JSON formats

Use `scripts/decision_tree.py` when you want strict schema validation, deterministic branch computation, and clean Markdown/JSON blueprint generation.

### 1. Start a session

```json
{
  "brand_name": "Pending",
  "mode": "new_brand",
  "category": "Local home repair",
  "offer_reality": "One skilled tradesperson handling 30-to-120-minute household repairs",
  "buyer_context": "Homeowners with nagging small fixes that builders ignore",
  "constraints": [
    "Solo operator covering one town",
    "Tiny marketing budget (parish magazine + local cards)"
  ],
  "existing_proof": [
    "15 years residential carpentry and plumbing repair experience"
  ]
}
```

For repositioning, set `"mode": "repositioning"`, add `"repositioning_branch"` (`benchmarking_convergence`, `efficiency_bleed`, `trapped_equity`, or `price_commoditization`), and list `"protected_assets"` (at least one asset to preserve, or explicitly `["none_verified"]` if none have buyer recognition).

Run:
```bash
python3 scripts/decision_tree.py start start.json > session.json
```

### 2. Advance one node at a time

Wrap the returned `state` plus the `answer` object for `state.next_node`:

```json
{
  "state": { "...complete state object from previous step..." },
  "answer": {
    "default_question": "How do we convince homeowners we can handle big renovations?",
    "rewritten_question": "How do we make getting a 45-minute household repair effortless?",
    "reframing_move": "opposite_rule",
    "forced_change": "Refuse multi-week builds; publish a direct phone number and specialize exclusively in small jobs."
  }
}
```

Run:
```bash
python3 scripts/decision_tree.py advance advance.json > session.json
```

Repeat until `next_node` is `null`. Use `python3 scripts/decision_tree.py describe` to print the exact required fields for every node.

### 3. Finalize into a blueprint

```bash
python3 scripts/decision_tree.py finalize session.json --format markdown
```

## Common failure modes and loop-back recovery

- **Rewritten question is just a tagline:** If `forced_change` does not alter what you build, how you price, who you refuse, or how buyers buy, you have not rewritten the question. Return to Node 1.
- **Refused metrics are strawmen:** Refusing metrics nobody in the category cares about is cheating. Refuse metrics that incumbents actually put on board slides. Return to Node 2.
- **Price cutting disguised as friction removal:** Lowering price 15% does not fix a cracked washbasin. Find the hassle, coordination cost, or embarrassment blocking action. Return to Node 3.
- **One-line sign reads like corporate mission-statement prose:** If a tired customer cannot repeat it to a neighbor after seeing it once, cut jargon until it fits on a two-postage-stamp ad. Return to Node 4.
- **Logo-swap test fails:** If your biggest competitor could put their name on your positioning tomorrow without changing operations, return to Node 1 or Node 2.
- **Focus-group experiments:** "Ask 20 people if they like the concept" fails Node 7. People invent logical post-hoc answers in surveys (the Dyson dirt-bin trap). Test real behavior: clicks, calls, signups, or purchases.
