# HW8 Linter Reflection: @your-username

* **File(s) I cleaned:** tests/conftest.py and tests/test_models.py

* **What was the most common error `flake8` found in my file?** * **What is my opinion on this rule?** (e.g., "I agree, unused imports are messy," or "I disagree, I think 100-char lines are too short.")

Our biggest errors were unused imports and extra spacing. We had actually fixed these errors during the last ICE because our linter was failing on the runner and we thought that was something that needed fixed for the ICE.

I think cleaning up unused imports makes sense because it makes clearer, simpler code. As for the extra spacing, I think it's good in the sense that it makes the code more uniform since several programmers with different styles are working on it, but I personally like using spacing to separate chunks of related code, so I think it will take some getting used to.
