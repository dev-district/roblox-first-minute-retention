# Scoring rubric: Roblox First Minute Retention

Score each domain 0-5. 5 = hit-game standard, 3 = works but leaks players,
1 = Jimmy leaves here, 0 = absent/broken. Every score needs evidence.
Weighted score /100 = Σ(score/5 × weight). Any Critical finding caps
bounce-risk at High regardless of total.

| # | Domain | Wt | 5 looks like | 1 looks like |
|---|---|---|---|---|
|1|Promise & spawn|12|Spawn in world facing goal; title verb obvious ≤5s|Menu/logo/clickbait; goal behind you|
|2|Core verb & first reward|14|Verb 5-10s, reward ≤30s, first time louder, easy win|Verb >30s or reward >60s; first win hard|
|3|Goal & why|10|"Because ___" shown in world ≤60s; close next goal|No why; goal only in text; next goal hours away|
|4|Teach without words|10|Corridor/glow/cause-effect; zero text needed|Paragraphs; tiny top-left hints|
|5|One mechanic at a time|8|One button/goal; rest on triggers 5-10m|Everything at once; rebirth taught minute 1|
|6|Pop-ups & UI load|10|0 pop-ups at join, ≤3 top buttons, shop after onboarding|Pop-up stack; shop <30s; ~20 UI elements|
|7|Guidance|6|Arrow to reachable goal, camera points, glow right button|No arrow, or through walls/to boost|
|8|Cutscene (if any; else redistribute to 2)|4|Short, skip, stakes, ends in action|Unskippable, spoilers, scary, logo|
|9|Friction / tiny-broken|8|Auto/re-equip, clear prompts, short walks, upgrade <5m|Re-equip by hand, silent backpack, 12k first upgrade|
|10|Phone & console|6|Big tap targets, sound-off works, console onboarded|Can't tell where to tap; console broken|
|11|PvP first match (if PvP; else →12)|4|Bots first, new-player servers|Veterans farm spawn|
|12|Performance & loading|8|Fast join, smooth on cheap phone|10-15s join, lag, death/shock <5s|

Total weight 100. Analytics health is reported separately (data quality),
not scored into /100: missing data never lowers the game score, it lowers
confidence. State confidence: High (playtest+analytics), Medium (code/video),
Low (description only).

## Severity
- **Critical:** Jimmy leaves in <60s because of it (broken promise, lag,
  pop-up stack, no core verb, veterans at spawn, impossible tutorial).
- **High:** leaks heavily in 61-180s (late reward, no why, text tutorial,
  shop at door, long walk, unaffordable upgrade).
- **Medium:** friction/confusion most survive (weak arrows, silent gains,
  progress bar at 0%, sound-only hint).
- **Low:** polish (gift timing, glow choices, tracker wording).

## Reference numbers (speaker-stated, not verified: label as reference)
Bounce windows 0-60s + 61-180s, Home-recommendation first sessions only.
Case: bounce 15%→7% ≈ players 2,500→4,000. First-session retention case:
96% @30s, 93% @1m, 68% @5m. Pop-up stack: players leave on 2nd pop-up.
Tutorial completion case 76% avg vs ~30% console. Diagnose: <60s drop =
performance; minutes drop = onboarding; good session/bad D1 = core loop.
