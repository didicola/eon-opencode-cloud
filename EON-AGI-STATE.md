# EON Cloud AGI State

Updated: 2026-12-20T21:30:19Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 47376. Passed: 44752. Failed: 2624. Score: 94.5%.
Self-mods: 1894. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 74.6%.

Domains: math 2190/2337 (93.7%); logic 1805/2194 (82.3%); string 2360/2445 (96.5%); compare 3822/3965 (96.4%); alphasort 2058/2094 (98.3%); temporal 2031/2071 (98.1%); causal 2060/2067 (99.7%); spatial 2060/2070 (99.5%); creative 2054/2083 (98.6%).
Last run: 2026-12-20T21:20:23.413Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.