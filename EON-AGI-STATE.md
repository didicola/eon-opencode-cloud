# EON Cloud AGI State

Updated: 2026-12-31T06:08:44Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 53541. Passed: 50316. Failed: 3225. Score: 94.0%.
Self-mods: 2140. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.6%.

Domains: math 5801/6293 (92.2%); logic 1989/2420 (82.2%); string 2569/2663 (96.5%); compare 4027/4183 (96.3%); alphasort 2278/2318 (98.3%); temporal 2236/2288 (97.7%); causal 2281/2289 (99.7%); spatial 2272/2296 (99.0%); creative 2265/2307 (98.2%).
Last run: 2026-12-31T06:00:44.492Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.