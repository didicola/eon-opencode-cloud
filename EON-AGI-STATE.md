# EON Cloud AGI State

Updated: 2026-12-21T05:27:19Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 47611. Passed: 44942. Failed: 2669. Score: 94.4%.
Self-mods: 1903. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 74.3%.

Domains: math 2308/2488 (92.8%); logic 1816/2206 (82.3%); string 2365/2450 (96.5%); compare 3829/3974 (96.4%); alphasort 2071/2107 (98.3%); temporal 2041/2083 (98.0%); causal 2071/2078 (99.7%); spatial 2063/2074 (99.5%); creative 2058/2087 (98.6%).
Last run: 2026-12-21T05:23:12.206Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.