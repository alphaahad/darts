# Changes by Darts

Original: https://github.com/aden-hive/hive/tree/7a96ac2b50f2d2c4a59c5ebed3ccb93ac88d6868/core/framework/skills/_default_skills/writing-hive-skills (Apache-2.0, Copyright 2024 Aden). Our changes are offered under the same licence. The authors have not reviewed or endorsed them.

## 2026-12-21

File changed: `SKILL.md` (notice added at the top, as Apache-2.0 section 4(b) requires).

- **User agreement before creating skills.** The description said to use the skill when "you want to keep a procedure as a skill"; it now says when the user "agrees to keep a procedure as a skill". Added a rule to call `write_skill` only when the user asked for or agreed to the skill, after showing its name, scope and content. Why: queen and colony scopes change the agent's own instructions without an approval step (SAFETY.md R14).
- **Third-party skill folders need a go-ahead.** Copying a skill folder cloned from elsewhere now needs the user's go-ahead after being told where it came from. Why: installing unreviewed instructions.
