# HW8 Linter Reflection: @your-username

* **File(s) I cleaned:** `moj/routes.py`
* **What was the most common error `flake8` found in my file?**

There was no most common one. It was split between `F401`, `E302`, and `E501`.

* **What is my opinion on this rule?** (e.g., "I agree, unused imports are messy," or "I disagree, I think 100-char lines are too short.")

I agree with rule `F401` as you shouldn't import something if you won't use it.  
I disagree with rules `E302` and `E501` because 1 blank line is more than enough if not even the standard, and comments shouldn't matter as long as they aren't agregiously long; `E501` is too short either way.