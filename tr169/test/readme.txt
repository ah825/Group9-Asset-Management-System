# Sprint 1 Testing

## Testing Tools
- unittest
- pytest
- Coverage.py
- TSLGenerator
- Pynguin

## Testing Results
| Testing Technique | Result |
|---|---|
| Category Partition | 100% code coverage |
| Random Testing | 100% combined code coverage |
| Statement Testing | 100% statement coverage |
| Branch Testing | 100% branch coverage |
| Condition Testing | 97.5% manual condition coverage |
| Loop Testing | 49% combined code coverage |
| Mutation Testing | 15/15 selected manual mutants killed |
| Symbolic Execution | 92% combined code coverage |
| Concolic Testing | 89% combined code coverage |

## Overall Results
- Tests passed: 385
- Tests failed: 0
- Execution time: 1.02 seconds
- Statement coverage: 91/91 (100%)
- Branch coverage: 34/34 (100%)
- Combined coverage: 100%

## Limitations
- Some test cases are reused across testing techniques.
- Random testing combines generated, constrained random
  and deterministic error-handling tests.
- Pynguin adapter mutation scores are separate from
  production-code mutation results.
- Symbolic execution and concolic testing use manual
  path analysis rather than automated constraint solving.


## Running the Tests
All commands should be executed from the project root directory with the appropriate virtual environment activated.

### Run All Tests
python -m pytest tr169 -q

### Measure Statement and Branch Coverage
python -m coverage run --branch --source=src.storage -m pytest tr169 -q

### Display Coverage Results
python -m coverage report -m


### Expected Results
- 385 passing tests
- 0 failed tests
- 100% statement coverage
- 100% branch coverage
- 100% combined coverage