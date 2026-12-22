# EON Cloud AGI State

Updated: 2026-12-22T22:59:09Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 48706. Passed: 45830. Failed: 2876. Score: 94.1%.
Self-mods: 1947. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 73.3%.

Domains: math 2922/3236 (90.3%); logic 1840/2240 (82.1%); string 2395/2482 (96.5%); compare 3864/4009 (96.4%); alphasort 2106/2143 (98.3%); temporal 2073/2119 (97.8%); causal 2104/2111 (99.7%); spatial 2092/2111 (99.1%); creative 2087/2124 (98.3%).
Last run: 2026-12-22T22:50:54.902Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.