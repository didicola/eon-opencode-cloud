# EON Cloud AGI State

Updated: 2026-12-24T05:57:13Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 49496. Passed: 46501. Failed: 2995. Score: 93.9%.
Self-mods: 1978. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.7%.

Domains: math 3473/3881 (89.5%); logic 1846/2249 (82.1%); string 2411/2501 (96.4%); compare 3873/4022 (96.3%); alphasort 2116/2153 (98.3%); temporal 2080/2127 (97.8%); causal 2116/2123 (99.7%); spatial 2113/2132 (99.1%); creative 2107/2145 (98.2%).
Last run: 2026-12-24T05:56:35.001Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.