# 📘 Expression Evaluation Engine- README

## Overview
This project implements a **custom mathematical expression evaluation engine**.  
It takes an expression as a string (e.g., `"3 + 4 * (2 - 1)"`) and evaluates it using
tokenization, parsing (Shunting-Yard), and stack-based RPN evaluation.


---

## Features

### Supported Operators
| Operator | Meaning |
|---------|---------|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division |
| `^` | Exponentiation |
| `u-` | Unary minus (e.g., `-5`, `2 * -3`) |

### Supported Functions
| Function | Description |
|----------|-------------|
| `sin(x)` | Sine (radians) |
| `cos(x)` | Cosine (radians) |
| `log(x)` | Natural logarithm |

---

## How It Works

### 1. Tokenization  
The expression string is converted into tokens (numbers, operators, parentheses, function names).  
Unary minus is automatically detected and handled as a separate token.

### 2. Parsing (Shunting–Yard Algorithm)  
The tokens are converted into **Reverse Polish Notation (RPN)** to ensure proper:
- operator precedence  
- associativity  
- parentheses handling  

### 3. RPN Evaluation  
The RPN expression is evaluated using a stack to produce the final numeric result.

---

## How to Run

### Interactive Mode
```
python EEG.py
```

### Single Expression Execution
```
python EEG.py "3 + 4 * 2"
```

---

## Examples
| Input | Output |
|-------|--------|
| `3 + 4 * 2` | `11` |
| `(1 + 3) * 2` | `8` |
| `-5 + 2` | `-3` |
| `2 ^ 3 ^ 2` | `512` |
| `sin(0)` | `0.0` |
| `cos(0)` | `1.0` |
| `log(1)` | `0.0` |
| `4 / (2 - 2)` | Error |

---

## Error Handling
The engine reports:
- invalid tokens  
- mismatched parentheses  
- division by zero  
- insufficient operands  
- unknown functions  

---

## File Structure
```
.
├── evaluator.py
├── README.md
└── tests.txt
```

---

## Complexity
- Tokenization: **O(n)**
- Parsing: **O(n)**
- Evaluation: **O(n)**  
Total: **O(n)**

---

## Notes
- Does **not** use Python’s `eval()`.
- Fully custom implementation demonstrating parsing & compiler fundamentals.
