---
name: function-problem-solver
description: Analyze, implement, and verify mathematical or algorithmic functions. Use when you need to solve complex logic problems, optimize function performance, or write robust test cases for individual functions.
---

# Function Problem Solver

## Overview

This skill provides a structured workflow for solving function-related problems, ranging from simple mathematical formulas to complex algorithmic challenges. It includes tools for verifying implementations against test cases.

## Workflow

### 1. Analysis
- **Constraints**: Identify input types, ranges, and potential edge cases (e.g., empty lists, null values, extremely large numbers).
- **Complexity**: Determine the required time and space complexity (e.g., O(n), O(log n)).
- **Algorithm**: Select the best approach (e.g., dynamic programming, recursion, greedy).

### 2. Implementation
- Write the function code clearly, adhering to naming conventions and adding necessary comments.
- Ensure the function is self-contained unless dependencies are explicitly allowed.

### 3. Verification
- Use the `scripts/verify_function.py` script to validate your code.
- Prepare a JSON configuration file with the following structure:
  ```json
  {
    "code": "def my_func(x): return x * 2",
    "function_name": "my_func",
    "test_cases": [
      {"input": [2], "expected": 4},
      {"input": [0], "expected": 0}
    ]
  }
  ```
- Run the script: `python scripts/verify_function.py config.json`

## Resources

### scripts/
- `verify_function.py`: A Python script to run test cases against a provided function string. Useful for deterministic verification of logic.

### references/
- None currently. Add algorithm templates or complexity cheat sheets here if needed.

### assets/
- None currently. Add boilerplate project structures for different languages here.
