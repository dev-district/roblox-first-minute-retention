# Fix playbook: universal patterns (apply only user-approved fixes)

Each pattern: change → verify. Keep genre/core verb intact; never redesign
unasked. One family at a time, ship, check metric next day, rollback if worse.

1. **Spawn facing goal.** Move/rotate spawn so first goal is in view, close,
   walk-forward only. No menu/logo before control. Verify: fresh join screenshot.
2. **Core verb ≤10s.** Put title action in reach at spawn (steal/plant/clean/
   cast/dig target glowing in front). Most fun mechanic first. Verify stopwatch.
3. **Reward ≤30s, first time louder.** First success bigger than normal
   (huge first clean, first egg/pet/fish guaranteed good). Reachable: 1-2
   knockouts, not 5. Verify: reward timestamp + funnel step.
4. **Close next goal.** Show strong item ~10 min away (sign/tracker/world
   object), then 30 min. Playtime rewards 2/3/4/10/30/60m pattern. Not 3 hrs.
5. **Gift before ask.** Free spin/boost 45-60s; shop/daily/group after
   onboarding, one pop-up max. Boost end = taste of premium. Verify pop-up count=0 at join.
6. **Delete text, build corridor.** Replace instructions with layout, glowing
   target, camera point (focus→show→name), picture signs, in-world character,
   threat. Remaining text: mid-screen beside action, ≤1 short line/step.
   Verify text-off fresh-player test: "what were you supposed to do?"
7. **One mechanic, contextual rest.** Tutorial = core→get→money→more→free.
   Everything else on triggers at 5-10m (first 1,000 coins→upgrades; plot
   full→expand; second tool affordable→nudge). Auto-equip first item; shop
   explained when needed, item starts in inventory.
8. **Why in world ≤90s.** Show growth/huge pets/next island/number-to-zone/
   tracker (6/10); simple stakes/story; friends-as-NPCs where fitting.
   Leave one mystery unrevealed ("?" / unexplained ascend). Finish the
   sentence "The player does this because ___" and show it.
9. **Arrows done right.** Arrow to every current goal: reachable, not through
   walls, zone not covering object, never to paid boost, disappears on done.
   Camera-point for new reveals. Pause threats while player reads/decides.
10. **Cutscene rules.** Short, skip button, stakes+why, curiosity/humor, no
    spoilers, not scary, ends with player action. Or delete it. A/B test in
    Configs & Experiments; if bounce stays, problem is lag/onboarding.
11. **Friction sweep.** Auto re-equip after death; equip-best; announce every
    inventory gain; prompt verb matches input (press vs hold); tutorial steps
    always affordable/possible; shorten first walk/delivery; first upgrade
    <5m (+15% prices / +15% money upgrade trick); free camera/cursor;
    on-screen controls; sound-off hints; progress bar starts 25-30%.
12. **Phone/console pass.** Play on phone: tap targets, movement feel, UI
    scale. Console onboarding + completion by device. Cheap-phone perf
    (Samsung A04/A05 class): join time, FPS, memory, Ctrl+Shift+F2 draw calls.
13. **Performance cleanup.** Remove unused assets/cosmetics/event content from
    join path; stream/defer non-essential; fix first-5s death/shock. Verify
    on low-end device + <60s bounce window.
14. **PvP protection.** Bots first match, new-player servers/matchmaking,
    spawn protection, ~50 bots in IO-style filling with real players,
    cheap skin offered after first win.
15. **Instrumentation.** Funnel every tiny step (joined→verb→reward→sell→
    upgrade…), device+source slices, tutorial completion. Biggest drop =
    next fix. One hypothesis, one change, check tomorrow.
