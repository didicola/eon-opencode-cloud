# EON Cloud AGI State

Updated: 2026-12-27T05:36:21Z
Worker: agi-cloud-v10 (v10); store=do-storage.
Cycles: 51341. Passed: 48277. Failed: 3064. Score: 94.0%.
Self-mods: 2052. Lessons: 50. Provisions: 32. Goals: 20.
Best prompt: direct. LLM accuracy: 72.8%.

Domains: math 4641/5065 (91.6%); logic 1904/2319 (82.1%); string 2473/2563 (96.5%); compare 3940/4091 (96.3%); alphasort 2183/2221 (98.3%); temporal 2144/2194 (97.7%); causal 2184/2191 (99.7%); spatial 2174/2195 (99.0%); creative 2170/2209 (98.2%).
Last run: 2026-12-27T05:31:38.348Z.
Transfer probe: causal -> math delta 0 (base 0 / transfer 0).
Driver: armed.


Architecture map: https://github.com/didicola/eon-opencode-cloud/blob/main/ARCHITECTURE.md
Known gaps: termux2 .3 last up 2026-10-21, LAN unverified 2026-10-27; ubuntu .72 phone-unreachable; Vercel read-only. /health is a 200-for-all stub; this card uses /self + /state + /driver.
No secrets in this card.