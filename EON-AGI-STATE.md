# EON Cloud AGI State

Updated: 2026-12-26T21:43:34Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 51146. Passed: 48097. Failed: 3049. Score: 94.0%.
Self-mods: 2044. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.8%.

Domains: math 4541/4958 (91.6%); logic 1895/2310 (82.0%); string 2467/2557 (96.5%); compare 3929/4080 (96.3%); alphasort 2171/2209 (98.3%); temporal 2133/2182 (97.8%); causal 2174/2181 (99.7%); spatial 2169/2189 (99.1%); creative 2164/2203 (98.2%).
Last run: 2026-12-26T21:36:41.972Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.