# EON Cloud AGI State

Updated: 2026-12-23T13:38:19Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 49136. Passed: 46188. Failed: 2948. Score: 94.0%.
Self-mods: 1964. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.9%.

Domains: math 3206/3578 (89.6%); logic 1845/2248 (82.1%); string 2409/2498 (96.4%); compare 3866/4012 (96.4%); alphasort 2109/2146 (98.3%); temporal 2074/2120 (97.8%); causal 2116/2123 (99.7%); spatial 2107/2126 (99.1%); creative 2098/2135 (98.3%).
Last run: 2026-12-23T13:34:49.798Z.
Transfer probe: causal -> math delta -0.2 (base 0.2 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.