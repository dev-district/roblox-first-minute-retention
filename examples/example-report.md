# Example (fictional fishing game, code+video audit)

**Verdict:** Bounce-risk High · Score 41/100 · Confidence Medium
Jimmy spawns facing a shop pop-up, casts first at 48s, first fish at 95s.
Single best fix: glowing fish pond in front of spawn, cast in 5s.

Timeline: spawn 0s (facing shop) · core verb 48s (target 5-10) · reward 95s
(target ≤30) · next goal never shown · gift none, shop at 2s · upgrade 12,000
coins at ~2m (unaffordable). Evidence: video t=0:02 pop-up, t=0:48 first cast;
`ShopGui.lua:14` opens on join; `Upgrades.lua:31` cost 12000.

Ranked fixes:
1. [Critical] Move spawn facing pond + glowing cast spot; defer shop/daily/
   group until after first fish. Effort S. Verify: cast ≤10s, pop-ups at join=0.
2. [Critical] First cast guaranteed big fish + coins before 30s, louder than
   normal. Effort S. Verify funnel joined→cast→first fish.
3. [High] Show next rod (10-min goal) on a sign by pond; first upgrade
   affordable <5m. Effort M. Verify upgrade purchase rate.
4. [High] Delete 6-line tutorial text; arrow pond→sell stand, disappears done.

Fix menu: reply numbers, `fix all`, or `none`. Recommendation: #1 only,
ship, check 0-60s bounce + funnel tomorrow.
