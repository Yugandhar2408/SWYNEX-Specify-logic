# Task 01: Specify Logic — Digital Controller Project

## 1. Project Overview
This submission specifies the combinational truth table, Boolean logic equation, clock/reset assumptions, and validation test evidence for the simulated digital controller project (**Swynex Technologies — VLSI Design Internship, Curriculum V2 / Task 01**).

All inputs are **synthetic practice records** provided in `practice-data.csv` and `data-dictionary.csv`. No personal records, credentials, or production systems are used.

## 2. Files & Original-to-Output Workflow
| File | Role |
| --- | --- |
| `practice-data.csv` | Original synthetic input (16 records, 6 fields; unmodified). |
| `data-dictionary.csv` | Original field definitions and synthetic examples (unmodified). |
| `validation-template.csv` | Original blank validation template (unmodified). |
| `truth-table.csv` | Working output verifying all 16 truth-table combinations against `expected_output`. |
| `validation-results.csv` | Completed validation log covering normal, missing-input, and constraint-violation cases. |
| `README.md` | Report documenting assumptions, tools, steps, validation results, and limitations. |

## 3. Clock, Reset & Logic Assumptions
* **Logic type:** Combinational evaluation of `expected_output` based on the 4 single-bit inputs (`reset`, `enable`, `input_a`, `input_b`). No clock column is present in `practice-data.csv`.
* **Clock assumption (if implemented as synchronous RTL):** Rising-edge triggered (`posedge clk`) register capturing the next-state output on each active clock edge.
* **Reset assumption:** **Active-high (`reset = 1`) with highest priority.** Whenever `reset = 1`, the output is forced to `0` regardless of `enable`, `input_a`, or `input_b` (verified by T09–T16).
* **Enable assumption:** **Active-high (`enable = 1`).** When `reset = 0` and `enable = 0`, the output remains `0` regardless of `input_a` and `input_b` (T01–T04).
* **Missing/invalid input policy:** Missing or empty values are **never silently replaced** with `0` or defaults; any missing or non-binary (`notin {0, 1}`) value must raise an explicit validation error.

### Derived Boolean Equation
From the 16-row truth table, `expected_output = 1` **only** for case **T08** (`reset=0`, `enable=1`, `input_a=1`, `input_b=1`):
```text
output = (~reset) & enable & input_a & input_b
```

## 4. Truth Table (16 / 16 PASS)
| case_id | reset | enable | input_a | input_b | expected_output | observed_output | match |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| T02 | 0 | 0 | 0 | 1 | 0 | 0 | PASS |
| T03 | 0 | 0 | 1 | 0 | 0 | 0 | PASS |
| T04 | 0 | 0 | 1 | 1 | 0 | 0 | PASS |
| T05 | 0 | 1 | 0 | 0 | 0 | 0 | PASS |
| T06 | 0 | 1 | 0 | 1 | 0 | 0 | PASS |
| T07 | 0 | 1 | 1 | 0 | 0 | 0 | PASS |
| T08 | 0 | 1 | 1 | 1 | 1 | 1 | PASS |
| T09 | 1 | 0 | 0 | 0 | 0 | 0 | PASS |
| T10 | 1 | 0 | 0 | 1 | 0 | 0 | PASS |
| T11 | 1 | 0 | 1 | 0 | 0 | 0 | PASS |
| T12 | 1 | 0 | 1 | 1 | 0 | 0 | PASS |
| T13 | 1 | 1 | 0 | 0 | 0 | 0 | PASS |
| T14 | 1 | 1 | 0 | 1 | 0 | 0 | PASS |
| T15 | 1 | 1 | 1 | 0 | 0 | 0 | PASS |
| T16 | 1 | 1 | 1 | 1 | 0 | 0 | PASS |

## 5. Validation Test Results
| test_id | test_case | expected | observed | pass_fail | evidence |
| --- | --- | --- | --- | --- | --- |
| T01 | Normal input | output=1 | output=1 | PASS | `eval_controller_logic(0, 1, 1, 1)` => OK: reset=0, enable=1, a=1, b=1 -> out=1 |
| T02 | Missing or empty input | ERROR: Missing or empty value in input_a (do not silently replace) | ERROR: Missing or empty value in 'input_a' | PASS | `eval_controller_logic(0, 1, '', 1)` => ERROR: Missing or empty value in 'input_a' |
| T03 | Constraint violation | ERROR: Constraint violation in enable=2 (must be binary 0 or 1) | ERROR: Constraint violation in 'enable=2' (must be binary 0 or 1) | PASS | `eval_controller_logic(0, 2, 1, 1)` => ERROR: Constraint violation in 'enable=2' (must be binary 0 or 1) |

## 6. Tools & Limitations
* **Tools:** Python 3 with `pandas`.
* **Limitations:** No timing/gate-delay modeling, no explicit clock signal in dataset (synchronous `posedge clk` is an assumption), and all inputs are synthetic practice data.