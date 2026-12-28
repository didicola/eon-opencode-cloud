# EON Cloud AGI State

Updated: 2026-12-28T06:12:51Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 52056. Passed: 48939. Failed: 3117. Score: 94.0%.
Self-mods: 2081. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.7%.

Domains: math 5004/5453 (91.8%); logic 1931/2348 (82.2%); string 2511/2603 (96.5%); compare 3969/4120 (96.3%); alphasort 2211/2249 (98.3%); temporal 2173/2223 (97.8%); causal 2215/2222 (99.7%); spatial 2210/2233 (99.0%); creative 2204/2244 (98.2%).
Last run: 2026-12-28T06:07:16.567Z.
Transfer probe: causal -> math delta 0.2 (base 0 / transfer 0.2).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.