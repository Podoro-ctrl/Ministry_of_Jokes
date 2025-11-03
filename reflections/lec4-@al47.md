# HW8 Linter Reflection: @al47

* **File(s) I cleaned:** `__init__.py` and `config.py`
What was the most common error flake8 found in my file?
Most of the issues were E302 (missing 2 blank lines before top-level functions or classes) and E261 (missing 2 spaces before inline comments). In config.py, I also ran into a few F401 (unused import) and E501 (line too long) warnings.

What is my opinion on this rule?
I agree with these rules overall. The blank-line and spacing requirements make the files much easier to read, especially when switching between sections. Removing unused imports helps reduce clutter, and while the line-length rule can be a bit limiting, it pushes me to write cleaner and more maintainable code.