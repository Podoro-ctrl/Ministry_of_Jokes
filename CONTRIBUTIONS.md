#### ICE 1: MoJ Kickoff - Repo & Round-Trip Sync
* **Date:** 2025-10-20
* **Team Members Present:** `@al47`, `@jonlongf`, `@liansia`, `@tyrimedio`
* **Roles:**
    * Repo Admin: `@jonlongf`
    * Process Lead: `@liansia`
    * Dev Crew: `@al47`, `@tyrimedio` 
* **Summary of Work:** Created the repo. The Process Lead pushed the test
scaffold (Sync 1). The Dev Crew locally verified `pytest` and `flask run`
*before* pushing the `app.py` file. Completed a final round-trip sync
(Sync 2).
* **Evidence & Reflection:** In Part 5, the `Dev Crew` manually ran pytest
to get local evidence. This process relies on trust. What is the
professional risk of a workflow that relies on trusting every engineer to
remember to run tests, and how does this build the case for automation
(CI)?

The professional risk is that you can't trust that every engineer will remember to run the tests, 
and some may even choose to skip it for whatever reason. They might also have different programming environments 
that might interfere with running the test properly in a replicable manner. And when things aren't tested properly, 
that means problems may escape and flow through, which means the whole workflow is a liability. 
Unlike engineers, automation, once properly hooked up, can be trusted to always run the tests properly.

#### ICE 2: The CI/CR "Fire Drill"
* **Date:** 2025-10-22
* **Team Members Present:** `@al47`, `@jonlongf`, `@liansia`, `@tyrimedio`
* **Roles:**
    * Repo Admin: `@jonlongf`
    * Process Lead: `@liansia`
    * Dev Crew: `@al47`, `@tyrimedio`
* **Summary of In-Class Work:** We successfully validated our team's CI/CR
process.
    1. `Dev Crew` pushed `main.yml` and got a **Green Check ✅ **.
    2. `Dev Crew` pushed a failing test, getting a **Red X ❌ **.
    3. `Process Lead` opened a PR and assigned all members.
    4. The entire team commented, and the `Repo Admin` formally
**"Requested Changes"  **.
    5. `Dev Crew` pushed the fix, getting a new **Green Check ✅ **.
    6. `Repo Admin` **"Approved" 👍 ** the PR.
* **Evidence & Reflection:** We just proved our *team's process* works.
How does this in-class "validation sprint" help de-risk the *individual*
homework, where every member has to do this loop themselves?

We offload the risk of testing whether whatever we are working on works properly to the runner, 
which automatically reruns the tests everytime something is pushed. It also gives us proper logs, 
so we know better where, when, and why something went wrong. This, along with at least one reviewer 
overseeing if anything went wrong, de-risks pulling any bad code to main and mitigates any
problems that it would cause us later had the bad code been pulled to main.

* **Homework Evidence Links (To be filled out by 11:59 PM):**
    * `@al47`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/6
    * `@jonlongf`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/4
    * `@liansia`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/5
    * `@tyrimedio`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/3

#### ICE 7: The Ministry's Filing Cabinet
* **Date:** 2025-10-27
* **Team Members Present:** `@al47`, `@jonlongf`, `@liansia`, `@tyrimedio`
* **Roles:**
    * Repo Admin: `@al47`
    * Process Lead: `@tyrimedio`
    * Dev Crew: `@jonlongf`, `@liansia`
* **Summary of Work:** Installed and configured SQLAlchemy and Flask-Migrate. Defined User and Jokes and ran initial migration to gen moj.db
* **Evidence & Reflection:** The upgrade function applies migration changes to the database. while downgrade reverses the changes

#### ICE 8: Enforcing Quality (The Refactoring Workshop)
* **Date:** 2025-10-29
* **Team Members Present:** `@al47`, `@jonlongf`, `@liansia`, `@tyrimedio`
* **Roles:**
    * Repo Admin: `@al47`
    * Process Lead: `@tyrimedio`
    * Dev Crew: `@jonlongf`, `@liansia`
* **Summary of Work:** Refactored the project from a single app.py file into a modular moj/ package for better scalability. fixed all import errors, migrated models, implemented the projects first quality gate.
* **Evidence & Reflection:** as a team we agreed that pytest provides more immediate value to our workflow because it confirms the app’s core functionality after every change.

#### HW 3: The Linter Audit
* **Date:** 2025-11-1
* **Team Members & Files Cleaned:**
    * `moj/__init__.py`: `@al47`
    * `moj/config.py`: `@al47`
    * `moj/models.py`: `@liansia`
    * `moj/routes.py`: `@liansia`
    * `tests/conftest.py`: `@trimedio`, `@jonlongf`
    * `tests/test_models.py`: `@trimedio`, `@jonlongf`
* **Reflection Files Submitted:**
    * [x] `reflections/lec4-@al47.md`
    * [x] `reflections/lec4-@jonlongf.md`
    * [x] `reflections/lec4-@liansia.md`
    * [x] `reflections/lec4-@trimedio.md`
* **Summary of Work:** The team audited all existing .py files to fix style errors *locally*. Once all files were clean and reflections were submitted, the Process Lead added the `lint` job to `main.yml`, which passed on its first run.

#### ICE 9: The "Front Door" (User Registration & Login)
* **Date:** 2025-11-03
* **Team Members Present:** `@al47`, `@jonlongf`, `@liansia`, `@tyrimedio`
* **Roles:**
    * Repo Admin: `@liansia`
    * Process Lead: `@jonlongf`
    * Dev Crew: `@al47`, `@tyrimedio`
* **Summary of Work:** [1-2 sentence summary, e.g., "Installed flask-wtf, defined the `LoginForm` and `RegistrationForm` in `forms.py`, and implemented the `login` and `register` routes in `routes.py` to handle form validation and user creation."]

We installed flask-wtf to setup and validate a register and login path for the user role, so that a user account can be created and accessed. 

* **Evidence & Reflection:** What is the purpose of `form.validate_on_submit()`? What two things does it check for before returning `True`?

The purpose of `form.validate_on_submit()` is to check whether the data, username and password, being entered into the form is valid. If they are valid it'll return `True` otherwise it'll flash `Invalid username or password`.

#### ICE 10: The "Profile Page" (A Filtered Read)
* **Date:** 2025-11-05
* **Team Members Present:** `@al47`, `@jonlongf` (remote), '@liansia', '@tyrimedio'
* **Roles:**
    * Repo Admin: `@liansia`
    * Process Lead: `@jonlongf`
    * Dev Crew: `@al47`, '@tyrimedio'
* **Summary of Work:** [1-2 sentence summary, e.g., "Created a new dynamic route `/profile/<username>`, built the `profile.html` template to render a user's jokes, and updated the navigation and index page to link to it."]

We added a feature '/profile/<username>' to show a user's profile page with their jokes. We implemented the logic, created the 'profile.html' template for front-end, and added the links necessary to make usernames clickable and allow the logged-in user to view their own profile.

* **Evidence & Reflection:** Look at the `profile` route. What does the `.first_or_404()` method do? Why is this a better choice than `.first()`?

'.first_or_404()' filters all users with the same username as the current user, which should bring up the current user's profile. '.first()' would pull up the first user listed in the database with that username, but if nothing matches, it would return None or throw an error that would cause issues later since the return of that function is being assigned to the user variable. Using .first_or_404() helps prevent that situation by immediately diagnosing that something is working unexpectedly.
  
#### HW 4: Change Password Feature (Team Best)
* **Date:** 2025-11-05
* **Team Members Present:**  `@al47`, `@jonlongf`, `@liansia`, `@tyrimedio`

* **Individual PRs (Required for individual credit):**
    * `@al47`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/22
    * `@jonlongf`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/19
    * `@liansia`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/23
    * `@tyrimedio`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/24

* **"Team Best" Selection:**
    * **Chosen PR:** https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/22
    * **Justification:** It sucessfully passed all the test while also including code for another assignment/ice we were supposed to do, so we thought it would be the cleanest merge.

#### HW 5: Edit and Delete Jokes (Team Best)
* **Date:** 2025-11-07
* **Team Members Present:** `@al47`, `@jonlongf`, `@liansia`, `@tyrimedio`

* **Individual PRs (Required for individual credit):**
    * `@al47`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/31
    * `@jonlongf`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/28
    * `@liansia`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/29
    * `@tyrimedio`: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/27

* **"Team Best" Selection:**
    * **Chosen PR:** https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/27
    * **Justification:** We chose Ty's because the code functioned well, passed all tests, and looks clean, while also doing the extra credit.


#### ICE 11: "Admin Powers & Inheritance"
* **Date:** 2025-11-10
* **Team Members Present:** `@al47`, `@jonlongf`, `@liansia`, `@trimedio`
* **Roles:**
    * Repo Admin: `@trimedio`
    * Dev Crew (Backend): `@jonlongf`, `@liansia`
    * Process Lead: `@al47`
    * QA Crew: `@jonlongf`
* **Summary of Work:** Refactored the app to load configuration variables from a .env file, added a flask init-admin CLI command to assign admin privileges, and implemented the “Admin-Modify-Joke” feature using AdminJokeForm inheritance and a new admin_panel dashboard.
* **Evidence & Reflection:** Extending `JokeForm` and `edit_joke.html` makes our code easier to maintain since any updates to the main form or layout automatically apply to the admin version. It saves time and keeps things consistent. The downside is that changes to the parent could accidentally break the child templates if we’re not careful. Adding the `justification` field showed how separating the front-end and back-end lets us add new features without reworking everything else. The trade-off is that it takes more coordination and testing to keep everything working smoothly. Overall, this setup makes the project more flexible and organized but means we need to stay on top of documentation and version control.


### Assignment 11 (A11): Admin Modify User
* **Date:** 2025-11-12
* **Chosen PR:** https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/36
* **Justification:** We chose this PR as it was well documented and successfully implemented what was asked. 
* **Individual Contributions:**
    * **`@trimedio`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/36
    * **`@liansia`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/37
    * **`@al47`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/35
    * **`@jonlongf`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/33
* **Reflection:** This was a solid exercise in reusing the ICE 11 admin-edit pattern on a new model. The trickiest part was wiring up the RBAC check and tests so that only admins can change roles while still pre-populating the form correctly and requiring a justification for every change.


#### ICE 12: "Joke Ratings" (Many-to-Many)
* **Date:** 2025-11-12
* **Team Members Present:** `@al47`, `@jonlongf`, `@liansia`, `@trimedio`
* **Roles:**
    * Repo Admin: `@trimedio`
    * Dev Crew (Backend): `@jonlongf`, `@liansia`
    * Process Lead: `@al47`
    * QA Crew: `@jonlongf`
* **Summary of Work:** We implemented a full-stack “Joke Rating” feature. We added a new Rating model as a many-to-many association between User and Joke, created a RatingForm, built the `/rate_joke` route with validation to prevent self-ratings or duplicate ratings, added templates for rating display and submission, and wrote unit/functional tests to verify the logic.
* **Evidence & Reflection:** This was our first time implementing a many-to-many relationship. It showed how join tables can store richer interactions between entities beyond simple ownership or likes. Using this same pattern, we could build features like favorites/bookmarks, comment likes, friendships with status or date accepted, or user achievements with progress tracking.


#### HW 7 (A13): The "@admin_required" Decorator
* **Date:** 2025-11-14
* **Chosen PR:** https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/41
* **Justification:** It implemented the solution correctly and included the extra credit
* **Individual Contributions:**
    * **`@trimedio`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/43
    * **`@liansia`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/42
    * **`@al47`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/41
    * **`@jonlongf`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/40
* **Reflection:** Decorators are a cleaner way to abstract security logic. It made our routes file much easier to read and are better for development in the long run.


#### ICE 13: "The Logging Service"
* **Date:** 2025-11-17
* **Team Members Present:** `@jonlongf`, `@trimedio`, `@liansia`; remote: `@al47`
* **Roles:**
    * Repo Admin: `@jonlongf`
    * Dev Crew (Backend): `@trimedio`
    * Process Lead: `@liansia`
    * QA Crew: `@al47`
* **Summary of Work:**
We added the UserAction class to models.py and added logging logic to admin_edit_joke. The admin_panel also shows actions per the UserAction model.
* **Evidence & Reflection:** We just built a `UserAction` table that logs what users do and when. As engineers, what are the **ethical** or **operational** questions we should be asking? For example, who "owns" this data? What happens when this table has a billion rows? Can a user request their history be deleted (e.g., "the right to be forgotten")?
For ethical questions, we should be asking which actions are necessary to track and who should have access to the logs of these actions. For operational questions, we should ask which actions need to be tracked to ensure functionality of the application, and what the edge cases of this functionality are.

#### ICE 14: "Paying Our Debt" (Security Refactor & Testing)
* **Date:** 2025-11-19
* **Team Members Present:** `@jonlongf`, `@trimedio`, `@liansia`, `@al47`
* **Roles:**
    * Repo Admin: `@jonlongf`
    * Process Lead: `@liansia`
    * QA Crew: `@trimedio`, `@al47`
* **Summary of Work:** We refactored config.py to load a secret key and protect our app from XSS. 
* **Evidence & Reflection:** We just proved our app is "secure by default" against XSS. Why is it still important to write this test? What does the test protect us from in the future? 
This test helps ensure that future changes to the code don't result in new issues with XSS.

#### HW 9 (A14): The Full-Stack Logger
* **Date:** 2025-11-19
* **Chosen PR:** https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/50
* **Justification:** Siang's attempt passed all the tests and included thorough testing and documentation.
* **Individual Contributions:**
    * **`@jonlongf`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/46
    * **`@liansia`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/49
    * **`@al47`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/48
    * **'@trimedio`**: https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/47
* **Reflection:** For this assignment we used the UserAction class to implement several features for logging. The most difficult part was creating accurate tests.

#### HW 10 : Pragmatic Engineering (A 15-Factor App Analysis)
* **Date:** 2025-12-01
* **Team Members Present:** `@jonlongf`, `@trimedio`, `@liansia`, `@al47`
* **Link to Final Report:** https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/blob/hw7-12factor-report/REPORT.md
* **Assigned Rules:**
    * `@jonlongf`: Factor XI (Logs)
    * `@al47`: Factor V (Build, Release, Run)
    * `@liansia`: FACTOR II (Dependencies)
    * `@trimedio`: Factor X (DEV/PROD PARITY) 
* **Summary of Work:** As a team, we analyzed the 12 Factor App methodology from a pragmatic engineering perspective. Each member selected one factor and researched real world scenarios where intentionally breaking the rule is the right design choice.

#### ICE 15: “Shipping Containers”
* **Date:** 2025-12-01
* **Team Members Present:** `@jonlongf`, `@al47`, `@liansia`, `@trimedio`
* **Roles:**
    * Repo Admin: `@al47`
    * Dev Crew : `@jonlongf`
    * Process Lead : `@trimedio`
    * QA Crew: `@liansia`
* **Summary of Work:**  
  As a team, we containerized the MoJ application using Docker and replaced SQLite with PostgreSQL.  
  We created the Dockerfile, docker-compose.yml, configured environment variables, ran migrations inside the container, and verified persistent data storage using Docker volumes.
* **Evidence:**
    In evidence folder.

#### ICE 16: "The AI Rater"
* **Date:** 2025-12-03
* **Roles:**
    * Repo Admin: `@al47`
    * Dev Crew : `@jonlongf`
    * Process Lead : `@trimedio`
    * QA Crew: `@liansia`
* **Summary:** Added the 'ai-service' container to our stack. Updated routes.py to send new jokes to the AI service via HTTP POST. Successfully verified that the AI returns a rating flash message.
* **Evidence:**
    * Screenshot of the "AI Analysis" flash message on the website.

    #### HW 10 (A15): The Deployment Spec
* **Date:** 2025-12-05
* **Chosen PR:** https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/56
* **Justification:** It implemented all required features and included thorough documentation.
* **Reflection:** We added a script (`boot.sh`) to run migrations automatically. We couldn't run docker-compose exec web flask db upgrade because it needed to be done each time which is a lot of work. That is why we create boot.sh to automate the process.

#### ICE 17: "The API Blueprint"
* **Date:** 2025-12-08
* **Roles:**
    * Repo Admin: `@liansia`
    * Process Lead: `@jonlongf`
    * Dev Crew (API): `@trimedio`
    * QA Crew: `@al47`
* **Summary:** Created the /api/jokes endpoint to serve joke data as JSON and added flask-cors to enable external, cross-origin access.
* **Reflection:** SQLAlchemy models contain a lot of internal attributes, lazy-loaded relationships, and Python objects like datetime that JSON doesn’t know how to serialize on its own. Because of that, Flask can’t automatically turn a Joke object into JSON without throwing an error.
* **Evidence:**
    * Screenshot of the browser displaying the JSON output from /api/jokes.

#### HW 11 (A16): Persisting the AI Analysis
* **Date:** 2025-12-08
* **Chosen PR:** https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/pull/62
* **Justification:** The first to be done with all required features properly implemented.
* **Reflection:** Flask db migrate analyzes our SQLAlchemy models and generates a Python migration script describing what database changes are needed, but doesn't modify the database itself. Flask db upgrade is the command that actually executes those migration scripts and changes our production PostgreSQL database by running SQL commands.