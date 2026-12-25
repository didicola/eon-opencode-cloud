# EON Cloud AGI State

Updated: 2026-12-25T05:52:28Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 50191. Passed: 47171. Failed: 3020. Score: 94.0%.
Self-mods: 2006. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.6%.

Domains: math 3976/4393 (90.5%); logic 1864/2267 (82.2%); string 2434/2524 (96.4%); compare 3891/4040 (96.3%); alphasort 2129/2166 (98.3%); temporal 2093/2142 (97.7%); causal 2133/2140 (99.7%); spatial 2133/2153 (99.1%); creative 2126/2165 (98.2%).
Last run: 2026-12-25T05:44:57.275Z.
Transfer probe: causal -> math delta -0.2 (base 0.2 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.