# EON Cloud AGI State

Updated: 2026-12-22T13:53:36Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 48441. Passed: 45619. Failed: 2822. Score: 94.2%.
Self-mods: 1936. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 73.6%.

Domains: math 2758/3027 (91.1%); logic 1833/2227 (82.3%); string 2395/2482 (96.5%); compare 3859/4004 (96.4%); alphasort 2093/2130 (98.3%); temporal 2065/2110 (97.9%); causal 2094/2101 (99.7%); spatial 2092/2111 (99.1%); creative 2087/2124 (98.3%).
Last run: 2026-12-22T13:43:09.272Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.