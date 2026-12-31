# CarbonVR evaluation data

Evaluation data of the paper *Data Readiness of Building Information Models for Reliable Embodied Carbon Answers
from Large Language Models*.

The repository holds the spoken questions of the case study and the demonstration, the answer keys frozen before
each run, the prompts of both LLM calls, the scored results of both evaluations, and a script that recomputes the reported results from them.

## Contents

| Folder | File | Content |
|---|---|---|
| `queries` | `case_study_queries.csv` | The 40 case-study questions (Q01–Q40) with their category, research question and the object selected in the scene when each was spoken (`none` where the question does not use the selection). Q18–Q20 were asked right after Q13, each following the one before. |
| `queries` | `demonstration_queries.csv` | The 10 demonstration questions in the paper's numbering (D1–D10); `log_id` is the ID used in the run logs. |
| `answer_keys` | `case_study_answer_key.csv` | The key frozen before the case-study run. For each question it fixes the scope, the expected outcome (a figure, a refusal or a question back), the elements to highlight, the materials to leave out and the accepted substitute categories. |
| `answer_keys` | `demonstration_answer_key.csv` | The key frozen before the demonstration runs, one key for both exports. |
| `answer_keys` | `KEYS.md` | How and when the keys were frozen, and their checksums. |
| `reference` | `case_study_elements.csv` | Inputs of the reference calculation for every material use of the case-study model: element, category, material, volume, mass, EC3 category and readiness status. |
| `reference` | `case_study_materials.csv` | The 19 materials of the case-study model: whether each is in scope, its EC3 category, quantities and density. |
| `results/case_study` | `results.csv`, `summary.txt` | The scored answer to each of the 40 questions against its reference answer. |
| `results/case_study` | `category_choices.csv` | Each EC3 category chosen by the LLM, compared with the key. |
| `results/case_study` | `stage_latency.csv` | Time per stage for each answer, in milliseconds. |
| `results/case_study` | `tokens.csv` | LLM tokens of each answered question, for the interpretation and category-matching calls. |
| `results/demonstration` | `*_results.csv`, `*_summary.txt` | The scored answers on the readiness-checked export, on the same export with the designer's answers withheld (`answers_withheld_*`) and on the ReUniXchange export of the same model. |
| `results/demonstration` | `answers_withheld_reconstruction.csv`, `answers_withheld_llm_decisions.csv` | What the reconstruction without the designer's answers changed, and the LLM decisions of both runs side by side. |
| `results/demonstration` | `stage_latency.csv` | Time per stage for each demonstration answer on both exports, in milliseconds. |
| `results/demonstration` | `tokens.csv` | LLM tokens of each demonstration answer on both exports, for the interpretation and category-matching calls. |
| `ontology` | `carbon_readiness_ontology.ttl` | The carbon readiness ontology in machine-readable form (OWL in Turtle): the Revit terms with their IFC counterparts, the material use, the five ordered readiness rules with their questions and options, the statuses, the cut-off and the readiness measures. |
| `prompts` | `query_interpreter_prompt.txt` | The prompt of the LLM call that turns each spoken question into a structured scope, as sent, with the parts filled in at run time marked. |
| `prompts` | `category_matcher_prompt.txt` | The prompt of the LLM call that chooses an EC3 category for each material, with the parts filled in at run time marked. It contains no EC3 names, units, masses or descriptions. |
| `prompts` | `scope_schema.json` | The JSON format of the scope that the interpretation call returns, and how the app reads each key. |
| `scripts` | `verify_results.py` | Recomputes the reported results from the files above. |
| | `SHA256SUMS.txt` | Checksums of every file. |

## How the answers were scored

Every spoken answer was compared with a reference answer computed separately from the system by a second Python
implementation, which applies the frozen key to the same export. An answer counts as correct only when every figure
lies within 1% of the reference and exactly the reference elements are highlighted. Where the key gives no figure,
the answer is correct only if the system withheld one for the stated reason or asked which object was meant.

The reference figures in `results` were computed for the object logged when each recording started and priced with
the EC3 category statistics that the system retrieved for that question. The figures written in the answer keys
were computed at freezing for the suggested selection, so they can differ from the scored references.

The answers-withheld run asked the ten demonstration questions again, with the recorded transcripts, selections and
EC3 statistics and the same LLMs, on the Carbon Readiness export rebuilt by the plug-in's own export code without the
designer's seven stored answers. Re-applying the answers to the rebuilt model gives back the original export exactly.
The run is scored twice: against the demonstration key (`answers_withheld_results.csv`), and against what the rebuilt
export supports (`answers_withheld_no_answer_key_results.csv`, rules in `answer_keys/KEYS.md`).

Two records document the reconstruction and its control:

- `answers_withheld_reconstruction.csv` compares every field of the two exports. Only the fields that the seven answers
  had set changed: the densities and the one identity of seven materials, the status and mass of their 56 uses, and the
  readiness summary. No element field changed. The last rows give the counts of fields compared and the round-trip check.
- `answers_withheld_llm_decisions.csv` lists, for each question, the interpreted scope and each material's EC3 category
  name in the original run and in the answers-withheld run. All ten scopes and all four category choices are the same.

## The carbon readiness ontology

`ontology/carbon_readiness_ontology.ttl` states the ontology of the paper (Fig. 2, Eqs. 1–4 and Table 2) as OWL
classes, properties and individuals, using only RDF, RDFS, OWL and XSD.
- **Part A** holds the terms Revit already has. These are building, level, category, family, type, instance, material
  and layer, with their properties. Each term carries its IFC counterpart (`cr:ifcCounterpart`), and values are looked
  up in the order instance, type, family and category.
- **Part B** defines the material use, Mu = (e, m, f, Q), and the five rules E0 to R3. Each rule gives its order, its
  test, the status when it fails, the fixed question, the answer options and the level at which it is asked.
- Part B also holds the cut-off and the three readiness measures. The rules and thresholds are those of the Carbon
  Readiness plug-in 0.1.2.

## Not included

- **EC3 data.** Building Transparency's terms of use do not allow EC3 data to be redistributed. The package
  therefore contains no factor values, percentiles, masses per declared unit or API responses, only the names of
  the EC3 categories. Registered EC3 users can retrieve the category statistics through the EC3 API
  (https://buildingtransparency.org/ec3).
- **Models and raw logs.** The BIM models, their exports and the raw session logs are not included. The session
  logs contain EC3 values.

## Verify the reported results

Requires Python 3.8 or later and no extra packages:

```
python scripts/verify_results.py
```

It prints the accuracy per category, the carbon figures compared and their largest deviation, the highlighting
precision and recall, the agreement of the EC3 category choices with the key, the time per stage, the tokens and
cost, and the demonstration outcome on both exports and with the designer's answers withheld.

## License

Released under the Creative Commons Attribution 4.0 International License (CC BY 4.0). See `LICENSE`.

## Citation

Please cite the paper. Full reference details will be added on publication.
