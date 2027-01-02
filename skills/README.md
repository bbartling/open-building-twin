# Skills for AI agents

| Skill | For |
| --- | --- |
| [energyplus-calibration](energyplus-calibration/SKILL.md) | Calibrating a model to bills, heat balance settings, comparing sequences |
| [cdl-sequences](cdl-sequences/SKILL.md) | Writing, testing and handing over a sequence in Modelica CDL |

[Open Building Twin](https://github.com/bbartling/open-building-twin/tree/main/skills) has the master. [PyBog](https://github.com/bbartling/pybog) and [OBC](https://github.com/normalframework/obc) have exact copies, so that each works by itself. What belongs to one platform only is in the `AGENTS.md` of that project.

To change a skill: edit the master and merge it, then run `python skills/sync.py <folder of the other project>` from a clean checkout. The tests of both projects fail when a copy was edited by itself.
