# EON Cloud AGI State

Updated: 2026-12-20T17:15:03Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 47256. Passed: 44653. Failed: 2603. Score: 94.5%.
Self-mods: 1889. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 74.6%.

Domains: math 2129/2262 (94.1%); logic 1799/2188 (82.2%); string 2359/2444 (96.5%); compare 3818/3958 (96.5%); alphasort 2051/2087 (98.3%); temporal 2026/2064 (98.2%); causal 2057/2064 (99.7%); spatial 2057/2067 (99.5%); creative 2051/2080 (98.6%).
Last run: 2026-12-20T17:13:28.710Z.
Transfer probe: causal -> math delta 0.2 (base 0 / transfer 0.2).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.