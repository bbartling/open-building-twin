---
name: cdl-sequences
description: Write, test and hand over a building control sequence in Modelica CDL (ASHRAE Standard 231), so that one file can become a Niagara .bog with PyBog or a Normal Framework hook with OBC. Use when writing or changing an HVAC sequence, choosing CDL or Guideline 36 blocks, writing requirement cases, or preparing a package for a controls vendor.
---

# One CDL file for every controls platform

The logic lives in one Modelica `.mo` file. The FMU for EnergyPlus, the Niagara `.bog` and the JavaScript are made from it. Nobody changes logic in those, and Python or JavaScript around them only tests, translates and connects.

## Order of work

1. **Requirement first.** Write what has to happen in plain language, then as cases with numbers, before you write the sequence. Ask about everything the narrative leaves open.
2. **Choose the blocks** (below). Know the target, because not every block exists everywhere.
3. **Write the CDL file** and a check model that drives its inputs.
4. **Compile and simulate** in OpenModelica. Compare with the cases.
5. **Translate** with the tool of the target. Run the same cases on the result.
6. **Hand over** the package (below).

When something fails, change the CDL file, not the result.

## Choosing blocks

| What you find | What you do |
| --- | --- |
| A library or Guideline 36 sequence fits | Reuse it with your parameters, and test it against the requirement. "From the library" is no proof: the multizone economizer `Enable` of Buildings 14.0.0 is inverted ([report](https://github.com/lbl-srg/modelica-buildings/issues/4969)) |
| No sequence fits, but the operations exist | Build a composite from elementary CDL blocks. This is ordinary work |
| The target has only an approximate or assumed version | Read its note and test the difference |
| The target does not have the block | Look for the same behavior from other blocks. If there is none, stop and name the gap. Never swap in something similar |
| CDL can not express it at all | Propose the smallest new block, with tests, and ask the human |

What the targets can do: [PyBog catalog](https://github.com/bbartling/pybog/blob/develop/docs/kitcontrol/catalog.json) for Niagara, [OBC coverage](https://github.com/normalframework/obc/blob/main/COVERAGE.md) for Normal Framework. Use blocks from both lists when the vendor is not known yet.

## Requirement cases

Each case is a time, the inputs and the expected output:

```json
{"description": "Cooling turns on above 78 degF and stays on until the space falls below 76 degF.",
 "cases": [
  {"time": 0.5, "TZon": 75, "yCool": false},
  {"time": 1.5, "TZon": 79, "yCool": true},
  {"time": 2.5, "TZon": 77, "yCool": true},
  {"time": 3.5, "TZon": 75, "yCool": false}]}
```

Cover both directions of every threshold, the time just before and after every delay, start and stop, and each alarm. Take the expected values from the requirement and never from the output of your own sequence.

## Mistakes that AI agents made in tests

- **Switching at exactly zero.** `GreaterThreshold` with `t=0, h=0` can stay true after its input is back at zero. Give it a small hysteresis.
- **A delay that is off by one sample.** Test the second before and after.
- **Left-out sentences.** Go through the narrative once more and point to the block for each sentence.
- **Mixed units.** Library sequences use kelvin and pascal. Convert at the edge, and write the unit at every parameter. Convert exactly: 18 °C is not 65 °F.

## Package for a controls vendor

The same folder serves new construction (the vendor builds the design) and an existing building (one better sequence on top):

- the `.mo` files and the library version
- the sequence as readable text, made from the same file
- the requirement cases
- the point list: name, unit, direction, range, and what happens when the value is missing
- parameters with units and limits, and who may change them
- what was tested, with what result, and what was not

A new vendor starts from this folder, not from the old `.bog` or JavaScript.

## Limits for an agent

- Passing in simulation is no approval for equipment. Say which of these happened: compiled, simulated, translated, run on a controller.
- Never connect to a station, gateway or equipment, and never write to it, without a clear yes from a person.
- The engineer signs the design and accepts the work.

To find out what a sequence saves, use the skill `energyplus-calibration`.
