---
name: brand-alchemy
description: |
  Run a structured behavioral branding and positioning decision tree when
  starting a new brand or repositioning an existing one. Grounded in Rory
  Sutherland's marketing principles (Alchemy; "Give Me 25 Minutes, I'll Make
  You Disgustingly Good At Marketing") and the primary sources he cites: Byron
  Sharp (How Brands Grow), Roger L. Martin (Benchmarking is for Losers), Will
  Guidara (Unreasonable Hospitality), Guru Madhavan (Wicked Problems), Darwinian
  observation, and Lord Richard Layard on positional consumption and symbiotic
  pricing. Use when naming a new business, carving an uncontested mental space,
  escaping competitor convergence, removing buying friction, restoring lost
  channel availability, designing distinctive brand assets, or structuring
  tiered offers. Do not use for visual identity production files, trademark
  legal clearance, or routine copyediting.
license: MIT
---

# Brand Alchemy

Build or reposition a brand by walking a branching behavioral decision tree instead of benchmarking competitors into a sea of sameness.

Most branding exercises fail because they think like Newton: they assume markets run on spreadsheets, accept the category's inherited question, copy industry "best practices," and optimize for an imaginary average customer. This skill thinks like Darwin. It rewrites the question, finds what competitors overlook or cannot culturally do, strips buying friction, builds mental and physical availability, and designs cheap real-world experiments to test what people actually do.

Read [references/decision-tree.md](references/decision-tree.md) for full node prompts, branching tables, and failure recovery. Read [references/sources-and-principles.md](references/sources-and-principles.md) for the exact evidence trail from Rory Sutherland's talk and the primary books and essays he cites.

## Non-negotiable rules

1. **Lock reality first.** Record what the product actually does, who buys it, and what constraints are fixed before reframing. Never invent proof, credentials, or product capabilities.
2. **Never accept the inherited question.** If your positioning is a 10% better answer to the same question every competitor answers, stop and rewrite the question.
3. **Never benchmark to copy.** Studying competitors is only allowed for *reverse benchmarking*: finding what they neglect, do poorly, or are culturally incapable of doing. Explicitly name three industry metrics you will refuse to chase.
4. **Protect existing recognition when repositioning.** On an existing brand, never throw away working Distinctive Brand Assets (colors, characters, shapes, recognizable names) just to feel fresh. Change the question, entry points, and friction first.
5. **Kill friction before cutting price.** People leave problems unsolved for months not because of cost, but because buying or maintaining is a hassle. Fix the friction and check whether an option silently became an obligation.
6. **Build both mental and physical availability.** Distinctiveness makes you easy to remember in buying situations; multi-context access makes you easy to buy when the moment hits.
7. **Reject era-hostage naming trends.** Avoid naming fads (`i-Whatever`, `-ify`, generic `CleanGreenTech`) that date the brand on arrival.
8. **Design for real people in real contexts, never the average.** Look for symbiotic tiers that serve different buyer preoccupations on the same infrastructure.
9. **End with Darwinian experiments, not opinions.** Psychological value cannot be proved on a spreadsheet or in a focus group. Every finished blueprint ends with cheap, concrete behavioral tests.

## Operating modes

Pick the mode that fits what the user gave you:

- **Interactive mode (default when context is partial):** Walk the decision tree one gate at a time, asking 1-2 sharp questions per node, routing dynamically based on each answer.
- **Brief mode (when the user gives a full product/company brief):** Walk the full tree end to end, explicitly stating every branch choice and flagging any missing facts as `[ASSUMPTION TO VERIFY]`.
- **Audit mode (when the user shares an existing brand, homepage, ad, or pitch):** Enter at Path B (Repositioning), diagnose which failure branch applies, and return targeted fixes rather than a ground-up rebrand.

When reproducible artifacts or strict gate enforcement are wanted, run the stdlib Python state machine in `scripts/decision_tree.py`:

```bash
python3 scripts/decision_tree.py start start.json
python3 scripts/decision_tree.py advance advance.json
python3 scripts/decision_tree.py finalize state.json --format markdown
```

Resolve script paths relative to this skill directory. Pass `-` instead of a filename to read JSON from stdin.

## The decision tree

Walk these eight nodes in order. Branches skip or intensify specific gates depending on the answers at Nodes 0, 2, 4, 5, and 6.

### Node 0: Entry fork and reality lock

First lock the fixed facts:
- What you actually sell or deliver
- Category and current competitive set
- Real constraints (budget, geography, regulation, fulfillment, packaging/medium)
- Real proof points you already have

Then take **Fork 0**:

- **Path A: New brand (greenfield).** Zero existing memory structures. Primary risk: launching as **#17 in a crowded field** and being invisible. Follow Nodes 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 in full.
- **Path B: Repositioning an existing brand (brownfield).** First list existing **Distinctive Brand Assets** worth protecting, then diagnose the primary failure mode to route priority:
  - **B1: Benchmarking convergence ("sea of sameness"):** You chased industry KPIs until buyers cannot tell you apart from rivals. Prioritize **Node 1** and **Node 2**.
  - **B2: Efficiency bleed (option-to-obligation trap):** Accountants or growth teams forced buyers into a single "efficient" channel (app-only, self-checkout-only, no phone number) and killed contextual demand. Prioritize **Node 3** before touching messaging.
  - **B3: Trapped equity (hero-SKU or dated-trend hostage):** One product defines the whole brand (Patek Philippe Nautilus problem), or the name/assets lock you into a dead era. Prioritize **Node 4**, **Node 5**, and **Node 6**.
  - **B4: Price-war commoditization:** You are fighting head-to-head on the same axis against cheaper rivals. Prioritize **Node 1** and **Node 6**.

### Node 1: The question gate (Rewrite the question)

State the **default category question** every competitor is answering.

**Gate 1:** *Are you trying to give a slightly better answer to that same question?*

- **YES -> Stop and rewrite the question.** Apply one or more of these four reframing moves:
  1. **Shift the moment (Uber move):** Move off the core utility onto the waiting, booking, paying, anxiety, or post-purchase experience around it.
  2. **Shift from function to felt experience (Apple / Steve Jobs move):** Move from *"what does it do?"* to *"what does it feel like while the customer is doing it?"*
  3. **Invert a flaw into visible proof (Dyson move):** Reframe something customers say they dislike ("seeing dirt") into visible proof the product is working.
  4. **Test the exact opposite (*Alchemy* rule):** State the category's most sacred "good idea" and ask whether its opposite is also a good idea (e.g., playful underdog in a solemn Swiss watch market).
- **NO (question is already rewritten) -> Pass Gate 1 only if the new question forces a concrete change** in product, service, pricing, channel, or framing that competitors are not making. Cosmetic wordplay fails Gate 1.

### Node 2: The blind-spot gate (Reverse benchmarking)

List the 3-5 comparison metrics every competitor benchmarks against (these silently become shared targets that make everyone identical).

**Gate 2:** *Which uncontested gap can you credibly own?* Pick a primary route:

- **Branch 2A: Neglect gap (Will Guidara / *Unreasonable Hospitality*):** Pick a part of the buyer journey category leaders treat as an afterthought (the "coffee and beer in fine dining" move) and make it unmistakable.
- **Branch 2B: Cultural incapability gap:** Pick something incumbents are structurally, politically, or status-wise incapable of doing (e.g., big builders refusing small jobs -> *Call Ron*).
- **Branch 2C: Maintenance gap (Guru Madhavan / *Wicked Problems*):** Competitors chase flashy innovation while buyers struggle to keep existing things working. Own upkeep, repair, continuity, or reliability.

**Mandatory lock:** Name **at least three industry benchmark metrics you will deliberately refuse to optimize** so the business does not drift back into sameness.

### Node 3: The friction and availability gate (Make saying yes easy)

Run the **Cracked Washbasin Test**: identify where willing buyers stall for months, not because of price, but because of setup effort, coordination, ambiguity, or mild social awkwardness.

**Gate 3A: The option-to-obligation check:**
- *Has the category (or your company) turned an optional convenience into a mandatory hurdle?* (e.g., self-checkout replacing all human tills, app-only booking removing phone numbers, form-only quotes).
- **If YES:** Restore **contextual availability**. Keep self-serve where buyers want speed or zero social friction (like ordering two burgers at a kiosk), and keep a human/direct path where buyers have urgent, messy, or nuanced needs (*"what can I have right now?"*). Offer both online booking and a phone number.

**Gate 3B: The tap-to-solve redesign:**
- Name the single biggest non-price friction blocking a willing buyer.
- Redesign the first step, default, or intake flow so saying yes feels effortless.

### Node 4: The mental space gate (Be easy to remember)

Decide whether you are fighting as #17 in a huge generic field or claiming an ownable mental space.

**Gate 4A: Category Entry Points (Byron Sharp) and the Two-Question Sign:**
- List the 2-4 concrete buying situations (**Category Entry Points**) when a buyer should think of you.
- Draft the **Call Ron / Brunch Sign**: one short line (under 20 words) that answers:
  1. What buying situation you own,
  2. What makes you distinct or resolves the buyer's unasked question (*"where dogs are always welcome"*), and
  3. How to act right now.

**Gate 4B: Differentiation vs. Distinctiveness routing:**
- *Can you hold real functional, service, or business-model differentiation?*
  - **YES:** Pair that differentiation with unmistakable **Distinctive Brand Assets** so busy, light buyers recognize you in half a second.
  - **NO (functionally substitutable category):** Stop inventing fake USPs. Win through **Distinctiveness** (Byron Sharp): memorable color, character/animal/mascot, shape, sound, or tone of voice. Do not reject simple memory cues (like a pink octopus or giveaway bears) just because they sound "too banal" to put in a strategy deck.

### Node 5: The naming and asset gate (Your name is your brand)

**Gate 5A: Keep vs. name:**
- **Path B (Repositioning) with existing awareness:** Default to **KEEP** the name unless it traps you in the wrong category or a dead era trend. Spend effort on sharper Distinctive Brand Assets and entry points instead.
- **Path A (New brand) or forced rename:** Pick one of four naming routes suited to the physical/digital buying surface:
  1. **Action / CTA name** (*Call Ron*): The name tells the buyer what to do. Strong for local, maintenance, and direct-response services.
  2. **Unasked-question / literal utility name** (*Brunch: where dogs are always welcome*; *I Can't Believe It's Not Butter!*): Answers the core question or objection upfront, even if it breaks the category's word-count convention.
  3. **Category-inversion / zag name** (*Studio Underd0g*): Flips the category's pompous or uniform tone on its head.
  4. **Concrete, drawable anchor** (*Octopus Energy*): Simple, non-generic word paired with a vivid visual or mascot cue.

**Gate 5B: Anti-trend and asset lock:**
- Kill any name built on a passing fad (`i-`, `-ify`, `-ly`, generic compound tech-speak).
- Verify it works on the real medium (box, street sign, spoken referral, phone screen).
- Lock **2-3 Distinctive Brand Assets** (visual, character/symbol, verbal/tonal) and commit to repeating them without constant redesigns.

### Node 6: The value architecture and distribution gate (Symbiotic tiers and biodiversity)

**Gate 6A: Tiering and competitive sets:**
- *Do different buyers use the same underlying capacity or product for different reasons (e.g., urgency/quiet/frequency vs. low price)?*
  - **YES -> Design a Symbiotic Tier Architecture:** Separate tiers by **competitive set**, not arbitrary feature gating (like First Class rail competing with driving a Jaguar while Standard competes with taking a coach, or business flyers funding daily flight frequency that subsidizes cheap off-peak leisure fares).
  - **NO (pure status, craft, or luxury brand) -> Run the Scarcity & Externality Check:**
    - Guard against single-SKU dependency (Patek Philippe Nautilus lesson).
    - Remember availability psychology: effortless surplus can weaken status goods, whereas durability, resale longevity, and shared social amenities create positive externalities beyond zero-sum status.

**Gate 6B: Distribution biodiversity:**
- *Does the brand rely on a weird, sharp niche insight (like the Microlino)?*
  - **YES -> Niche-first / creator-first launch:** Use influencers, niche press, or tight communities where weirdness is an asset before scaling broad physical availability.
  - **NO -> Broad availability push:** Prioritize wide physical availability and broad mental reach across light buyers (Byron Sharp) rather than over-serving a tiny loyalist slice.

### Node 7: The Darwinian stress-test (Observe, don't deduce)

Before finalizing, pass all four gates. If any gate fails, loop back to the failing node and repair it.

1. **Galápagos analogy:** Pick one extreme, weird category outside yours (luxury watches, cruise ships, fine dining, parish classifieds, airlines) and name one behavioral mechanism you borrowed from it.
2. **Spreadsheet discomfort check:** Identify at least one core decision a purely rational CFO or consulting benchmark would resist as "illogical" or "too simple." If none exists, the strategy is too generic.
3. **Logo-swap test:** Put your top competitor's logo on your positioning line and one-line sign. If it still makes sense, reject it and return to Node 1 or Node 2.
4. **Darwinian experiment plan:** Write 2-3 cheap, fast real-world behavioral tests (framing split-test, Call-Ron micro-ad, friction-removed checkout/booking option, tier test) with a concrete observable action metric (clicks, calls, bookings, orders: never survey opinions).

## Output format

Deliver the finished **Brand Alchemy Blueprint** in this order:

1. **Reality lock & route taken:** Fixed facts, Path A or Path B (+ failure branch), protected assets (if Path B), and any `[ASSUMPTION TO VERIFY]` items.
2. **Rewritten question:** Default category question -> Rewritten question -> What this forces you to do differently.
3. **Reverse benchmark & refusal list:** The chosen blind-spot gap (2A/2B/2C) + 3 industry metrics you deliberately refuse to chase.
4. **Friction & availability plan:** The #1 non-price friction removed, option-to-obligation fixes, and contextual buying channels.
5. **Mental space & one-line sign:** 2-4 Category Entry Points, Differentiation vs. Distinctiveness call, and the under-20-word Call Ron / Brunch Sign.
6. **Name & Distinctive Brand Assets:** Keep/rename verdict, naming route, shortlist or locked name (anti-trend checked), and 2-3 permanent DBAs.
7. **Value architecture & distribution:** Symbiotic tier structure (with each tier's real competitive set) or scarcity/longevity rules + niche-first vs. broad-availability launch route.
8. **Darwinian stress-test & experiments:** Galápagos mechanism, spreadsheet-discomfort check, logo-swap verdict, and 2-3 cheap real-world experiments with observable pass/fail signals.
