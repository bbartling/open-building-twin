# Compare a control sequence on the calibrated model

The question is what one sequence changes, with everything else the same.

1. **Baseline: what the building does today.** Use the controls that EnergyPlus has, such as a fixed supply temperature, `SetpointManager:OutdoorAirReset` or `SetpointManager:Warmest`. Check them against the BAS: trends of setpoint, fan and valves. `SetpointManager:Warmest` knows every load exactly and is no real reset.
2. **New sequence: one CDL file in Modelica.** Compile it to an FMU and let it set the EnergyPlus actuators through the Python API. Do not rewrite the logic in Python for the study: then something else is tested than what is installed.
3. **Run both for the same year,** with the same weather and the same equipment sizes. Report energy by fuel, peak, unmet hours, hours of comfort, humidity where cooling is reset, and how often equipment starts.
4. **Compare the difference with the doubt.** A saving smaller than the error of the calibration is not a result. Repeat the study with the calibration values at both ends of their range.
5. **Build from the same CDL file:** a Niagara `.bog` with [PyBog](https://github.com/bbartling/pybog), or JavaScript for Normal Framework with [OBC](https://github.com/normalframework/obc). Run the same test cases on both. Check first that the blocks can be built there: PyBog does not build `TrimAndRespond` for Niagara yet.
6. **A person decides** on limits, the off switch, the installation and the first week in the building.

Example of one CDL file as FMU and as JavaScript: `energyplus-twin/controller/CDL.md` in [demystifying-modelica-boptest-cdl](https://github.com/bbartling/demystifying-modelica-boptest-cdl).
