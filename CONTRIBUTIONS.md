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

#### ICE 7: The Ministry's Filing Cabinet
* **Date:** 2025-10-27
* **Team Members Present:** `@al47`, `@jonlongf`, `@liansia`, `@tyrimedio`
* **Roles:**
    * Repo Admin: `@al47`
    * Process Lead: `@tyrimedio`
    * Dev Crew: `@jonlongf`, `@liansia`
* **Summary of Work:** Installed and configured SQLAlchemy and Flask-Migrate. Defined User and Jokes and ran initial migration to gen moj.db
* **Evidence & Reflection:** The upgrade function applies migration changes to the database. while downgrade reverses the changes