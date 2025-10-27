# AAR for ICE 7: OSError Install Issue

* **Student:** `@liansia`
* **Timestamp:** `2025-10-27 @ 06:47`

---

### Instructor's Diagnostic Hints
* **Hint 1:** `flask db` command not found? Make sure you ran `pip install flask-migrate` and that your `venv` is active.
* **Hint 2:** `NameError: 'db' is not defined`? Check the top of `models.py`. Did you correctly import the `db` object (e.g., `from app import db`)?
* **Hint 3:** `AttributeError` or `ImportError` on startup? This is often a circular import. Check that your `from models import User, Joke` line in `app.py` comes *after* `db = SQLAlchemy(app)` and `migrate = Migrate(app, db)`.

---

### 1. The Blocker
*(What is the *symptom*? What is the *exact* error message?)*

> ERROR: Could not install packages due to an OSError: [Errno 2] No such file or directory: '/private/var/folders/nz/j6p8yfhx1mv_0grj5xl4650h0000gp/T/abs_71xswk40o_/croot/aiobotocore_1682537536268/work'

### 2. The Investigation
*(What *exactly* did you try? List the commands you ran, files you edited, and Stack Overflow links you read.)*

* I tried asking the professor and he told me to send the blocker as it is an environment issue and he'll look into it.

### 3. The Root Cause Hypothesis
*(Based on your investigation, what do you *think* is the real problem? Try to be specific.)*

> I believe the problem is an environment issue where I have multiple python installs and it doesn't know which one to use

### 4. Evidence
*(Paste the *full* terminal output, relevant code snippets, or screenshots that support your hypothesis.)*

(venv) oracle@Seer:~/c465/FA25-SE1-Team20-moj$ pip install -r requirements.txt
Processing /private/var/folders/nz/j6p8yfhx1mv_0grj5xl4650h0000gp/T/abs_71xswk40o_/croot/aiobotocore_1682537536268/work (from -r requirements.txt (line 1))
ERROR: Could not install packages due to an OSError: [Errno 2] No such file or directory: '/private/var/folders/nz/j6p8yfhx1mv_0grj5xl4650h0000gp/T/abs_71xswk40o_/croot/aiobotocore_1682537536268/work'


### 5. The "Aha!" Moment (if any)
*(Did you have a moment of clarity or discover the solution just as you were writing this?)*

> Nope, still trying to figure it out.

### 6. The Learning
*(What new, specific thing did you learn from this? What will you do *differently* next time?)*

> I learned that there is a lot of factors that can cause problems and I need to be prepared for anything to go home.

### 7. The Remaining Question
*(What do you *still* not understand? What is the *one key question* you need answered to get unblocked?)*

> My one question is how to fix my pip install problem?