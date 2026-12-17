# Roblox First Minute Retention: Full Breakdown

**Topic:** Why players leave a Roblox game in the first minute, what Roblox measures, and how to build a start that makes new players stay.

**Speaker / source:** Masty, a game designer (core loop + game feel) who plays and dissects many games daily. Claims are from his own games plus devs he knows who have made hits, and from reviewing 100+ games. Where devs disagree, that is noted.

**Headline case:** In his game *Clean Your ASMR*, cutting first-session bounce from **~15% to 7%** grew players from **2,500 → 3,000 → 4,000** via more Home impressions.

---

## 1. Bounce Rate: What Roblox Actually Counts

### Old vs. new metrics
- Devs used to chase **QPTR** (roughly: clicked and actually played). The old belief that a player only counts after 3-5 minutes is **out of date**.
- **June 15, 2026:** Roblox removed QPTR and split it into two metrics:
  - **PTR (Play Through Rate):** Of everyone who saw the game on Home, how many started playing? This is packaging: thumbnail + title. *Do they click?*
  - **First Play Bounce Rate:** How many left almost right away? *Do they stay?*

### Definition
- Bounce rate = share of **new players** who leave during their **very first session**.
- Two windows are counted:
  - Left within the **first 60 seconds**
  - Left between **second 61 and second 180**
- So the **first 3 minutes are an exam**.
- Conditions:
  - Only counts players who came from **Home recommendations** (ads, friends, search do **not** count).
  - Only counts their **first session**.
- Where to find it: **Analytics → Acquisition → Home Recommendations**.

### Myth busted
- A high bounce rate is **not** fine/good. It is the only dashboard metric with a warning label.
- High bounce **lowers Home recommendations exposure**. It is a negative signal. **Lower is better.**
- Roblox's four most important recommendation signals: **PTR, bounce rate, days played (retention), and minutes played**.
- "Similar games" numbers in the dashboard are only for comparison: the algorithm does not rank you by them.

### The funnel
Home impressions → hit play (PTR) → leave in first minutes (bounce) → come back tomorrow (D1) → days 2-7 → days 8-28. You lose people at every level.
- Bounce sits near the very top: if a player leaves in a minute, level-10 content does not matter: they will never see it.
- **D1 is almost entirely about the tutorial and first minutes** (per a well-known dev).
- Roblox-specific problem: leaving is super easy (no download, two clicks, never see it again). Estimate: **more than half of new players never return on day 2**: out of 10, maybe 5 show up tomorrow.

### Case + caveat
- *Clean Your ASMR*: bounce ~15% (way too high, first seconds confusing) → focused on that one metric → **7%** → more Home impressions → 2,500 → 4,000 players.
- Takeaway: improving **even one stat** can get almost **2× the impressions**.
- Caveat: **October 12, 2026** Roblox changed how impressions/clicks/plays are measured: compare older percentages with new ones carefully.

**Rule:** Bounce rate is the exam of the first 3 minutes. Fewer leavers = more Roblox shows your game.

---

## 2. Why New Players Leave: Every Reason

### How common it is
- Of **102 games** reviewed: **53** had at least one first-minutes problem (overload, text, broken tutorial, pop-ups).
- Adding games where you could not tell what you were working towards: **69 of 102 (two-thirds)**.
- Only **5 games** got through with almost no notes.

### The 12 reasons
1. **Broken promise / clickbait.** Bounce shows whether your game is clickbait. Examples: *Heat Incremental* (icon all heat, join = same grassy simulator field); *Goblin Farm* (not a farm); "mysterious game" title with a clone inside. With bounce rate, this no longer works.
2. **Lag / performance.** Phone heats up, joining takes 10-15s, 15 FPS. That player is not staying regardless of tutorial quality.
3. **Pop-ups at the door.** One game had ~20 UI elements on screen at join.
4. **Walls of text.** 15-paragraph tutorial, dev avatar in the corner.
5. **Everything at once / overload.** E.g. 5 minutes not knowing what the "test" button meant.
6. **No idea why you are doing this.**
7. **No idea what you are working towards.** (6+7 covered in §7)
8. **Tiny thing a kid reads as broken.** After death you must re-equip fists (kid taps, no punch = "broken"); rolled item silently goes to backpack with no message; prompt says "press" but crate needs "hold."
9. **Tutorial asks the impossible.** "Buy this pickaxe" without enough money; or forces you to stand still.
10. **Long walk to the fun.** Too much walking, first delivery run too long, first upgrade costs 12,000. You have not caught the player yet.
11. **Shock on join.** Jumpscare at start; die in first 5 seconds to a loud sound.
12. **Beaten up right away.** Lobby becomes an arena where veterans wreck new players.

### Diagnose by *when* they leave
- **Sharp drop in first 60s** → almost always performance (lag, memory, loading).
- **Drop in first few minutes (not the first)** → onboarding; player did not get what to do.
- **Good first session but bad D1/playtime** → core loop problem.

### Case: Asylum Life (performance, not onboarding)
- New players dropped at random first-session points in 7-8% steps. Onboarding redone repeatedly "by the book": nothing helped.
- Engineer found **gigabytes of unneeded assets** (skins, cosmetics, event stuff). On low-end phones it lagged so badly people quit.
- Cleanup result: **D1 7% → 11%**, average players **2,000 → 8,000** over the next month, daily revenue **more than tripled**: no new feature.
- Rule: first-minute drop → check performance first, ideally on a cheap phone (**Samsung A04/A05**, not an old iPhone: that is what most mobile audience uses).
- No phone? In-game **Ctrl+Shift+F2**: draw calls, memory, micro-profiler.
- If you have a cutscene and people still leave, check lag first there too.

**Rule:** First find *when exactly* they leave, only then fix things.

---

## 3. The Perfect First Minute, Second by Second

| Time | Job |
|---|---|
| **0-5s** | Spawn **right in the world**: not a menu, not a logo: facing the first goal, close to it, so they just walk forward. |
| **5-10s** | **Core verb**: the exact action from your title. *Steal a Brainrot*: steal on first spawn. *Grow a Garden*: plant right away. *Clean Your ASMR*: clean in first 10s. Player knows "I'm in the right place." Start with your **most fun** mechanic, not simplest. |
| **10-30s** | **First reward.** *Grow a Garden*: seed before you decide if you like it. *Steal a Brainrot*: steal first Brainrot. *Pet Simulator*: open first egg. By second 30, the title's promise is delivered. |
| **30-45s** | Show the **next goal, close**. Not an OP item in 3 hours ("heck no"): a strong item in **10 minutes**, then next in 30. Cf. *Pet Simulator* playtime rewards at 2, 3, 4, 10, 30, 60 minutes. |
| **45-60s** | **A gift**: free wheel spin or boost. Give before you ask (**reciprocity**). Gift always beats a shop pop-up. When boost ends, player remembers how fast everything was (**taste of premium**): that is when they might pay. |
| **1-2 min** | Player knows the goal and how to grow (devs give 30s-2min for this). First **90 seconds friction-free**, player already emotionally hooked. |
| **2-5 min** | Repeat core loop; **first upgrade already affordable**. End of tutorial: daily rewards + (if needed) one group pop-up. |
| **5-10 min** | Contextual tips; UI appears as needed. |

- Why no intro: almost **40% of verified players are 13** (Roblox numbers): they want to run/jump, not watch a movie. *(Cutscene disagreement in §8.)*
- Progress bar at tutorial end should **not start at 0%** (feels like a mountain): start at **25-30%** ("I'm almost there").

### Six D1 killers: never in the first minute
1. Unskippable intro (like a YouTube ad)
2. Shop in the first 30 seconds
3. Walls of text: *"A corridor teaches direction better than a sentence."*
4. Long walk to the fun
5. Lag on join (worst)
6. Asking for stuff at the door ("Like the game? Join the group.")

**Do now:** Draw this timeline for your game: 5 boxes, in each: what the player does + what they get. An empty box is tomorrow's task.

**Rule:** Every second of the first minute has a job.

---

## 4. First Reward & the Wow Moment

- **Peak-end rule:** people remember the best moments. Even if a player leaves at second 40, something should stick.
- *Grow a Garden*: first sale (plant seed → grow carrot → sell → coins). Small, but their first deal.
- Make the first time **louder than usual**: in *Clean Your ASMR* the very first clean is huge on purpose: one swipe wipes way more dirt than normal, so the core loop clicks instantly.
- *Catch and Tame*: catch first pet → "New pet discovered." Let them feel it.
- *Stack a Donut Tower*: giant donut falls from sky → "what other donuts can I bake?"
- Best feeling = two spinning pickaxes slicing everything → give the **second pickaxe in the first 30 seconds**. Best feeling right away.
- **Early win is a must.** Hard obby made for sweaty players with a hard start (dev is good at it): advice: let player win first, then ramp difficulty.
- First reward must be **reachable**: fighting game first weapon = 5 knockouts (most new players never get that) → 1-2 is better.
- Early progress fast: wanting flamethrower + upgrades in first 90s while first upgrade costs 12,000 = bad. *Roll a Cookie Ball*: quickly gives new cookie + first egg = good pacing.
- **First upgrade affordable within 5 minutes.**
- Trick: make everything **15% more expensive**, but let player buy the **+15% money upgrade right away**: same economy, player already made first purchase.
- Free trial: use a minigun free for 30s with buy button next to it.

**Do now:** Find your "whoa" moment. Does it happen in first 30s? If not, move it there or make first time stronger.

**Rule:** First reward before second 30, first time louder than usual.

---

## 5. Teach Without Words: Kids Don't Read

- Kids usually don't read: short attention spans + language barrier (many don't play in your language).
- Common mistake: ask AI to write a step-by-step tutorial in paragraphs and paste it in. Don't.
- **"A corridor teaches direction better than a sentence."** Don't write "go right": build it so right is the only way.
- Learning by doing: toddler catches ball by catching/dropping/catching, not by explanation.
- **#1 tutorial rule: direct cause and effect.** *Grow a Garden* doesn't tell you seeds make carrots: you plant and watch it grow.

### Case: Magic Fly for Eggs (tutorial rewritten ~8 times, almost daily in week 1)
- V1: "fly here, grab this, hatch that": too much at once; kids skip text.
- Fix: **glowing egg right in front of you, zero text.** Kid thinks "I want that egg": goal clear, curiosity on. Then fly → grab → hatch.
- Why it works: egg games have billions of visits; every player already knows what you do with an egg.
- **Familiar mechanics make teaching almost free.** Top buttons like *Grow a Garden* (35B visits) have trained players: copy how the system works, not the whole game 1:1.

### Anti-example
- *Spawn a Sword*: guide says "Give me two minutes and you'll know how to forge swords and get filthy rich": 2 minutes of text. Step one should just be: roll a sword (wow factor). Learn by doing.

### What else teaches without words
- **The world:** *The Peaker*: light/atmosphere guide, no arrows.
- **The threat:** *Escape Tsunami for Brainrots*: giant tsunami in first 5s, everything makes sense.
- **A character:** *My Hungry Giant*: little in-world character walks you through.
- **Pictures:** new gadget gets a sign with a picture of what it does.
- If text is unavoidable: **middle of screen, next to the action**: not tiny top-left (nobody looks there; players buy two things, think "now what?", and can spend 5 minutes hunting a tiny hint on a cluttered screen).

### Test
Turn off all tutorial text, have someone who has never seen the game play, ask "what were you supposed to do?" Can't answer = tutorial doesn't work. Usually takes a few rounds.

**Rule:** Don't write it, build it.

---

## 6. One Mechanic at a Time

- Supermarket analogy: 3 cereals vs 15: with 15, brain picks nothing.
- Rule: **one mechanic, one button, one goal.**
- Speed-running the tutorial for high completion rate is not a win: player finished and still doesn't care.
- Formula (hit-game creator): teach **core loop → how to get the thing → how to make money from the thing → how to work up to more things**. Then set them free.
- **Don't switch context.** Explain where eggs come from → let them grab another egg → only then buying. *Do Not Knock*: new gauntlet power, game immediately shoves an egg at them: let them feel the power first. Teach first upgrade, let them feel effect before next thing.
- No rushing: *Catch and Tame* second lasso appears ~1 minute later once you have cash: time to learn the mechanic.
- Common mistake: jumping to next step before mechanic sinks in. **Devs disagree on repetition:** some say it cements the lesson, others say selling twice in a row is too much.

### Contextual tutorial (teach the rest later, on a trigger)
- Small tip fires on a trigger **5-10 minutes in**, exactly when needed. Like GPS: "turn right" at the turn, not all 20 turns at start.
- *Magic Fly for Eggs*: used to send new players to shop first (extra step). Now first item is already in inventory; shop explained ~5 min later when needed. First 1,000 coins → teach upgrades. Fill plot first time → teach expand.
- Egg **auto-equips** (like *Steal an Egg*): even equipping by hand is friction.
- Gold standard *Catch and Tame*: new-player server → equip lasso → catch → "New pet discovered" → pet follows → put in pen → paint shop/decor/food → tutorial over → pause → when second lasso affordable (1,000), nudge: "You have enough cash now."
- Not everything belongs in tutorial: *Cut a Gem* has gear/totems/displays/decor, not all taught. Kids aren't dumb: give exploration time.
- Don't explain things **30 min-1 hour away** (rebirth, skill tree): forgotten by then. *Bee Swarm Simulator*: start = flower field + shovel; bee abilities come hours later. **First 5 minutes simple, not the whole game.**
- Don't rush to add a tip: set up a funnel first. E.g. quests: check how many claimed first quest reward; big drop → then add tip.

**Do now:** For every tutorial step ask "first minute or later?" Rewrite "later" as: *if player does X, teach Y.*

**Rule:** One mechanic at a time, the rest on a trigger.

---

## 7. Why Should I Care? (Goal + Motivation)

- Onboarding has two halves: **how to play** and **why**. Almost every tutorial only teaches how.
- "Why should I care? Progression? Stronger/cooler than everyone else?" No answer = kid presses buttons because told to.
- *Magic Fly for Eggs*: "fly up and grab an egg" vs showing from first seconds "there's a rare egg up there and what hatches is yours." Same action, now you care.
- Rule: **emotionally invested in first 90 seconds.**
- *99 Nights in the Forest* intro: "go explore, gather stuff." Similar game doesn't: you can reach day 3 without leaving camp, never get why.
- *Run It* (TikTok trend game): if you don't know the trend, contextless void ("why am I slamming into this guy?"). Even trend games need context + stakes.
- Nuclear base game idea: row of NPC bases with health bars + huge base at end = goal + villain.
- Giving a reason to play is **more powerful than daily rewards, gifts, and boosts**.
- Kids love simple story/purpose: bacon hair mines rocks to save an animal and beat villains. Too simple? That's the point.
- Unusual trick: **friends as NPCs:** *Low Ball* buyers are from your friends list; *Drive Through Rush* car customers are your Roblox friends. "Wait, I know that guy" = funny, suddenly you care.

### Show the goal (clear within 30s-1min), without text
- Growth in the world: *My Hungry Giant* giant starts small, grows as you feed him.
- Something you want right in front of you: *Steal an Egg*: other players' huge pets walking around.
- Number to next zone: *+1 Keyboard Escape*: speed needed to go further.
- Next island closer to start with sign: "save up this much, it unlocks."
- Goal inside tutorial: "Save up 9,000 for the collector."
- On-screen tracker: "Train until level 10: 6/10."
- Rebirth as unlock, not multiplier: unlocking a dining room motivates more than a multiplier.
- **Don't reveal everything:** whole game revealed in 30s = no reason to return. Know something exists, not everything. *Animal Farm* ascend button unexplained ("I don't know what this means and I don't need to: I know it exists"); *Cats vs Dogs* "?" on wave 10 = retention hack.

**Do now:** Finish: "The player does this because ___." Can't finish it = player doesn't know either. Show that "because" in first 90s.

**Rule:** Teaching how isn't enough: explain why and show where to.

---

## 8. Opening Cutscene: Where Devs Disagree

### Case for
- *Become an Animal*: added opening cutscene, bounce **~21% → 15%**. Idea from observing many top games open with one.
- Good cutscene sets up goal in a few seconds, tutorial starts right away: you already know what you want.
- Why it works despite "came to play, not watch": first 60s is exactly where cutscene sits; people watch visual things; show something cool and they'll watch to the end: first minute already lived through.
- *Grow a Garden 2*: ~15s opening cutscene. October 2026: noticeable trend, all these games start with cutscenes now.

### Case against
- First 5 seconds: no logos, no cutscenes, no dialogue. Kids want to move; unskippable intro = YouTube ad.
- Numbers exist for only one case (the 15% one).

### Rules even fans give
1. **Skip button** (some people don't like cutscenes).
2. Sets **stakes + reason to play**.
3. Hooks with **curiosity/humor**: *Drive Through Rush*: "don't open the freezer" (now you must know what's inside). *Dig for Treasures*: Bloxburg-style news anchor intro, one of the best.
4. **No spoilers:** *+1 Destroy Everything* first cutscene shows every future gun up to black hole: curiosity (main engine) given away in seconds.
5. **Gameplay lives up to it:** *Wash Your Friends* cutscene great, tornado doesn't feel dangerous.
6. **Not too scary:** monster rolling at you = too much.
7. **Not 1 second:** a 1s cutscene does nothing.
8. **Can replace explanation:** camera flies to enemy flag, text "capture their flag and back": without it, 1.5-2 min figuring out where to go in one game. *Domino Incremental* formula: **focus camera → show it → name it.**

### When you don't need one
- Game already fast and clear (e.g. *Clean and Guess*).
- People still leaving with a cutscene → problem is lag or onboarding. Cutscene is not a magic pill.

### Compromise
Short, has skip, explains why, ends with player taking an action. Test honestly with **A/B test in Configs & Experiments**.

**Rule:** A cutscene isn't a movie: it's a run-up to the first action.

---

## 9. Arrows, UI, Phones (+ Console, PvP)

### Arrows & guidance
- Put an **arrow to every goal**: helps bounce a lot. Rules:
  - Leads to a goal you can actually reach (one pointed to an already-taken table, broke when turning around).
  - Doesn't go through walls.
  - Shows the zone instead of covering the object.
  - Points to main action, not a paid boost.
  - Disappears once step is done.
- **Camera:** showing something new? Point camera at it instead of an off-screen arrow.
- **Highlights:** loop buttons glow; don't highlight things they're not supposed to press.
- **Darkening screen:** many games darken every step; others only for UI presses: approach choice.
- **Pause threats while reading:** *Defend the Bunker* zombies should stop while you figure out tech tree.

### UI & pop-ups
- Best onboarding UI seen: *Sell Lemons*: **no UI at all during tutorial**, no "2x money for 9 Robux" at door. Player cares first, then buttons/products.
- *Grow a Garden*: 3 buttons at top on join, that's it.
- *Animal Farm*: UI step by step: roll egg → hatch → only then upgrades.
- Pop-up sequence (daily reward → starter pack → join group): **people leave on the second pop-up.** Funnel estimate: one overloaded daily-rewards pop-up costs **~7% of players**; ~4 pop-ups in another game, more modest estimate: not helping either way.
- Why: people close pop-ups on autopilot (trained they're ads); even tutorial-in-a-pop-up won't be read.
- Rules:
  - Daily rewards **after** tutorial (*Cut a Gem* does this: take note).
  - Join-group at **end of onboarding** = fine; out of nowhere = annoying.
  - **One pop-up max**, the most important one. Close first → won't click second.
  - Buy offers after onboarding, not mid-round.

### Phones & console
- ~**80% of players on phones** (one dev, no source given). Play your own game on a phone: 1 minute can show it won't take off (can't tell where to tap).
- *Magic Fly for Eggs*: flying on phone too clunky at first; fixing it would likely have meant many more players.
- Console overlooked: *Magic Fly for Eggs* ~**quarter of players on console**; onboarding not intuitive → fixed → D1 up.
- *Clean Your ASMR*: **76%** tutorial completion average, **~30% on console**: bug found with one device filter. Console players play long/often/a lot.

### Friction removers
- Automate small stuff: re-equip after death, "equip best" button.
- Show controls on screen.
- Some play with sound off: sound-only hint won't reach them.
- Free camera/cursor from first second (one PvP game locked camera on join, toggle hidden bottom-right = its biggest problem).

### First PvP match
- **Bots first:** *Draw Spells* first match all bots; *Grow or Get Eaten* first fight 1v1 vs giant bot ("I killed a huge snake, now I'm huge") → then "now try real people."
- Matchmaking + new-player servers, else veterans demolish new players.
- IO games: start with ~**50 bots** replaced by real people over time, else server empties.
- After first win: give something to buy, at least one cheaper skin.

**Rule:** Arrow to the goal, one pop-up max, play your own game on a phone.

---

## 10. Find the Hole: The 7-Year-Old Jimmy Test + Numbers

### Jimmy
7 years old, on iPad, mom yelling "get off the iPad," spaghetti and meatballs (favorite) on counter. Jimmy will not wait.
- Roll a toy, it disappears → "Now what? Backpack? How would I know? I'm seven, it's dinner, I'm out."
- Sword game: "where's my cool sword I just rolled?"
- Obby: "I can't jump, game is broken" (rule never shown in UI).
- Estimate: average player is a **9-year-old on an iPad**. Kids on phones are far less attentive than an adult game designer. If Jimmy missed it, your players will.

### Numbers to check
1. **Engagement: New User First Session Retention chart:** how many still in after 30s / 1 min / 5 min? *Clean Your ASMR*: **96% at 30s, 93% at 1 min, 68% at 5 min.** Devs send charts with only 20-30% left. (One game's numbers = reference, not a rule.)
2. **Funnels:** mark tutorial steps yourself, split small. "Opened gear shop / bought a bat / closed shop" = 3 steps, not 1. First step always "joined." *Magic Fly for Eggs* funnel: joined → took off → grabbed first egg → flew back to plot → equipped egg → placed it → hatched it. Biggest drop: grab first egg (nothing pointed at it).
3. **Slice by device + traffic source** (how console bug was found).
4. **Tutorial completion rate:** high = nothing to flex yet; low = signal. *Be a Termite*: only **26%** finished: one step makes you stand still digging (removes agency; Jimmy doesn't stand still).
5. **Timer hack:** drop at ~2:30 on chart → set 5-min timer, play tutorial, see what happens exactly at 2:30.

### Jimmy test, step by step
1. Fresh account, phone, sound off.
2. Play as Jimmy; every "now what?": write down the second.
3. Let little brother/cousin play. Don't explain anything. Stay quiet, watch on phone. (Hit-game creator: biggest hack there is.)
4. Search your game on YouTube sorted by **today**: perfect video = 9-year-old screen-recording on iPad, 10-15 views. Watch where he gets stuck.
5. Funnels for every tiny step. Biggest hole = where Jimmy left.

### Warning signs & habits
- Explaining game to friend in voice chat and it makes sense = **bad**. "I would never have known if you weren't in VC": tutorial must do your job.
- Study other starts: one dev records first minutes of top games on alt accounts, keeps a library.
- Iterate like *Magic Fly for Eggs*: new tutorial version → check funnel a day later → not better? Roll back, try next.
- **Fix one metric at a time.** Until bounce improves, focus only on bounce.

**Rule:** If Jimmy gets it in a minute, everyone will.

---

## What To Do Today: 9-Step Checklist

1. Analytics → Acquisition → Home Recommendations: find bounce rate, compare with similar games.
2. Engagement: find where first-session curve drops. First minute → lag. Couple minutes in → tutorial.
3. Fresh account on phone, stopwatch: at second 10, are you doing what your title says?
4. Count pop-ups on join. **Zero ideal, one max.**
5. Every tutorial text line: could a corridor, arrow, or camera say this instead?
6. Finish: "The player does this because ___."
7. Mark every tiny step in funnels; turn on device filter.
8. Let a kid play; stay quiet.
9. One hypothesis, one change. Check numbers a day later.

---

## Recap (one line each)

- Bounce = exam of first 3 minutes; lower = Roblox shows you more.
- Players leave: broken promise, lag, pop-ups, text, overload.
- First minute: straight into world → core verb → reward before 30s → close goal → gift.
- Teach by doing, one mechanic at a time, explain why.
- Run it past Jimmy.

*Removed from transcript: intro/outro, Discord/self-promo, subscribe/next-video plugs, music markers, and other side talk. All substantive claims, numbers, examples, disagreements, and action steps above are from the transcript; figures/dates are as stated by the speaker and were not independently verified.*
