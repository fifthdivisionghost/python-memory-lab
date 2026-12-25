<div align="center">

# 🧠 Python Memory Lab

**Short experiments showing how names, lists, copies and function arguments behave.**

<a href="https://github.com/fifthdivisionghost/python-memory-lab/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/python-memory-lab/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-34d399?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-34d399?style=flat-square">

<img src="assets/demo.svg" alt="Python Memory Lab running in a terminal">

</div>

## ✨ Features

- Shows when two names share one list and when they do not
- Compares shallow and deep copies of nested data
- Demonstrates the mutable default argument trap next to its fix

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/python-memory-lab.git
cd python-memory-lab
python3 references.py
python3 functions.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`References` · `Aliasing` · `Shallow and deep copy` · `Mutable defaults` · `*args and **kwargs`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`functions.py`](functions.py) | Arguments and defaults |
| [`references.py`](references.py) | Names, shared lists and copies |
| [`test_memory_lab.py`](test_memory_lab.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
