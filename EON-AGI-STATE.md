# EON Cloud AGI State

Updated: 2026-12-30T06:09:49Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 53111. Passed: 49915. Failed: 3196. Score: 94.0%.
Self-mods: 2123. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.6%.

Domains: math 5571/6049 (92.1%); logic 1963/2394 (82.0%); string 2551/2645 (96.4%); compare 4012/4167 (96.3%); alphasort 2256/2296 (98.3%); temporal 2220/2271 (97.8%); causal 2257/2265 (99.6%); spatial 2257/2280 (99.0%); creative 2252/2294 (98.2%).
Last run: 2026-12-30T06:04:17.948Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.