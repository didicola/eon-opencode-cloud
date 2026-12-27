# EON Cloud AGI State

Updated: 2026-12-27T13:04:48Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 51561. Passed: 48490. Failed: 3071. Score: 94.0%.
Self-mods: 2061. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.8%.

Domains: math 4763/5187 (91.8%); logic 1915/2330 (82.2%); string 2485/2576 (96.5%); compare 3946/4097 (96.3%); alphasort 2192/2230 (98.3%); temporal 2152/2202 (97.7%); causal 2195/2202 (99.7%); spatial 2185/2206 (99.0%); creative 2178/2217 (98.2%).
Last run: 2026-12-27T13:02:34.264Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.