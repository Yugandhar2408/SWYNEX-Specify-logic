# Task 01: Specify Logic — Digital Controller

## 1. About This Task
Swynex Technologies VLSI Design Internship — Task 01.
Objective: derive the Boolean logic equation from `practice-data.csv`, verify all 16 input combinations, and log validation tests for normal, missing, and invalid inputs. All inputs are synthetic practice data.

## 2. Files
* `practice-data.csv` — original input (16 records, 6 fields; unmodified)
* `data-dictionary.csv` — field definitions (unmodified)
* `validation-template.csv` — blank validation template (unmodified)
* `truth-table.csv` — verification of all 16 truth-table rows
* `validation-results.csv` — validation test log
* `verify.py` — Python script verifying all 16 rows
* `README.md` — task summary

## 3. Logic Rules & Assumptions
* **Logic type:** Combinational (`reset`, `enable`, `input_a`, `input_b`). No clock column in dataset; if built as synchronous RTL, assume rising-edge triggered (`posedge clk`).
* **Reset:** Active-high (`reset = 1`), highest priority. Forces output to `0` (T09–T16).
* **Enable:** Active-high (`enable = 1`). When `reset = 0` and `enable = 0`, output is `0` (T01–T04).
* **Invalid inputs:** Never silently replaced with `0`. Empty or non-binary (`not in {0, 1}`) values raise an error.

### Boolean Equation
Output is `1` only in row **T08** (`reset=0`, `enable=1`, `input_a=1`, `input_b=1`).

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

## 5. Validation Tests (3 / 3 PASS)
| test_id | test_case | expected | observed | pass_fail |
| --- | --- | --- | --- | --- |
| T01 | Normal input | output=1 | output=1 | PASS |
| T02 | Missing or empty input | ERROR: Missing or empty value in input_a | ERROR: Missing or empty value in 'input_a' | PASS |
| T03 | Constraint violation | ERROR: Constraint violation in enable=2 | ERROR: Constraint violation in 'enable=2' (must be binary 0 or 1) | PASS |

## 6. Tools & Limitations
* **Tools:** VS Code, Python 3 (`csv` module). Output
