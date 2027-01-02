# Heat balance settings

Choose from the physics of the building, write down why, and keep them fixed during a fit. Never pick a method because the bills then fit better.

| Setting | Start with | Change it when |
| --- | --- | --- |
| Conduction, `HeatBalanceAlgorithm` | `ConductionTransferFunction` | Phase change or conductivity that depends on temperature: `ConductionFiniteDifference`, at least 20 steps per hour |
| Moisture in walls | none | Humidity matters and material data exist: `MoisturePenetrationDepthConductionTransferFunction` for the surface, `CombinedHeatAndMoistureFiniteElement` for whole walls |
| Inside convection | `TARP` | Ceiling diffusers, radiant surfaces or changing flow: `CeilingDiffuser` or `AdaptiveConvectionAlgorithm` |
| Outside convection | `DOE-2` | Exposure or terrain is special: `AdaptiveConvectionAlgorithm` |
| Zone air, `ZoneAirHeatBalanceAlgorithm` | `ThirdOrderBackwardDifference` | To check numbers only: `AnalyticalSolution` |
| Room air | one mixed temperature | Displacement, underfloor or tall spaces: more zones or a room air model |
| Air leakage | one infiltration object per zone | Measured leakage and openings: `AirflowNetwork`, which then ignores the infiltration objects |
| Time step | 4–6 per hour | Controls or peaks are studied: compare with 20–60 |

**What mattered most in our tests:** the convection method. In a made-up two-zone model another inside method changed the heating load by 22 %. Finite differences changed it by 0.0 %, and 15-minute steps by 0.1 %. Test convection first, and look for evidence such as surface temperatures.

## To compare two settings fairly

1. Change one thing. Same weather, schedules and controls.
2. Hold the equipment sizes. If EnergyPlus sizes again, a new fan looks like new physics.
3. Compare each fuel, the peaks, the hourly room temperatures and the warnings, not only the yearly total.
4. Read `eplusout.err` every time. EnergyPlus raises the time step by itself for finite differences.

More: `energyplus-twin/PHYSICS.md` (55 settings, rules and a sensitivity matrix) in [demystifying-modelica-boptest-cdl](https://github.com/bbartling/demystifying-modelica-boptest-cdl), and the [Engineering Reference](https://bigladdersoftware.com/epx/docs/).
