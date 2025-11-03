# HW8 Linter Reflection: @trimedio

* **File(s) I cleaned:** `tests/conftest.py` and `tests/test_models.py`
* **What was the most common error `flake8` found in my file?**
A mix of E302 (missing 2 blank lines before top-level defs/fixtures) and E261 (need two spaces before inline comments). In test_models.py I also hit F401 (unused import sys), F841 (assigned but unused variable), E501 (line > 100 chars), and W291 (trailing whitespace).


* **What is my opinion on this rule?** (e.g., "I agree, unused imports are messy," or "I disagree, I think 100-char lines are too short.")
I agree with this rule. The spacing/blank-line rules make the tests easier to read, and killing unused imports/vars keeps noise out. The 100-char limit can feel tight sometimes, but it forces clearer, more focused lines.
