Team workflow
Module-based parallel development
Both developers study each module, agree its design and contracts, then split complementary files. Rotate responsibilities across modules. Record owners, branch names, dependencies, acceptance criteria and integration order before coding.
Git and PRs
Start from an up-to-date main with a clean working tree. Use git status --short --branch, git fetch origin, git switch main, git pull --ff-only, then git switch -c <agreed-branch> for a new branch only. For existing branches, inspect and switch rather than recreate. Review git diff and git status; stage only assigned paths after approval. Commit, push and open a PR only after explicit approval. The other developer reviews; resolve comments and rerun checks before approved merge. Prefer branch protection where available; otherwise enforce manually.
Conflict prevention and interfaces
No overlapping file edits without agreement. Agree schema fields, types, units, identifiers, timestamps (UTC), nullability, versions, error semantics and examples before implementation. Record changes in documentation; breaking changes require both developers' approval. Integrate dependency PRs first; coordinate any merge/rebase from main. Resolve conflicts together; never blindly accept one side.
Review procedure
Reviewer checks scope, correctness, tests, security, provenance, reproducibility and documentation. Author explains the design and responds to comments. Both reproduce relevant checks. Do not self-approve as a substitute for peer review.
Daily coordination
Share branch, assigned files, completed evidence, blockers, planned work and contract changes at start/end of session. Coordinate PROGRESS.md updates through its current owner to avoid conflicts. Codex sessions are independent; Git is the shared record.
Engineering completion
Acceptance criteria satisfied; scoped diff reviewed; applicable tests and CI verified; documentation updated; security and failure paths considered; peer approval and approved merge recorded.
Learning completion
Both developers independently explain the module, trace data flow, run/debug tests, explain trade-offs and complete a small exercise. Record learning separately from engineering completion.