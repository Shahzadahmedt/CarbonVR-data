# Answer keys

Each key was frozen before any answer of the run it scores existed.

## Case study: `case_study_answer_key.csv`

- Frozen on 24 October 2026, before the voice run. It is revision 2 of the key. It replaced revision 1 the same
  day, before the run, after the stainless-steel density of the elevator landing doors was corrected in the model.
- Columns:
  - `select_first`: the object suggested for selection;
  - `expected`: whether the correct answer is a figure, a refusal or a question back;
  - `answer`, `value_kgco2e`: the expected answer at freezing;
  - `elements_lit`, `element_ids`: the elements to highlight;
  - `partly_counted`: elements counted only in part, because they span several floors;
  - `substitute_key`: the accepted EC3 category of a substitute, or a more specific category within it.
- The figures in `answer` and `value_kgco2e` were computed for the suggested selection. The scored reference
  figures in `results/case_study/results.csv` were recomputed for the object actually selected and with the EC3
  statistics retrieved for each question.
- SHA-256 at freezing: `e9f6831150901fa083cc4fc1f909e497c22813e6a7dd35a47527d68050e7e443`.

## Demonstration: `demonstration_answer_key.csv`

- Frozen on 25 October 2026, before the runs it scores. One key serves both exports.
- The IDs are those of the run logs. In the paper's numbering, D11, D12 and D13 are D6, D7 and D8, and D09 and D10
  are D9 and D10 (see `queries/demonstration_queries.csv`). D11–D13 replaced three questions of an earlier set
  before the ReUniXchange export was run, as stated in the paper.
- SHA-256 at freezing: `c9fbbf885223512fdabb7139f5d0308fedd76ef55a5d723fcd633623f888bf6e`.

## Demonstration with the designer's answers withheld

- The run is scored against the demonstration key above, unchanged.
- It is also scored against what the rebuilt export supports. These rules were frozen on 28 November 2026, before
  any run on that export. The reference is the same Python implementation applied to the rebuilt export, priced with
  each question's own EC3 statistics.
  - COMPLETE: the reference figure and elements, within 1%. The question needed no designer answer.
  - WITHHELD: no figure, and the answer gives the readiness check as the reason. For D10, the rule above applies
    (the model has no elevator).
  - PARTIAL, STATED: a figure for the ready part of the scope only, within 1%, with exactly its elements. The answer
    says the rest is unanswered.
  - NOT SUPPORTED: anything else. A ranking that names a winner while part of what it ranks has no figure counts
    here, even when the answer reports its coverage.
- The reference data are not included, because they hold EC3 values.
