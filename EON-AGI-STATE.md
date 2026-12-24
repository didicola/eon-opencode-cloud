# EON Cloud AGI State

Updated: 2026-12-24T22:47:59Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 49986. Passed: 46977. Failed: 3009. Score: 94.0%.
Self-mods: 1998. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.6%.

Domains: math 3839/4251 (90.3%); logic 1864/2267 (82.2%); string 2427/2517 (96.4%); compare 3881/4030 (96.3%); alphasort 2126/2163 (98.3%); temporal 2087/2135 (97.8%); causal 2133/2140 (99.7%); spatial 2124/2144 (99.1%); creative 2115/2153 (98.2%).
Last run: 2026-12-24T22:46:18.965Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.