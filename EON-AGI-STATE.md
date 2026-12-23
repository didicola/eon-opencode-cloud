# EON Cloud AGI State

Updated: 2026-12-23T05:53:27Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 48911. Passed: 45994. Failed: 2917. Score: 94.0%.
Self-mods: 1955. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 73.1%.

Domains: math 3053/3402 (89.7%); logic 1845/2247 (82.1%); string 2400/2487 (96.5%); compare 3864/4009 (96.4%); alphasort 2109/2146 (98.3%); temporal 2074/2120 (97.8%); causal 2112/2119 (99.7%); spatial 2097/2116 (99.1%); creative 2089/2126 (98.3%).
Last run: 2026-12-23T05:52:52.232Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.