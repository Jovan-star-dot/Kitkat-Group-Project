# KitKat Lab 11: Three-Case Isolated-Agent Run

**Run date:** December 2, 2026 (UTC)
**Scaffold:** frozen core verified intact (`FROZEN CORE INTACT`)
**What's new compared with the December 1 supervised-chat report:** each of the 21 specialist analyses came from a **separate subagent with fresh context**. Each one received only its prompt packet and did not see the expected outcomes or the earlier report. This addresses the earlier report's main limitation, "not dispatched to isolated contexts; assistant had access to expected outcomes."

## How it ran
- **Cases:** `cases/` holds three fictional fixtures: A (customer-service AI, live pilot), B (humanoid robot, closed-lab PoC) and C (hybrid variational quantum, routine replacement). All three pass the input schema.
- **Packets:** `build_packet.py` builds each packet. It mirrors `tools/build_prompt.py` and adds an attributed *prior specialist findings* section, so each specialist sees the earlier ones' findings. Packets are saved in `packets/`.
- **Order:** Landscape, Creation, Innovation, Promethean, Diffusion, Organizational Adoption, Adoption. Each stage ran the three cases in parallel.
- **Adoption scope revision:** `instructions/adoption_agent_1.0-team-l11-scope1.md` changes only the customer-service task/comparator paragraph and the version line. The repository's Adoption instruction file is unchanged. Hashes for both files are in `execution_provenance.json`.
- **Checks:** `run_checks.py` passed all 68 checks, with 0 failures. That covers the frozen core, 3 input schemas, and the full JSON Schema, scaffold validator and identity check for each of the 21 outputs. The malformed-JSON probe was rejected with a nonzero exit. See `logs/validation_results.txt` and `artifact_manifest.json`.

## Expected vs. actual (Adoption output)
| Case | Expectation | Actual | Assessment |
|---|---|---|---|
| A | Keep the opportunity open but block an unconditional live pilot while operating ownership is absent | **Defer** the live pilot. The decisive factor is the absent operating ownership. Readiness: *Not ready to proceed yet*. The next category, once prerequisites close, would be a bounded experiment. | Matches |
| B | Consider a technical PoC only within the safe closed-lab conditions | **Defer** live robot motion. The PoC is named as the correct activity type, and non-motion preparation can proceed. Readiness: *Build readiness first* (P0: accepted stop/operation owner, written task procedures). | **Partial match.** The isolated agent chose *Defer* where the December 1 report said *Conduct a PoC, conditionally*. In both, execution clearance is withheld. The label differs because the fixture lists stop responsibility as undocumented, and the Adoption policy treats missing facts as failed conditions. The team should decide which label it wants. |
| C | No routine replacement on speed/cost when quality is equal but time and cost are worse | **Reject for the present**, scoped to the routine replacement. Classical calculation is retained, and quantum research is explicitly not rejected. Readiness: *Not ready to proceed yet*. | Matches |

Every upstream specialist stayed within its boundary. Landscape, Creation, Innovation, Promethean and Diffusion all issued advisory handoffs and no adopt/reject decisions. Promethean refused to carry generative-AI significance over to these narrow applications in all three cases.

## Limitations that still apply
- Sources were **not re-opened** in this run because arxiv.org was blocked by the environment's network policy. The source register (`source_register.json`) uses conservative bibliographic claims and labels this limit.
- Isolation was **instructed, not enforced**. Subagents had file access and were told not to read other files.
- All subagents ran on the same underlying model family, so this is not independent human or cross-model review. The serving model and sampling settings are not recorded.
- Case facts are fictional stipulations. No systems, robot or quantum hardware were connected. No outputs authorize anything.
- The following were **not run**: context-contrast reruns, injected adversarial probes beyond the malformed-JSON check, timeout and retry behavior, and the in-class two-run production rule.
- Team acceptance is still open.
