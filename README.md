# CarbonVR evaluation data

Evaluation data of the paper *A data readiness framework for grounded large language model embodied carbon
assessment of BIM models in virtual reality* (submitted to Automation in Construction).

The repository holds the spoken questions of the case study and the demonstration, the answer keys frozen before
each run, the scored results of both evaluations, and a script that recomputes the reported results from them.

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
| `results/demonstration` | `*_results.csv`, `*_summary.txt` | The scored answers on the readiness-checked export and on the ReUniXchange export of the same model. |
| `scripts` | `verify_results.py` | Recomputes the reported results from the files above. |
| | `SHA256SUMS.txt` | Checksums of every file. |

## How the answers were scored

Every spoken answer was compared with a reference answer computed independently of the system by a separate Python
implementation, which applies the frozen key to the same export. An answer counts as correct only when every figure
lies within 1% of the reference and exactly the reference elements are highlighted. Where the key gives no figure,
the answer is correct only if the system withheld one for the stated reason or asked which object was meant.

The reference figures in `results` were computed for the object logged when each recording started and priced with
the EC3 category statistics that the system retrieved for that question. The figures written in the answer keys
were computed at freezing for the suggested selection, so they can differ from the scored references.

## Not included

- **EC3 data.** Building Transparency's terms of use do not allow EC3 data to be redistributed. The package
  therefore contains no factor values, percentiles, masses per declared unit or API responses, only the names of
  the EC3 categories. Registered EC3 users can retrieve the category statistics through the EC3 API
  (https://buildingtransparency.org/ec3).
- **API access.** The system calls the OpenAI, Groq and EC3 APIs with the authors' credentials. No keys or online
  services are provided.
- **Models and raw logs.** The BIM models, their exports and the raw session logs are not included. The session
  logs contain EC3 values.

## Verify the reported results

Requires Python 3.8 or later and no extra packages:

```
python scripts/verify_results.py
```

It prints the accuracy per category, the carbon figures compared and their largest deviation, the highlighting
precision and recall, the agreement of the EC3 category choices with the key, the time per stage, the tokens and
cost, and the demonstration outcome on both exports.

## License

Released under the Creative Commons Attribution 4.0 International License (CC BY 4.0). See `LICENSE`.

## Citation

Please cite the paper. Full reference details will be added on publication.
