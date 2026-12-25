# EON Cloud AGI State

Updated: 2026-12-25T13:37:26Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 50421. Passed: 47395. Failed: 3026. Score: 94.0%.
Self-mods: 2015. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.6%.

Domains: math 4132/4549 (90.8%); logic 1870/2278 (82.1%); string 2434/2524 (96.4%); compare 3903/4052 (96.3%); alphasort 2140/2177 (98.3%); temporal 2104/2153 (97.7%); causal 2140/2147 (99.7%); spatial 2136/2156 (99.1%); creative 2132/2171 (98.2%).
Last run: 2026-12-25T13:36:53.024Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.