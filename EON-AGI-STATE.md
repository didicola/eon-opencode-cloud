# EON Cloud AGI State

Updated: 2026-12-29T01:48:06Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 52386. Passed: 49237. Failed: 3149. Score: 94.0%.
Self-mods: 2094. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.6%.

Domains: math 5187/5651 (91.8%); logic 1941/2364 (82.1%); string 2515/2608 (96.4%); compare 3985/4136 (96.3%); alphasort 2229/2269 (98.2%); temporal 2191/2242 (97.7%); causal 2227/2235 (99.6%); spatial 2218/2241 (99.0%); creative 2215/2256 (98.2%).
Last run: 2026-12-29T01:38:12.289Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.