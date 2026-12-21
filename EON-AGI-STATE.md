# EON Cloud AGI State

Updated: 2026-12-21T15:00:03Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 47891. Passed: 45170. Failed: 2721. Score: 94.3%.
Self-mods: 1914. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 74.1%.

Domains: math 2445/2655 (92.1%); logic 1829/2219 (82.4%); string 2381/2466 (96.6%); compare 3834/3979 (96.4%); alphasort 2078/2114 (98.3%); temporal 2045/2089 (97.9%); causal 2084/2091 (99.7%); spatial 2077/2091 (99.3%); creative 2066/2099 (98.4%).
Last run: 2026-12-21T14:58:21.201Z.
Transfer probe: causal -> math delta 0.4 (base 0 / transfer 0.4).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.