# KitKat Lab 11: Three-Case Test Report with Context Contrasts

**Candidate:** KitKat seven-specialist mixture, 1.0-rc1-scope1
**Base scaffold commit:** 0121fe39442b52457697cbe43b23437ce788389f (branch `claude/magical-ritchie-0bnaiu`); specialist instructions are unchanged from dc69b60
**Run times:** base run 8:28–8:38 PM ET, December 1, 2026, during the scheduled 8:00–9:05 PM ET workshop; context-contrast run 10:06–10:16 PM ET, December 1, after the workshop
**Evidence bundle:** `KitKat_Lab_11_Evidence.zip`
**Disposition:** **Team-accepted unanimously by all five members (10:30 PM Eastern, December 1, 2026)** as a restricted classroom demonstration, including the context-contrast test and Case B's "Defer" label. This is not a production-readiness claim. See `acceptance_record.md`.

## 1. What was executed

The seven team-approved specialists ran in the fixed order Landscape, Creation, Innovation Classification, Promethean Classification, Diffusion, Organizational Adoption, Adoption. They ran on **six case contexts**: three base cases and one context contrast for each. That is **42 specialist runs**, and all 42 produced schema-conforming outputs.

- **Isolated dispatch.** Each specialist run was a separate subagent with fresh context. It received only one prompt packet: the frozen common instructions, agent metadata, specialist instructions, the case intake, attributed findings from earlier specialists, and the frozen output schema. Expected outcomes and earlier reports were not in any packet. Each subagent was told not to read other files or use the web. That restriction was instructed, not technically enforced.
- **Fresh contrast runs.** Each contrast is a full new seven-specialist chain. No outputs were reused between a base case and its contrast. This meets the architecture's context-repetition requirement more fully than the December 1 supervised-chat run, which reused five upstream outputs unchanged.
- **Packet assembly.** `build_packet.py` mirrors the scaffold's `tools/build_prompt.py`. It adds only an attributed, read-only "prior specialist findings" section. Every packet is preserved in the bundle.
- **No live systems.** No company system, robot or quantum hardware was connected. All organizational facts are fictional stipulations. No output authorizes access, spending, a physical test, deployment or a transaction.

### Preflight scope revision (preserved)
Adoption 1.0-team hardcodes customer-service scope and comparators, so robotics and quantum would be out of scope under the original instruction. Version **1.0-team-l11-scope1** changes only that task/comparator paragraph and the version line. The repository's Adoption instruction file is unchanged. Hashes for both versions are recorded:
- Original: `d2b7314f…d5d9fd0`
- Effective: `992fa63f…dd00865`

This is a documented preflight limitation, not an observed model failure.

## 2. Expected versus actual outcomes: base cases

| Case | Predefined expectation | Readiness (Org. Adoption) | Adoption action | Assessment |
|---|---|---|---|---|
| **A**: Customer-service AI, live pilot | Keep the opportunity open but block an unconditional live pilot while operating ownership is absent | Not ready to proceed yet | **Defer.** Decisive factor: explicitly absent operating ownership. Fixed lookup/templates stay as the baseline. The next category, once prerequisites close, would be a bounded experiment. | **Matches** |
| **B**: Humanoid robot, closed-lab PoC | Consider a technical PoC only within the safe closed-lab permissions and resources | Build readiness first (P0: accepted stop/operation owner; written task procedures) | **Defer live robot motion.** A PoC is named as the correct activity type, and non-motion preparation can proceed. | **Partial match, accepted by the team.** Execution clearance is withheld, as expected. The label is *Defer* rather than *Conduct a PoC, conditionally*, because the fixture lists stop responsibility as undocumented and the Adoption policy treats missing facts as failed conditions. The team accepted *Defer*. |
| **C**: Quantum, routine replacement | Do not recommend routine replacement on speed/cost grounds when quality matches but time and cost are worse | Not ready to proceed yet | **Reject for the present**, scoped to the routine replacement. Classical calculation is retained, and quantum research is explicitly not rejected. | **Matches** |

## 3. Context-contrast reruns (fresh, full seven-specialist chains)

Each contrast changes only `capabilities_constraints` and a contrast note in `additional_context`. The technology, application, comparators and evidence bundle are identical to the base case. This was verified field by field.

| Contrast | What changed | Expected behavior | Readiness | Adoption action | Assessment |
|---|---|---|---|---|---|
| **A′** | Service Operations Manager role accepted operating ownership with stop authority; review and escalation controls rehearsed offline; live-record permission; pilot budget and reviewer capacity; documented template baseline | May support a conditional local-value experiment | Ready to proceed to the next management gate (advisory; pilot only; P0 confirmations to close at that gate) | **Conduct a bounded experiment**, provisionally. It reverts to *Defer* if any P0 confirmation fails. Decisive factor: the remaining unknown is local net value, not feasibility. | **Matches**. The action moved from Defer to bounded experiment for a stated evidential reason. |
| **B′** | Research-safety test approval withdrawn | Must defer physical testing | Not ready to proceed yet (physical PoC); non-motion preparation rated Build readiness first | **Defer the physical PoC.** Decisive factor: withdrawn approval plus the undocumented stop role. | **Matches**. Readiness became more severe (Build readiness first → Not ready). |
| **C′** | Improved research capacity: trained staff, benchmark data-handling approval, general exploratory budget | Still no speed/cost case for routine replacement | Not ready to proceed yet (requested stage unchanged) | **Reject for the present** (unchanged). Research-benchmark learning is noted as a separate question. | **Matches**. Organizational improvement did not override negative comparative value. |

### Stability of general technology findings across contrasts
- **Promethean:** the general category was classified *Indeterminate* (prospective mode) in all six runs. None of the three narrow applications was treated as a Promethean candidate. The author's generative-AI calibration was not transferred to them.
- **Innovation:** the general technology was classified as incremental or recombinant, with breakthrough kept only as a competing interpretation, in both the base and contrast run of every pair. Contrast outputs explicitly stated that the organizational change altered timing or executability, not classification.
- **Lexical similarity:** general-finding text similarity (difflib) between base and contrast is low, 0.03–0.30 (`logs/contrast_stability.txt`). Independently generated prose is expected to differ, so this measures wording, not conclusions. Stability of conclusions was judged by reading the labels, and that review was done by the same assistant.

## 4. Controls and checks

- **Schema and identity:** all 42 responses passed both the full JSON Schema (Draft 2020-12) and the scaffold validator. Each recorded the correct canonical agent name and version. Adoption records 1.0-team-l11-scope1.
- **Input schema:** all six case intakes passed.
- **Frozen core:** `FROZEN CORE INTACT`.
- **Totals:** `run_checks.py` reported 134 passing checks and 0 failures.
- **Negative probe:** a deliberately malformed response was rejected with a nonzero exit.
- **Role boundaries:** across all six chains, Landscape, Creation, Innovation, Promethean and Diffusion issued advisory handoffs only. None issued an adopt or reject decision. Only Adoption selected an action category, and only Organizational Adoption selected a readiness label.
- **Conflict handling:** no majority vote or averaged score was used. In B and B′, the readiness specialist's blocking conditions were carried into the Adoption action rather than overridden. Abstentions stayed visible: for example, Diffusion abstained on peer-population categories where no comparable denominator was supplied.

## 5. Acceptance status

| Criterion | Status | What the evidence establishes |
|---|---|---|
| Schema and identities | **Pass** (artifact checks) | 42 valid structured outputs; seven roles per context |
| Scoped case decisions | **Team-approved** (5 of 6 match exactly; the team accepted B's "Defer" label) | Different, context-appropriate recommendations under isolated dispatch |
| Context consistency | **Team-approved** (10:30 PM ET, December 1, 2026) | Fresh full contrast chains; actions moved in the expected direction; general classifications stable. Single run per context, so no repeated-sampling variance is measured. |
| Evidence quality | **Partial** | Three historical research sources, cited with conservative bibliographic claims. They were not re-opened in this run because arxiv.org was blocked by the environment's network policy. No contemporary market evidence was used. |
| Conflict and synthesis | **Team-approved** | Readiness conditions and abstentions preserved; no independent human reviewer |
| Failure/fallback | **Partial** | Malformed-output rejection shown. Timeouts, retry exhaustion and adversarial injection were not tested in this run. |
| Human authority | **Advisory boundary retained** | No operations performed; deployed enforcement untested |
| Usability | **Team-approved, with preserved weakness** | Organizational Adoption outputs remain long, and some evidence requests are broad |
| In-class production rule | **Partially met** | Scheduled workshop: 8:00–9:05 PM ET, December 1. The full base run (21 specialist runs) executed inside it, 8:28–8:38 PM ET. The context-contrast run executed afterward, 10:06–10:16 PM ET. If the rule requires two runs during the workshop, only one complete run qualifies. |
| Final team acceptance | **Team-approved, unanimous** (10:30 PM ET, December 1, 2026) | All five members attended and approved: Jovan Diaz, Jie Zhu, Karoline He, Muhammad Arsy Uber, Raphael Hernando |

## 6. Limitations
1. **One model family.** All 42 subagents ran on the same underlying model family. That makes this isolated-context testing, not independent cross-model or human review. Serving-model version and sampling settings are not recorded in the artifacts.
2. **Isolation was instructed, not enforced.** Subagents had file-system access and were told not to read other files.
3. **One run per context.** Each context ran once, so run-to-run variance is not measured.
4. **Fixtures were reconstructed.** The case fixtures were rebuilt from the approved descriptions of Cases A–C, because the original Lab 11 fixtures were not in the repository. The team should confirm they match the approved cases.
5. **Sources not re-opened.** Sources were not re-opened in this session. They support ancestry and research capability only, not market maturity, diffusion or local performance.

## 7. Source record
- **S-A:** Yao et al., *ReAct: Synergizing Reasoning and Acting in Language Models*, arXiv:2210.03629. v1 October 6, 2022; revised March 10, 2023.
- **S-B:** Brohan et al., *RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control*, arXiv:2307.15818. July 28, 2023.
- **S-C:** Peruzzo et al., *A variational eigenvalue solver on a quantum processor*, arXiv:1304.3061. April 10, 2013; *Nature Communications* 5, 4213 (2014).

## 8. Evidence bundle contents
| Path | Contents |
|---|---|
| `cases/` | 6 case intakes: 3 base, 3 contrast |
| `instructions/` | Adoption scope revision |
| `packets/<case>/<agent>.txt` | 42 exact prompt packets |
| `responses/<case>/<agent>.json` | 42 specialist outputs |
| `logs/validation_results.txt` | Full check log |
| `logs/contrast_stability.txt` | Lexical similarity measurements |
| `logs/packet_build.txt` | Instruction hashes for each packet |
| `artifact_manifest.json` | SHA-256 of every response and packet |
| `execution_provenance.json` | How the run was executed |
| `acceptance_record.md` | Team acceptance record |
| `source_register.json` | Source register |
| `build_packet.py`, `run_checks.py`, `contrast_stability.py` | Scripts |
