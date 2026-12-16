# Structured questions: rewriting pilot (physics-p2, 15 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$2.17** (429,885 tokens in, 153,452 out, 118 calls) in 10.2 minutes.

## numbers

- Tried 8; the AI judged 6 applicable (not applicable: {'the original has no numbers to change': 2}).
- Variants written: 12; passed every check: **12**; blind solver agreed: 4; uncertain (it lost marks on the original): 5; questions where it did: 3.
- Questions with at least one good variant: 6 of 6. Variants corrected by a repair call after failing a check: 6.
- 65 calls (about US$0.161 per question; with several workers the cost is split by calls).
- Why variants failed:

## context

- Tried 3; the AI judged 1 applicable (not applicable: {'The question is pure recall about asteroids and the asteroid belt, so the setting is the p': 1, 'The question depends on a diagram of a rod sliding on vertical rails above a long current-': 1}).
- Variants written: 2; passed every check: **2**; blind solver agreed: 2; uncertain (it lost marks on the original): 0; questions where it did: 0.
- Questions with at least one good variant: 1 of 1. Variants corrected by a repair call after failing a check: 1.
- 19 calls (about US$0.126 per question; with several workers the cost is split by calls).
- Why variants failed:

## both

- Tried 4; the AI judged 3 applicable (not applicable: none).
- Variants written: 6; passed every check: **6**; blind solver agreed: 1; uncertain (it lost marks on the original): 4; questions where it did: 2.
- Questions with at least one good variant: 3 of 3. Variants corrected by a repair call after failing a check: 0.
- 25 calls (about US$0.124 per question; with several workers the cost is split by calls).
- Why variants failed:

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | both | 2 | 2 | 4 | 4 | 100% |
| A | context | 1 | 1 | 2 | 2 | 100% |
| A | numbers | 3 | 3 | 6 | 6 | 100% |
| B | both | 1 | 1 | 2 | 2 | 100% |
| B | numbers | 3 | 3 | 6 | 6 | 100% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|

## Questions that never got a good variant (0): none

## Judged not applicable by the AI

- 2 x the original has no numbers to change
- 1 x The question is pure recall about asteroids and the asteroid belt, so the setting is the point of the question
- 1 x The question depends on a diagram of a rod sliding on vertical rails above a long current-carrying conductor, 

## Every question

### numbers p2-98 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
An ohmic conductor is connected to an ideal ammeter and to a power supply of output voltage V.
[figure] Circuit diagram: a rectangular cuboid conductor connected in series with an ammeter (A) and a cell/power supply labelled V. Three dots with arrows inside the co
(a) [2] Calculate the resistance of the conductor.
(b) [3] Calculate the drift speed v of the electrons in the conductor in cm s^-1. State your answer to an appropriate number of significant figures.
-- mark scheme --
(a) [2] 1.7×10^-8 × 0.10 / (0.02×10^-2)^2 | 0.043 «Ω»
(b) [3] v «= I/(neA)» = 2 / (8.5×10^22 × 1.60×10^-19 × 0.02^2) | 0.368 «cm s^-1» | 0.37 «cm s^-1». Award [2 max] if answer is not expressed to 2 sf.
```
Not applicable: the original has no numbers to change

### numbers p2-688 (applicable: True, control right: False, 11 calls, $0.743)
**Original**
```
This question is in two parts. Part 1 is about energy sources and the greenhouse effect. Part 2 is about gravitational potential.

Part 1 Energy sources and the greenhouse effect
[figure] Graph of gravitational potential V / 10^6 J kg^-1 (vertical axis, from -0.5 at top to -2.0 at bottom, ticks at -0.5, -1.0, -1.5, -2.0) against R / 10^8 m (horiz
(a) [0] Nuclear fuels, unlike fossil fuels, produce no greenhouse gases.
(a)(i) [1] Identify two greenhouse gases.
(a)(ii) [4] Discuss, with reference to the mechanism of infrared absorption, why the temperature of the Earth's surface would be lower if there were no greenhouse gases present in the atmosphere.
(a)(iii) [1] State one advantage of power production using fossil fuels compared to using nuclear fuels.
(b) [3] Outline the reason why fuel enrichment is necessary for the fuel used in a commercial nuclear reactor.
(c) [0] A domestic water tank contains 620 kg of water. You are asked to compare raising the temperature of the water by 25 K using the energy available from nuclear fission and the energy available from the Sun. The following data are available.

Energy density of uranium-235 = 2.0×10^13 J kg^-1
Area of solar panels used = 23 m^2
Average solar power during daylight = 0.74 kW m^-2
Specific heat capacity of water = 4.2×10^3 J kg^-1 K^-1

Determine the
(c)(i) [2] mass of uranium-235 that is needed to raise the temperature of the water by 25 K.
(c)(ii) [2] time in hours required to raise the temperature of the water by 25 K using the solar panels.
(d) [2] The solar energy in (c) is used to heat the water directly, whereas the nuclear energy must first be converted into electrical energy in the nuclear power station. Outline the energy transformations that take place within the nuclear power station in the production of electrical power.
(e) [3] Define gravitational potential at a point in a gravitational field.
(f) [0] The graph shows how the gravitational potential V of Earth varies with distance R from the centre of Earth in the range R = 2.0×10^8 m to R = 5.0×10^8 m.

The Moon is at a distance of 4.0×10^8 m from the centre of Earth. At some time in the past it was at a distance of 2.7×10^8 m from the centre of Earth.

Use the graph opposite to determine
(f)(i) [4] the present day magnitude of the acceleration of the Moon.
(f)(ii) [2] by how much the potential energy of the Moon has changed as a result of moving from R = 2.7×10^8 m to R = 4.0×10^8 m. The mass of the Moon is 7.4×10^22 kg.
(g) [1] State why the change of potential energy in (f)(ii) is an increase.
-- mark scheme --
(a)(i) [1] methane/CH4, water vapour/H2O, carbon dioxide/CO2, nitrous oxide/N2O; Award [1] for two of the above.
(a)(ii) [4] Mechanism: mention of resonance; natural frequency of (resonating) greenhouse gas molecules is same as that of infrared radiation from Earth; OR mention of energy level differences; differences between energy levels of greenhouse gas molecules matches energy of infrared radiation from Earth; | Mechanism [2] as above (second mark point of the mechanism pair) | Explanation: less infrared trapped if absorption is reduced; so more infrared is transmitted through atmosphere; OR more infrared is trapped if absorption is increased; so more infrared is re-radiated back to Earth; | Explanation [2] as above (second mark point of the explanation pair). Allow only one variant for each alternative. [4 max]
(a)(iii) [1] no radioactive waste; no radiation risks to users; lower expense of decommissioning / easier to decommission / easier to install / lower set-up cost; transportation and storage less hazardous/safer; simpler technology; cannot be used for military purposes; fossil fuels can be extracted/found more easily; no chance of catastrophic accident/meltdown/Chernobyl; [1 max]
(b) [3] U-235 is (much) more fissionable that U-238 / U-238 is a good absorber of neutrons / U-238 removes neutrons from the reaction / U-238 cannot produce a chain/sustainable reaction; | (naturally occurring) uranium (ore) contains more U-238 (atoms) than U-235 (atoms) / very little U-235 in ore; | in fuel enrichment, U-238 is removed / the percentage of U-235 is increased / the ratio of U-235 to U-238 is increased / amount of U-235 increases;
(c)(i) [2] energy required = (620×25×4.2×10^3 =) 6.51×10^7 J; | mass of U-235 required = (6.51×10^7 / 2.0×10^13 =) 3.3×10^-6 kg;
(c)(ii) [2] energy supplied = 23×740×3600×time; | time = (6.51×10^7 / (23×740×3600) =) 1.1 hr / 1 hour 4 minutes; Award [1 max] for correct answer expressed in seconds (3825 s).
(d) [2] kinetic energy of fission fragments into thermal energy / nuclear energy into thermal energy of the coolant/water/steam; | thermal energy into kinetic energy of (rotating) magnets/coils/turbines/generators (then to electrical energy); Do not accept "heat energy" or "mechanical energy".
(e) [3] work done per unit mass; | in bringing (test) mass from infinity to point; | reference to small/point (test) mass;
(f)(i) [4] tangent construction attempted at R = 4.0×10^8 m; | triangle/pair of coordinates used in calculation; | attempt to calculate gradient; | 2.5×10^-3 m s^-2; (accept answers in the range of 2.2 to 2.7) Award [1 max] for V/R to give (-)2.1×10^-3.
(f)(ii) [2] change in V = 0.45×10^6 - 0.50×10^6 J kg^-1; | change in PE = (0.5×10^6 × 7.4×10^22 =) 3.3-3.7×10^28 J;
(g) [1] work is done against the gravitational field of Earth / Moon is now closer to infinity/further from Earth / -GMm/R means that as R increases potential increases/becomes less negative;
```
**Variant 1: OK** (solver: agree, blind score 25/25)
**Rewritten**
```
This question is in two parts. Part 1 is about energy sources and the greenhouse effect. Part 2 is about gravitational potential.
[figure] graph, x: R / 10^{8} m (0 to 6), y: -V / 10^{6} J kg^{-1} (0 to 2), crosses at (2.4, 1.667); (3, 1.333); (3.6, 1.111); (4.2, 0.952); (4.8, 0.833); (5.4, 0.741);
(a) [0] Nuclear fuels, unlike fossil fuels, produce no greenhouse gases.
(a)(i) [1] Identify two greenhouse gases.
(a)(ii) [4] Discuss, with reference to the mechanism of infrared absorption, why the temperature of the Earth's surface would be lower if there were no greenhouse gases present in the atmosphere.
(a)(iii) [1] State one advantage of power production using fossil fuels compared to using nuclear fuels.
(b) [3] Outline the reason why fuel enrichment is necessary for the fuel used in a commercial nuclear reactor.
(c) [0] A domestic water tank contains 781 kg of water. You are asked to compare raising the temperature of the water by 19 K using the energy available from nuclear fission and the energy available from the Sun. The following data are available.

Energy density of uranium-235 = 9.7×10^{12} J kg^{-1}
Area of solar panels used = 19 m^{2}
Average solar power during daylight = 0.42 kW m^{-2}
Specific heat capacity of water = 4.2×10^{3} J kg^{-1} K^{-1}

Determine the
(c)(i) [2] mass of uranium-235 that is needed to raise the temperature of the water by 19 K.
(c)(ii) [2] time in hours required to raise the temperature of the water by 19 K using the solar panels.
(d) [2] The solar energy in (c) is used to heat the water directly, whereas the nuclear energy must first be converted into electrical energy in the nuclear power station. Outline the energy transformations that take place within the nuclear power station in the production of electrical power.
(e) [3] Define gravitational potential at a point in a gravitational field.
(f) [0] Fig. 1 shows how the magnitude of the gravitational potential, -V, of Earth varies with distance R from the centre of Earth in the range R = 2.4×10^{8} m to R = 6.0×10^{8} m. The potential V itself is negative.

The Moon is at a distance of 4.8×10^{8} m from the centre of Earth. At some time in the past it was at a distance of 3.2×10^{8} m from the centre of Earth.

Use Fig. 1 to determine
(f)(i) [4] the present day magnitude of the acceleration of the Moon.
(f)(ii) [2] by how much the potential energy of the Moon has changed as a result of moving from R = 3.2×10^{8} m to R = 4.8×10^{8} m. The mass of the Moon is 1.1×10^{23} kg.
(g) [1] State why the change of potential energy in (f)(ii) is an increase.
-- mark scheme --
(a) [0] 
(a)(i) [1] Two of: methane/CH4, water vapour/H2O, carbon dioxide/CO2, nitrous oxide/N2O; Award [1] for two correct gases.
(a)(ii) [4] Mechanism: mention of resonance OR mention of energy level differences; | natural frequency of (resonating) greenhouse gas molecules is the same as that of infrared radiation from Earth OR differences between energy levels of greenhouse gas molecules match the energy of infrared radiation from Earth; | Explanation: less infrared is trapped/absorbed if there are no greenhouse gases OR more infrared is trapped if absorption is increased; | so more infrared is transmitted through the atmosphere (out to space) OR more infrared is re-radiated back to Earth. Allow only one variant for each alternative.
(a)(iii) [1] Any one of: no radioactive waste; no radiation risks to users; lower decommissioning/set-up cost; easier to decommission/install; transportation and storage less hazardous; simpler technology; cannot be used for military purposes; fossil fuels are more easily extracted/found; no chance of catastrophic accident/meltdown.
(b) [3] U-235 is (much) more fissionable than U-238 OR U-238 is a good absorber of neutrons/removes neutrons OR U-238 cannot produce a chain/sustainable reaction; | (naturally occurring) uranium ore contains much more U-238 than U-235 / very little U-235 in ore; | in enrichment the percentage/ratio of U-235 is increased OR U-238 is removed.
(c) [0] 
(c)(i) [2] energy required = 781 × 19 × 4.2×10^{3} = 6.2×10^{7} J; | mass of U-235 required = 6.2×10^{7} / 9.7×10^{12} = 6.4×10^{-6} kg.
(c)(ii) [2] energy supplied = 19 × 420 × 3600 × time (time in hours); | time = 6.2×10^{7} / (19 × 420 × 3600) = 2.2 h. Award [1 max] for a correct answer expressed in seconds (7.8×10^{3} s).
(d) [2] kinetic energy of fission fragments into thermal energy OR nuclear energy into thermal energy of the coolant/water/steam; | thermal energy into kinetic energy of (rotating) turbines/generator/coils (then to electrical energy). Do not allow 'heat energy' or 'mechanical energy'.
(e) [3] work done per unit mass; | in bringing a mass from infinity to the point; | reference to a small/point test mass.
(f) [0] 
(f)(i) [4] tangent construction attempted at R = 4.8×10^{8} m; | triangle/pair of coordinates used in the calculation; | attempt to calculate the gradient (change in V / change in R); | a = 1.7×10^{-3} m s^{-2} (allow 1.6×10^{-3} to 1.9×10^{-3}).
(f)(ii) [2] change in V = 1.25×10^{6} - 0.83×10^{6} = 0.42×10^{6} J kg^{-1}; | change in PE = 0.42×10^{6} × 1.1×10^{23} = 4.6×10^{28} J (allow 4.4×10^{28} to 4.8×10^{28}).
(g) [1] Work is done against the gravitational field of Earth OR the Moon is now further from Earth/closer to infinity OR potential becomes less negative as R increases.
```
changed: mass of water 620 kg -> 781 kg; temperature rise 25 K -> 19 K; energy density of U-235 2.0×10^13 -> 9.7×10^12 J kg^-1; solar panel area 23 -> 19 m^2; solar power 0.74 -> 0.42 kW m^-2; graph range 2.0-5.0 -> 2.4-6.0 (×10^8 m); graph redrawn as -V = 4.0/R, plotted as magnitude; present Moon distance 4.0×10^8 -> 4.8×10^8 m; past Moon distance 2.7×10^8 -> 3.2×10^8 m; Moon mass 7.4×10^22 -> 1.1×10^23 kg; answers: 6.4×10^-6 kg, 2.2 h, 1.7×10^-3 m s^-2, 4.6×10^28 J
notes: check: The graph is now given as -V (magnitude) with a note that V is negative, and the axis starts at 0. This is a small presentational change only.
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-q1.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-q1.png)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-q2.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-q2.png)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-q3.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-q3.png)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-q4.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-q4.png)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-ms1.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-ms1.png)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-ms2.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-1-ms2.png)
**Variant 2: OK** (solver: uncertain, blind score 0/25)
**Rewritten**
```
This question is in two parts. Part 1 is about energy sources and the greenhouse effect. Part 2 is about gravitational potential.
[figure] graph, x: R / 10^{8} m (0 to 5), y: -V / 10^{6} J kg^{-1} (0 to 3), crosses at (1.5, 2.8); (2, 2.2); (2.5, 1.84); (3, 1.6); (3.6, 1.4); (4, 1.3); (4.5, 1.2), li
(a) [0] Nuclear fuels, unlike fossil fuels, produce no greenhouse gases.
(a)(i) [1] Identify two greenhouse gases.
(a)(ii) [4] Discuss, with reference to the mechanism of infrared absorption, why the temperature of the Earth's surface would be lower if there were no greenhouse gases present in the atmosphere.
(a)(iii) [1] State one advantage of power production using fossil fuels compared to using nuclear fuels.
(b) [3] Outline the reason why fuel enrichment is necessary for the fuel used in a commercial nuclear reactor.
(c) [0] A domestic water tank contains 888 kg of water. You are asked to compare raising the temperature of the water by 16 K using the energy available from nuclear fission and the energy available from the Sun. The following data are available.

Energy density of uranium-235 = 1.4×10^{13} J kg^{-1}
Area of solar panels used = 9 m^{2}
Average solar power during daylight = 1.05 kW m^{-2}
Specific heat capacity of water = 4.2×10^{3} J kg^{-1} K^{-1}

Determine the
(c)(i) [2] mass of uranium-235 that is needed to raise the temperature of the water by 16 K.
(c)(ii) [2] time in hours required to raise the temperature of the water by 16 K using the solar panels.
(d) [2] The solar energy in (c) is used to heat the water directly, whereas the nuclear energy must first be converted into electrical energy in the nuclear power station. Outline the energy transformations that take place within the nuclear power station in the production of electrical power.
(e) [3] Define gravitational potential at a point in a gravitational field.
(f) [0] Fig. 1 shows how the magnitude of the gravitational potential, -V, of Earth varies with distance R from the centre of Earth in the range R = 1.5×10^{8} m to R = 4.5×10^{8} m. The potential V itself is negative.

The Moon is at a distance of 3.6×10^{8} m from the centre of Earth. At some time in the past it was at a distance of 2.0×10^{8} m from the centre of Earth.

Use Fig. 1 to determine
(f)(i) [4] the present day magnitude of the acceleration of the Moon.
(f)(ii) [2] by how much the potential energy of the Moon has changed as a result of moving from R = 2.0×10^{8} m to R = 3.6×10^{8} m. The mass of the Moon is 9.7×10^{22} kg.
(g) [1] State why the change of potential energy in (f)(ii) is an increase.
-- mark scheme --
(a) [0] 
(a)(i) [1] Two of: methane/CH4, water vapour/H2O, carbon dioxide/CO2, nitrous oxide/N2O; Award [1] for two correct gases.
(a)(ii) [4] Mechanism: mention of resonance OR mention of energy level differences; | natural frequency of (resonating) greenhouse gas molecules is the same as that of infrared radiation from Earth OR differences between energy levels of greenhouse gas molecules match the energy of infrared radiation from Earth; | Explanation: less infrared is trapped/absorbed if there are no greenhouse gases OR more infrared is trapped if absorption is increased; | so more infrared is transmitted through the atmosphere (out to space) OR more infrared is re-radiated back to Earth. Allow only one variant for each alternative.
(a)(iii) [1] Any one of: no radioactive waste; no radiation risks to users; lower decommissioning/set-up cost; easier to decommission/install; transportation and storage less hazardous; simpler technology; cannot be used for military purposes; fossil fuels are more easily extracted/found; no chance of catastrophic accident/meltdown.
(b) [3] U-235 is (much) more fissionable than U-238 OR U-238 is a good absorber of neutrons/removes neutrons OR U-238 cannot produce a chain/sustainable reaction; | (naturally occurring) uranium ore contains much more U-238 than U-235 / very little U-235 in ore; | in enrichment the percentage/ratio of U-235 is increased OR U-238 is removed.
(c) [0] 
(c)(i) [2] energy required = 888 × 16 × 4.2×10^{3} = 5.97×10^{7} J; | mass of U-235 required = 5.97×10^{7} / 1.4×10^{13} = 4.3×10^{-6} kg.
(c)(ii) [2] energy supplied = 9 × 1050 × 3600 × time (time in hours); | time = 5.97×10^{7} / (9 × 1050 × 3600) = 1.8 h. Award [1 max] for a correct answer expressed in seconds (6.3×10^{3} s).
(d) [2] kinetic energy of fission fragments into thermal energy OR nuclear energy into thermal energy of the coolant/water/steam; | thermal energy into kinetic energy of (rotating) turbines/generator/coils (then to electrical energy). Do not allow 'heat energy' or 'mechanical energy'.
(e) [3] work done per unit mass; | in bringing a mass from infinity to the point; | reference to a small/point test mass.
(f) [0] 
(f)(i) [4] Tangent to the curve drawn at R = 3.6×10^{8} m (OWTTE); Allow a gradient taken between points close to either side of R = 3.6×10^{8} m, e.g. (3, 1.6) and (4, 1.3). | Suitable triangle or pair of coordinates used for the gradient, i.e. change in V and change in R read from the graph with correct powers of ten (10^{6} J kg^{-1} and 10^{8} m). | Magnitude of acceleration = gradient of V against R = ΔV/ΔR, i.e. g = -dV/dR (not V/R); e.g. 0.3×10^{6} / 1×10^{8}. | a = 2.8×10^{-3} m s^{-2}; Allow any value in the range 2.5×10^{-3} to 3.1×10^{-3} m s^{-2} (e.g. 3.0×10^{-3} from the neighbouring points); Do not allow V/R = 1.4×10^{6}/3.6×10^{8} = 3.9×10^{-3} m s^{-2} (no tangent), which scores at most [1] in total for the attempt at the gradient/using V/R.
(f)(ii) [2] change in V = 2.20×10^{6} - 1.40×10^{6} = 0.80×10^{6} J kg^{-1}; | change in PE = 0.80×10^{6} × 9.7×10^{22} = 7.8×10^{28} J (allow 7.5×10^{28} to 8.0×10^{28}).
(g) [1] Work is done against the gravitational field of Earth OR the Moon is now further from Earth/closer to infinity OR potential becomes less negative as R increases.
```
changed: mass of water 620 kg -> 888 kg; temperature rise 25 K -> 16 K; energy density of U-235 2.0×10^13 -> 1.4×10^13 J kg^-1; solar panel area 23 -> 9 m^2; solar power 0.74 -> 1.05 kW m^-2; graph range 2.0-5.0 -> 1.5-4.5 (×10^8 m); graph redrawn as -V = 3.6/R + 0.4 (units 10^6 J kg^-1, 10^8 m) so that the gradient differs from V/R and a tangent must be drawn; present Moon distance 4.0×10^8 -> 3.6×10^8 m; past Moon distance 2.7×10^8 -> 2.0×10^8 m; Moon mass 7.4×10^22 -> 9.7×10^22 kg; answers: 4.3×10^-6 kg, 1.8 h, 2.8×10^-3 m s^-2, 7.8×10^28 J
notes: check: corrected after the checks found: the blind solver lost marks on calculation part (f)(i) ((f)(i): No tangent or gradient triangle from the graph is shown; the answer relies on V/R, so the...; check: the solver also lost marks on part (c)(i), (f)(ii), (f)(i), (c)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: The graph is given as -V with a stated negative sign. The values are different but the steps are the same.; check: the mark scheme was corrected after review ((f)(i) The scheme's answer a = 2.8e-3 m s^-2 does not match the plotted data. The gradient near R=3.6 from the...)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-q1.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-q1.png)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-q2.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-q2.png)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-q3.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-q3.png)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-q4.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-q4.png)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-ms1.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-ms1.png)
![alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-ms2.png](alternatives-p2-trial2-images/physics-p2-p2-688-numbers-2-ms2.png)

### numbers p2-787 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
One of the postulates of special relativity states that the laws of physics are the same in all inertial frames of reference.
(a) [1] State what is meant by inertial in this context.
(b) [0] An observer is travelling at velocity v towards a light source. Determine the value the observer would measure for the speed of light emitted by the source according to
(b)(i) [1] Maxwell’s theory.
(b)(ii) [1] Galilean transformation.
-- mark scheme --
(a) [1] not being accelerated OR not subject to an unbalanced force OR where Newton’s laws apply
(b)(i) [1] c
(b)(ii) [1] c+v
```
Not applicable: the original has no numbers to change

### numbers p2-1015 (applicable: True, control right: False, 14 calls, $0.380)
**Original**
```
The graph shows the variation with distance from the Earth of the recessional velocities of distant galaxies.
[figure] Line graph with grid. Vertical axis: recessional velocity / × 10^4 km s^-1, scale 0 to 6 in steps of 1. Horizontal axis: distance from Earth / Mpc, scale 0 to 8
(a) [2] Outline how Hubble measured the recessional velocities of galaxies.
(b) [3] Using the graph, determine in s, the age of the universe.
-- mark scheme --
(a) [2] measured redshift «z» of star | use of Doppler formula OR z~v/c OR v = cΔλ/λ to find v
(b) [3] use of gradient or any point on the line to obtain any expression for either H = v/d or t = d/v | correct conversion of d to m and v to m/s | = 4.6×10^17 «s»
```
**Variant 1: OK** (solver: uncertain, blind score 0/5)
**Rewritten**
```
The graph shows the variation with distance from the Earth of the recessional velocities of distant galaxies.
[figure] graph, x: distance from Earth / Mpc (0 to 850), y: recessional velocity / 10^{4} km s^{-1} (0 to 5), crosses at (150, 0.9); (250, 1.5); (350, 2.1); (450, 2.7); 
(a) [2] Outline how Hubble measured the recessional velocities of galaxies.
(b) [3] Using the graph, determine in s, the age of the universe.
-- mark scheme --
(a) [2] Measured the redshift «z» of the light from the galaxy / star | Used the Doppler formula OR z ≈ v/c OR v = cΔλ/λ to find v
(b) [3] Reads a point on the straight line (or uses the gradient) to get H = v/d or t = d/v, e.g. v = 2.7×10^4 km s^-1 at d = 450 Mpc, so H = 60 km s^-1 Mpc^-1. Allow any other point read correctly from the line. | Converts to SI units: d = 450 × 3.09×10^22 = 1.39×10^25 m and v = 2.7×10^4 × 10^3 = 2.7×10^7 m s^-1 (OWTTE). Allow ECF from the first mark. Allow 1 Mpc = 3.09×10^22 m, or equivalently H = 60 / 3.09×10^19 = 1.94×10^-18 s^-1. | t = d/v = 1.39×10^25 / 2.7×10^7 = 5.2×10^17 s (5.15×10^17 s unrounded). Allow answers in the range 5.0×10^17 to 5.3×10^17 s. Do not allow an answer without the correct unit conversions.
```
changed: gradient of line 66.7 -> 60 km s^{-1} Mpc^{-1} (2.7×10^{4} km s^{-1} at 450 Mpc); graph points changed to 150, 250, 350, 450, 550, 650, 750 Mpc with velocities 0.9 to 4.5 ×10^{4} km s^{-1}, all exactly on the new line; axes ranges changed: x_max 800 -> 850 Mpc, y_max 6 -> 5; age 4.6×10^{17} s -> 5.15×10^{17} s
notes: check: corrected after the checks found: most of the original's numbers are still there (4, 6, 10, 100, 200): change the inputs; check: the solver also lost marks on part (b) of the ORIGINAL, so this is not held against the variant: please check that part; check: Variant uses discrete data points with a best-fit line instead of a plain line, but the skills and steps are the same.; check: the mark scheme was corrected after review (The final answer is wrong: t = d/v = 450×3.09×10^22 / 2.7×10^7 = 5.15×10^17 s is correct, so no error in that value....); check: the mark scheme was corrected after review (Gradient is 2.7×10^4/450 = 60 km s^-1 Mpc^-1, which is correct. d = 450×3.09×10^22 = 1.39×10^25 m is correct. v =...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The scheme is internally consistent: 2.7×10^4/450 = 60 km s^-1 Mpc^-1, 450×3.09×10^22 = 1.39×10^25 m, and 1.39×10^25/2.7×10^7 = 5.15×10^17...)
![alternatives-p2-trial2-images/physics-p2-p2-1015-numbers-1-q1.png](alternatives-p2-trial2-images/physics-p2-p2-1015-numbers-1-q1.png)
![alternatives-p2-trial2-images/physics-p2-p2-1015-numbers-1-ms1.png](alternatives-p2-trial2-images/physics-p2-p2-1015-numbers-1-ms1.png)
**Variant 2: OK** (solver: uncertain, blind score 0/5)
**Rewritten**
```
The graph shows the variation with distance from the Earth of the recessional velocities of distant galaxies.
[figure] graph, x: distance from Earth / Mpc (0 to 1000), y: recessional velocity / 10^{4} km s^{-1} (0 to 5), crosses at (150, 0.75); (300, 1.5); (450, 2.25); (600, 3);
(a) [2] Outline how Hubble measured the recessional velocities of galaxies.
(b) [3] Using the graph, determine in s, the age of the universe.
-- mark scheme --
(a) [2] Measured the redshift «z» of the light from the galaxy / star | Used the Doppler formula OR z ≈ v/c OR v = cΔλ/λ to find v
(b) [3] Use of gradient or any point on the line to obtain any expression for either H = v/d or t = d/v, e.g. 3.75×10^{4} km s^{-1} at 750 Mpc | Correct conversion of d to m and v to m s^{-1}, e.g. d = 750×3.09×10^{22} m and v = 3.75×10^{7} m s^{-1} | t = 6.2×10^{17} «s» (6.18×10^{17}); allow answers from 6.0×10^{17} to 6.4×10^{17}
```
changed: gradient of line 66.7 -> 50 km s^{-1} Mpc^{-1} (3.75×10^{4} km s^{-1} at 750 Mpc); graph points moved to 150, 300, 450, 600, 750, 900 Mpc and recalculated on the new line; axes changed: x_max 800 -> 1000 Mpc, y_max 6 -> 5 (×10^{4} km s^{-1}); age 4.6×10^{17} s -> 6.2×10^{17} s
notes: check: corrected after the checks found: most of the original's numbers are still there (4, 6, 10, 100, 200): change the inputs; check: the solver also lost marks on part (b) of the ORIGINAL, so this is not held against the variant: please check that part; check: Same skills; data given as crosses on a straight line rather than a line read from a graph.
![alternatives-p2-trial2-images/physics-p2-p2-1015-numbers-2-q1.png](alternatives-p2-trial2-images/physics-p2-p2-1015-numbers-2-q1.png)
![alternatives-p2-trial2-images/physics-p2-p2-1015-numbers-2-ms1.png](alternatives-p2-trial2-images/physics-p2-p2-1015-numbers-2-ms1.png)

### numbers p2-1953 (applicable: True, control right: True, 16 calls, $0.400)
**Original**
```
This question is about frequency modulation.
 | Frequency of wave / Hz | Wave amplitude / V
Carrier wave | 9.4×10^7 | 9.0
Signal wave | 6.0×10^3 | 1.5
(a) [2] State what is meant by modulation.
(b) [0] A sinusoidal carrier wave is frequency modulated by a signal wave in a radio transmitter. The table gives data about the two waves. The frequency of the carrier wave is changed by 12 kHz when the amplitude of the signal wave changes by 1.0 V. For the modulated carrier wave,
(b)(i) [1] state how the amplitude varies with time.
(b)(ii) [3] determine how the frequency varies with time.
(c) [1] Calculate the bandwidth of the transmitted signal in (b).
-- mark scheme --
(a) [2] carrier wave is changed by a signal wave | to allow the carrier to transfer information
(b)(i) [1] amplitude is constant
(b)(ii) [3] frequency changes by ±1.5×12 (kHz) (18 kHz) | so from 93.982 (MHz) to 94.018 (MHz) | 6000 times every second. If second marking point is awarded, award first marking point also, even if it is not explicit.
(c) [1] (2×18) = 36 (kHz) OR (2×[18+6]) = 48 (kHz). Allow ECF from (b)(ii).
```
**Variant 1: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
This question is about frequency modulation.
 | Frequency of wave / Hz | Wave amplitude / V
Carrier wave | 1.16×10^{8} | 13
Signal wave | 4.0×10^{3} | 0.9
(a) [2] State what is meant by modulation.
(b) [0] A sinusoidal carrier wave is frequency modulated by a signal wave in a radio transmitter. Table 1 gives data about the two waves. The frequency of the carrier wave is changed by 18 kHz when the amplitude of the signal wave changes by 1.0 V. For the modulated carrier wave,
(b)(i) [1] state how the amplitude varies with time.
(b)(ii) [3] determine how the frequency varies with time.
(c) [1] Calculate the bandwidth of the frequency modulated signal transmitted in (b), using the frequency change found in (b)(ii).
-- mark scheme --
(a) [2] Carrier wave is changed by a signal wave | To allow the carrier to transfer information OWTTE
(b) [0] 
(b)(i) [1] Amplitude is constant
(b)(ii) [3] Frequency changes by ±0.9×18 (kHz) (16.2 kHz) | So the frequency varies from 115.984 (MHz) to 116.016 (MHz) | This variation happens 4000 times every second. If the second marking point is awarded, award the first marking point also, even if it is not explicit.
(c) [1] Bandwidth = 2 × frequency deviation = 2 × 16.2 = 32.4 kHz (3.24×10^4 Hz). Allow ECF from (b)(ii). Allow 32 kHz (2 s.f.). Do not allow 2×4.0 = 8 kHz (this uses the signal frequency, not the frequency change from (b)(ii)).
```
changed: carrier frequency 9.4×10^7 Hz -> 1.16×10^8 Hz; signal frequency 6.0×10^3 Hz -> 4.0×10^3 Hz; carrier amplitude 9.0 V -> 13 V; signal amplitude 1.5 V -> 0.9 V; frequency change per volt 12 kHz -> 18 kHz; answers: deviation 18 kHz -> 16.2 kHz; 6000 per second -> 4000 per second; bandwidth 36/48 kHz -> 32.4/40.4 kHz; part (c) wording clarified (frequency modulated signal, use frequency change from (b)(ii)) and mark scheme now lists 40.4 kHz first and rejects 8 kHz
notes: check: corrected after the checks found: the blind solver lost marks on calculation part (c) ((c): 8 kHz does not match 32.4 kHz or 40.4 kHz; the method 2 x signal frequency is not in the scheme.); check: Part (c) is reworded to say 'using the frequency change found in (b)(ii)', which slightly guides students, but the skills and steps are unchanged. The scheme keeps both bandwidth options, which...; check: the mark scheme was corrected after review (The scheme is internally inconsistent in (c): the question says to use the frequency change from (b)(ii), yet the first...); check: the mark scheme was corrected after review (Part (c): the 'Do not allow 40.4 kHz' item is wrong. Carson's rule would give 2×(16.2+4.0) = 40.4 kHz, so the number is...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (All values check out: 0.9×18 = 16.2 kHz, 116 MHz ± 16.2 kHz gives 115.984 to 116.016 MHz, and 2×16.2 = 32.4 kHz. The extra note in (c) and...)
![alternatives-p2-trial2-images/physics-p2-p2-1953-numbers-1-q1.png](alternatives-p2-trial2-images/physics-p2-p2-1953-numbers-1-q1.png)
![alternatives-p2-trial2-images/physics-p2-p2-1953-numbers-1-ms1.png](alternatives-p2-trial2-images/physics-p2-p2-1953-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
This question is about frequency modulation.
 | Frequency of wave / Hz | Wave amplitude / V
Carrier wave | 6.5×10^{7} | 14
Signal wave | 4.7×10^{3} | 2.0
(a) [2] State what is meant by modulation.
(b) [0] A sinusoidal carrier wave is frequency modulated by a signal wave in a radio transmitter. Table 1 gives data about the two waves. The frequency of the carrier wave is changed by 16 kHz when the amplitude of the signal wave changes by 1.0 V. For the modulated carrier wave,
(b)(i) [1] state how the amplitude varies with time.
(b)(ii) [3] determine how the frequency varies with time.
(c) [1] Calculate the bandwidth of the transmitted frequency-modulated signal in (b), taking the bandwidth to be twice the maximum frequency deviation found in (b)(ii).
-- mark scheme --
(a) [2] Carrier wave is changed by a signal wave | To allow the carrier to transfer information OWTTE
(b) [0] 
(b)(i) [1] Amplitude is constant
(b)(ii) [3] Frequency changes by ±2.0×16 (kHz) (32 kHz) | So the frequency varies from 64.968 (MHz) to 65.032 (MHz) | This variation happens 4700 times every second. If the second marking point is awarded, award the first marking point also, even if it is not explicit.
(c) [1] (2×32) = 64 (kHz). Allow ECF from (b)(ii).
```
changed: carrier frequency 9.4×10^7 Hz -> 6.5×10^7 Hz; signal frequency 6.0×10^3 Hz -> 4.7×10^3 Hz; carrier amplitude 9.0 V -> 14 V; signal amplitude 1.5 V -> 2.0 V; frequency change per volt 12 kHz -> 16 kHz; part (c) now states that bandwidth is twice the maximum frequency deviation, so there is a single answer; answers: deviation 18 kHz -> 32 kHz; 6000 per second -> 4700 per second; bandwidth 36 kHz -> 64 kHz
notes: check: corrected after the checks found: the blind solver lost marks on calculation part (c) ((c): 9.4 kHz does not match 64 kHz or 73.4 kHz; the final answer given is 2 x signal frequency, not the...); check: Part (c) now states that bandwidth is twice the maximum deviation, so the original's alternative of 2(Δf+fs) is removed. This makes (c) a little more explicit and slightly easier, while the scheme...
![alternatives-p2-trial2-images/physics-p2-p2-1953-numbers-2-q1.png](alternatives-p2-trial2-images/physics-p2-p2-1953-numbers-2-q1.png)
![alternatives-p2-trial2-images/physics-p2-p2-1953-numbers-2-ms1.png](alternatives-p2-trial2-images/physics-p2-p2-1953-numbers-2-ms1.png)

### numbers p2-2571 (applicable: True, control right: False, 9 calls, $0.299)
**Original**
```
This question is about a heat engine.

A certain heat engine uses a fixed mass of an ideal gas as a working substance. The graph below shows the changes in pressure and volume of the gas during one cycle ABCA of operation of the engine.
[figure] Graph of pressure / 10^5 Pa (vertical axis, 0 to 6.0, gridlines every 1.0) against volume / m^3 (horizontal axis, 0 to 0.60, gridlines every 0.10). Three points
(a) [0] For the part A → B of the cycle, explain whether
(a)(i) [1] work is done by the gas or work is done on the gas.
(a)(ii) [1] thermal energy (heat) is absorbed by the gas or is ejected from the gas to the surrounding.
(b) [2] Calculate the work done during the change A→ B.
(c) [2] Use the graph to estimate the total work done during one cycle.
(d) [2] The total thermal energy supplied to the gas during one cycle is 120 kJ. Estimate the efficiency of this heat engine.
-- mark scheme --
(a)(i) [1] on — gas is compressed. Correct answer and correct explanation.
(a)(ii) [1] ejected — pressure remains constant, volume reduced so temperature must go down. Correct answer and correct explanation.
(b) [2] work done = pΔV; | = −1.0×10^5 × 0.4 = −0.40×10^5 J (40 kJ); Sign should be consistent with (a)(i) above - work "by" and + work here would get zero for (a)(i) but [2] marks here.
(c) [2] area enclosed; | ≈ 0.6 (±0.2)×10^5 J (60 kJ ± 20 kJ);
(d) [2] efficiency = work out/heat in; | unclear (answer line partly cut off; ≈ 60/120 = 0.5 expected)
```
**Variant 1: OK** (solver: uncertain, blind score 8/8)
**Rewritten**
```
This question is about a heat engine. A certain heat engine uses a fixed mass of an ideal gas as a working substance. Fig. 1 shows the changes in pressure and volume of the gas during one cycle ABCA of operation of the engine. A is at (0.70 m^{3}, 2.0 x 10^{5} Pa), B is at (0.20 m^{3}, 2.0 x 10^{5} Pa) and C is at (0.20 m^{3}, 5.0 x 10^{5} Pa). A to B is a horizontal straight line, B to C is a vertical straight line and C to A is a curve that passes through the plotted points.
[figure] graph, x: volume / m^{3} (0 to 0.8), y: pressure / 10^{5} Pa (0 to 6), crosses at (0.7, 2); (0.2, 2); (0.2, 5); (0.3, 3.8); (0.4, 3); (0.5, 2.5); (0.6, 2.2), li
(a) [0] For the part A → B of the cycle, explain whether
(a)(i) [1] work is done by the gas or work is done on the gas.
(a)(ii) [1] thermal energy (heat) is absorbed by the gas or is ejected from the gas to the surroundings.
(b) [2] Calculate the work done during the change A → B.
(c) [2] Use Fig. 1 to estimate the total work done during one cycle.
(d) [2] The total thermal energy supplied to the gas during one cycle is 130 kJ. Estimate the efficiency of this heat engine.
-- mark scheme --
(a) [0] 
(a)(i) [1] Work is done on the gas because the gas is compressed (volume decreases). Correct answer and correct explanation required.
(a)(ii) [1] Thermal energy is ejected because the pressure is constant and the volume decreases, so the temperature falls. Correct answer and correct explanation required.
(b) [2] Uses W = pΔV with p = 2.0 × 10^5 Pa and |ΔV| = 0.70 − 0.20 = 0.50 m^3 (i.e. 2.0 × 10^5 × 0.50) | W = 1.0 × 10^5 J (100 kJ). Sign must be consistent with (a)(i): allow +1.0 × 10^5 J done on the gas OR −1.0 × 10^5 J done by the gas. Do not allow a magnitude of 1.0 × 10^5 J with an inconsistent sign or direction.
(c) [2] Net work = area enclosed by the cycle OR area under CA (≈ 1.5 × 10^5 J, by counting squares or trapezoids between V = 0.2 and 0.7 m^3) minus area under AB (1.0 × 10^5 J). Allow area under CA in the range 1.4–1.6 × 10^5 J. | Net work done by the gas ≈ 0.50 × 10^5 J (50 kJ). Allow 40–60 kJ (OWTTE). ECF from (b) if the area under AB is used.
(d) [2] Efficiency = useful work out / thermal energy supplied, i.e. 50 / 130 (ECF from (c)) | Efficiency ≈ 0.38 (38%). Allow 0.39 (39%) since 50/130 = 0.385. ECF from (c): e.g. 40 kJ gives 0.31 and 60 kJ gives 0.46. Do not allow a value greater than 1.
```
changed: volume at A 0.50 m^3 -> 0.70 m^3; volume at B and C 0.10 m^3 -> 0.20 m^3; pressure at A and B 1.0 x 10^5 Pa -> 2.0 x 10^5 Pa; pressure at C 5.0 x 10^5 Pa -> 5.0 x 10^5 Pa (kept, but C is now at 0.20 m^3); curve points changed; thermal energy supplied 120 kJ -> 130 kJ (51 kJ would give efficiency above 1); work A to B 40 kJ -> 100 kJ; cycle work 60 kJ -> 50 kJ; efficiency 0.5 -> 0.38
notes: check: the mark scheme was corrected after review ((b) 2.0x10^5 x 0.50 = 1.0x10^5 J (100 kJ) is correct. (c) The estimated area is wrong: the area under CA between V=0.2...)
**Variant 2: OK** (solver: uncertain, blind score 8/8)
**Rewritten**
```
This question is about a heat engine. A certain heat engine uses a fixed mass of an ideal gas as a working substance. Fig. 1 shows the changes in pressure and volume of the gas during one cycle ABCA of operation of the engine. A is at (0.50 m^{3}, 1.5 x 10^{5} Pa), B is at (0.20 m^{3}, 1.5 x 10^{5} Pa) and C is at (0.20 m^{3}, 4.5 x 10^{5} Pa). A to B is a horizontal straight line, B to C is a vertical straight line and C to A is a curve that passes through the plotted points.
[figure] graph, x: volume / m^{3} (0 to 0.6), y: pressure / 10^{5} Pa (0 to 6), crosses at (0.5, 1.5); (0.2, 1.5); (0.2, 4.5); (0.3, 3); (0.4, 2.1), line: none
(a) [0] For the part A → B of the cycle, explain whether
(a)(i) [1] work is done by the gas or work is done on the gas.
(a)(ii) [1] thermal energy (heat) is absorbed by the gas or is ejected from the gas to the surroundings.
(b) [2] Calculate the work done during the change A → B.
(c) [2] Use Fig. 1 to estimate the total work done during one cycle.
(d) [2] The total thermal energy supplied to the gas during one cycle is 144 kJ. Estimate the efficiency of this heat engine.
-- mark scheme --
(a) [0] 
(a)(i) [1] Work is done on the gas because the gas is compressed (volume decreases). Correct answer and correct explanation required.
(a)(ii) [1] Thermal energy is ejected because the pressure is constant and the volume decreases, so the temperature falls. Correct answer and correct explanation required.
(b) [2] Work done = pΔV OR 1.5 x 10^{5} x 0.30 | Work done = -0.45 x 10^{5} J (45 kJ). Sign must be consistent with (a)(i); allow 0.45 x 10^{5} J described as done on the gas.
(c) [2] Net work done = area enclosed by the cycle (area under CA minus area under AB). Area under CA from V = 0.2 to 0.5 m^3 estimated by trapezoids or by counting squares: 0.375 + 0.255 + 0.18 = 0.81 x 10^5 J (81 kJ). Allow ECF for a different but valid area estimate. Allow area under CA of about 0.75-0.85 x 10^5 J. | Subtract area under AB (1.5 x 10^5 x 0.30 = 0.45 x 10^5 J) to get net work = 0.36 x 10^5 J = 36 kJ. Allow answers in the range 28-44 kJ (about +/-8 kJ) because this is an estimate. Do not allow a negative sign: net work is done by the gas on a clockwise cycle. Do not allow the answer if the area under AB was not subtracted (81 kJ).
(d) [2] Efficiency = work out / heat in OR 36/144 | Efficiency = 0.25 (25%). ECF from (c).
```
changed: volume at A 0.50 m^3 (kept as 0.50 m^3 but pressure changed); volume at B and C 0.10 m^3 -> 0.20 m^3; pressure at A and B 1.0 x 10^5 Pa -> 1.5 x 10^5 Pa; pressure at C 5.0 x 10^5 Pa -> 4.5 x 10^5 Pa; curve points changed; thermal energy supplied 120 kJ -> 144 kJ; work A to B 40 kJ -> 45 kJ; cycle work 60 kJ -> 36 kJ; efficiency 0.5 -> 0.25
notes: check: the mark scheme was corrected after review ((c) The scheme's 36 kJ does not match the plotted points. Trapezoid area under CA from V=0.2 to 0.5: 0.1x(4.5+3)/2 +...)

### numbers p2-2822 (applicable: True, control right: True, 9 calls, $0.204)
**Original**
```
This question is about linear motion.

A police car P is stationary by the side of a road. A car S, exceeding the speed limit, passes the police car P at a constant speed of 18 m s^-1. The police car P sets off to catch car S just as car S passes the police car P. Car P accelerates at 4.5 m s^-2 for a time of 6.0 s and then continues at constant speed. Car P takes a time t seconds to draw level with car S.
(a)(i) [1] State an expression, in terms of t, for the distance car S travels in t seconds.
(a)(ii) [1] Calculate the distance travelled by the police car P during the first 6.0 seconds of its motion.
(a)(iii) [1] Calculate the speed of the police car P after it has completed its acceleration.
(a)(iv) [1] State an expression, in terms of t, for the distance travelled by the police car P during the time that it is travelling at constant speed.
(b) [2] Using your answers to (a), determine the total time t taken for the police car P to draw level with car S.
-- mark scheme --
(a)(i) [1] 18t
(a)(ii) [1] s = 1/2 × 4.5 × 6^2 = 81 m
(a)(iii) [1] v = at = 6 × 4.5 = 27 m s^-1
(a)(iv) [1] 27(t – 6)
(b) [2] idea of (a)(i) = (a)(ii) + (a)(iv); 18t = 81 + 27(t – 6) | t = 9.0 s
```
**Variant 1: OK** (solver: agree, blind score 6/6)
**Rewritten**
```
This question is about linear motion.

A police car P is stationary by the side of a road. A car S, exceeding the speed limit, passes the police car P at a constant speed of 21 m s^{-1}. The police car P sets off to catch car S just as car S passes the police car P. Car P accelerates at 5.6 m s^{-2} for a time of 4.0 s and then continues at constant speed. Car P takes a time t seconds to draw level with car S.
(a)(i) [1] State an expression, in terms of t, for the distance car S travels in t seconds.
(a)(ii) [1] Calculate the distance travelled by the police car P during the first 4.0 seconds of its motion.
(a)(iii) [1] Calculate the speed of the police car P after it has completed its acceleration.
(a)(iv) [1] State an expression, in terms of t, for the distance travelled by the police car P during the time that it is travelling at constant speed.
(b) [2] Using your answers to (a), determine the total time t taken for the police car P to draw level with car S.
-- mark scheme --
(a)(i) [1] 21t
(a)(ii) [1] s = 1/2 × 5.6 × 4.0^2 = 44.8 m (45 m)
(a)(iii) [1] v = at = 5.6 × 4.0 = 22.4 m s^{-1}
(a)(iv) [1] 22.4(t – 4) Allow 22.4(t – 4.0). ECF from (a)(iii)
(b) [2] Equates the distances: distance of S = distance of P, i.e. 21t = 44.8 + 22.4(t – 4). Allow ECF from (a)(i), (a)(ii) and (a)(iv). | Solves correctly: 21t = 22.4t – 44.8, so 1.4t = 44.8 and t = 32 s. Allow 32.0 s. Allow ECF from earlier values. Do not allow a bare answer with no unit.
```
changed: speed of S 18 -> 21 m s^-1 (corrected from 24 so that P's final speed of 22.4 m s^-1 exceeds the speed of S and P can catch S); acceleration 4.5 -> 5.6 m s^-2; acceleration time 6.0 -> 4.0 s
notes: check: corrected after the checks found: part (b): the working gives -28, which no mark point shows: check the science and the arithmetic; check: the mark scheme was corrected after review ((b) t = 32 s is wrong for the equation given: 21t = 44.8 + 22.4(t – 4) gives 21t = 22.4t – 44.8, so 1.4t = 44.8 and t =...)
**Variant 2: OK** (solver: concern, blind score 6/6)
**Rewritten**
```
This question is about linear motion.

A police car P is stationary by the side of a road. A car S, exceeding the speed limit, passes the police car P at a constant speed of 12 m s^{-1}. The police car P sets off to catch car S just as car S passes the police car P. Car P accelerates at 6.8 m s^{-2} for a time of 8.0 s and then continues at constant speed. Car P takes a time t seconds to draw level with car S.
(a)(i) [1] State an expression, in terms of t, for the distance car S travels in t seconds.
(a)(ii) [1] Calculate the distance travelled by the police car P during the first 8.0 seconds of its motion.
(a)(iii) [1] Calculate the speed of the police car P after it has completed its acceleration.
(a)(iv) [1] State an expression, in terms of t, for the distance travelled by the police car P during the time that it is travelling at constant speed.
(b) [2] Using your answers to (a), determine the total time t taken for the police car P to draw level with car S.
-- mark scheme --
(a)(i) [1] 12t
(a)(ii) [1] s = 1/2 × 6.8 × 8^2 = 217.6 m (220 m)
(a)(iii) [1] v = at = 6.8 × 8 = 54.4 m s^{-1}
(a)(iv) [1] 54.4(t – 8) Allow 54.4(t – 8.0). ECF from (a)(iii)
(b) [2] idea of (a)(i) = (a)(ii) + (a)(iv); 12t = 217.6 + 54.4(t – 8) | t = 5.1 s
```
changed: speed of S 18 -> 12 m s^-1; acceleration 4.5 -> 6.8 m s^-2; acceleration time 6.0 -> 8.0 s
notes: check: the solver raised a concern: The data are inconsistent with the question's setup: P overtakes S at about 3.5 s, during its acceleration phase, before the 8.0 s acceleration ends, so the constant-speed method gives an invalid t...; check: Variant 2 gives a t that is less than the 8.0 s acceleration time, so the police car would not yet be at constant speed. The model of the motion fails and the answer is physically inconsistent.

### numbers p2-3375 (applicable: True, control right: True, 6 calls, $0.276)
**Original**
```
This question is about determining the surface area of the star Wolf-359.
(a) [2] Distinguish between apparent brightness and apparent magnitude.
Apparent brightness:
Apparent magnitude:
(b) [3] Outline how the surface temperature of a star is determined.
(c) [0] The following data are available for the star Wolf-359 and the Sun.
Apparent brightness of Wolf-359 = 1.97×10^-12 W m^-2
Distance of Wolf-359 from Earth = 4.93×10^5 AU
Surface temperature of Wolf-359 = 4.00×10^3 K
Surface temperature of Sun = 6.00×10^3 K

For Wolf-359, use the data to,
(c)(i) [2] suggest which method is used to measure its distance from Earth.
(c)(ii) [2] explain whether its apparent magnitude is greater or less than the apparent magnitude of the Sun.
(c)(iii) [3] deduce that its luminosity is 1.35×10^23 W.
(d) [2] Determine the surface area of Wolf-359.
-- mark scheme --
(a) [2] apparent brightness: power incident per square metre of surface of Earth; | apparent magnitude: a measure of how bright a star appears (to the eye) viewed from Earth;
(b) [3] measure the blackbody spectrum (of the star) / analysis of intensity-wavelength graph; | to find the wavelength at which the emitted energy is a maximum; Accept statements in terms of peak wavelength. | use Wien's displacement law or λmax = 2.90×10^-3 / T to find temperature;
(c)(i) [2] 4.93×10^5 AU = 2.39 pc or distance less than 100 pc; | (which is easily) measured by (stellar) parallax;
(c)(ii) [2] lower temperature than the Sun and further away from the Sun; | therefore less bright so apparent magnitude is greater;
(c)(iii) [3] L = 4πd^2 b; | d = (4.93×10^5 ×1.50×10^11) = 7.40×10^16 m; | L = 4×3.14×7.40^2 ×10^32 ×1.97×10^-12 = 1.35×10^23 W. Carefully verify the correct use of numerical values to reach the answer.
(d) [2] A = L/(σT^4); | = 1.35×10^23 / (5.67×10^-8 ×(4.00×10^3)^4) = 9.30×10^15 m^2;
```
**Variant 1: OK** (solver: concern, blind score 13/14)
**Rewritten**
```
This question is about determining the surface area of the star Wolf-359.
(a) [2] Distinguish between apparent brightness and apparent magnitude.
Apparent brightness:
Apparent magnitude:
(b) [3] Outline how the surface temperature of a star is determined.
(c) [0] The following data are available for the star Wolf-359 and the Sun.
Apparent brightness of Wolf-359 = 7.40×10^{-12} W m^{-2}
Distance of Wolf-359 from Earth = 3.06×10^{5} AU
Surface temperature of Wolf-359 = 5.24×10^{3} K
Surface temperature of Sun = 7.10×10^{3} K
For Wolf-359, use the data to,
(c)(i) [2] suggest which method is used to measure its distance from Earth.
(c)(ii) [2] explain whether its apparent magnitude is greater or less than the apparent magnitude of the Sun.
(c)(iii) [3] deduce that its luminosity is 1.96×10^{23} W.
(d) [2] Determine the surface area of Wolf-359.
-- mark scheme --
(a) [2] apparent brightness: power incident per square metre of surface of Earth; | apparent magnitude: a measure of how bright a star appears (to the eye) viewed from Earth;
(b) [3] measure the blackbody spectrum (of the star) OR analysis of intensity-wavelength graph; | to find the wavelength at which the emitted energy is a maximum; Allow statements in terms of peak wavelength. | use Wien's displacement law OR λ_{max} = 2.90×10^{-3} / T to find temperature;
(c) [0] 
(c)(i) [2] 3.06×10^{5} AU = 1.48 pc OR distance less than 100 pc; | (which is easily) measured by (stellar) parallax;
(c)(ii) [2] lower temperature than the Sun and further away from the Sun; | therefore less bright so apparent magnitude is greater;
(c)(iii) [3] L = 4πd^{2}b; | d = (3.06×10^{5} × 1.50×10^{11}) = 4.59×10^{16} m; | L = 4π × (4.59×10^{16})^{2} × 7.40×10^{-12} = 1.96×10^{23} W; Carefully verify the correct use of numerical values to reach the answer.
(d) [2] A = L / (σT^{4}); | = 1.96×10^{23} / (5.67×10^{-8} × (5.24×10^{3})^{4}) = 4.58×10^{15} m^{2}; Allow 4.59×10^{15} m^{2} if rounded values are used.
```
changed: apparent brightness 1.97×10^-12 -> 7.40×10^-12 W m^-2; distance 4.93×10^5 AU -> 3.06×10^5 AU; Wolf-359 temperature 4.00×10^3 K -> 5.24×10^3 K; Sun temperature 6.00×10^3 K -> 7.10×10^3 K; luminosity 1.35×10^23 W -> 1.96×10^23 W; distance in metres 7.40×10^16 m -> 4.59×10^16 m; distance in parsec 2.39 pc -> 1.48 pc; surface area 9.30×10^15 m^2 -> 4.58×10^15 m^2
notes: check: the solver raised a concern: The Sun's surface temperature of 7.10×10^3 K is unrealistic (the actual value is about 5800 K). It is not needed for the calculations. The given Wolf-359 temperature of 5.24×10^3 K is also much...
**Variant 2: OK** (solver: concern, blind score 13/14)
**Rewritten**
```
This question is about determining the surface area of the star Wolf-359.
(a) [2] Distinguish between apparent brightness and apparent magnitude.
Apparent brightness:
Apparent magnitude:
(b) [3] Outline how the surface temperature of a star is determined.
(c) [0] The following data are available for the star Wolf-359 and the Sun.
Apparent brightness of Wolf-359 = 8.35×10^{-13} W m^{-2}
Distance of Wolf-359 from Earth = 6.94×10^{5} AU
Surface temperature of Wolf-359 = 3.20×10^{3} K
Surface temperature of Sun = 6.70×10^{3} K
For Wolf-359, use the data to,
(c)(i) [2] suggest which method is used to measure its distance from Earth.
(c)(ii) [2] explain whether its apparent magnitude is greater or less than the apparent magnitude of the Sun.
(c)(iii) [3] deduce that its luminosity is 1.14×10^{23} W.
(d) [2] Determine the surface area of Wolf-359.
-- mark scheme --
(a) [2] apparent brightness: power incident per square metre of surface of Earth; | apparent magnitude: a measure of how bright a star appears (to the eye) viewed from Earth;
(b) [3] measure the blackbody spectrum (of the star) OR analysis of intensity-wavelength graph; | to find the wavelength at which the emitted energy is a maximum; Allow statements in terms of peak wavelength. | use Wien's displacement law OR λ_{max} = 2.90×10^{-3} / T to find temperature;
(c) [0] 
(c)(i) [2] 6.94×10^{5} AU = 3.36 pc OR distance less than 100 pc; | (which is easily) measured by (stellar) parallax;
(c)(ii) [2] lower temperature than the Sun and further away from the Sun; | therefore less bright so apparent magnitude is greater;
(c)(iii) [3] L = 4πd^{2}b; | d = (6.94×10^{5} × 1.50×10^{11}) = 1.04×10^{17} m; | L = 4π × (1.041×10^{17})^{2} × 8.35×10^{-13} = 1.14×10^{23} W; Carefully verify the correct use of numerical values to reach the answer.
(d) [2] A = L / (σT^{4}); | = 1.14×10^{23} / (5.67×10^{-8} × (3.20×10^{3})^{4}) = 1.91×10^{16} m^{2}; Allow 1.92×10^{16} m^{2} if rounded values are used.
```
changed: apparent brightness 1.97×10^-12 -> 8.35×10^-13 W m^-2; distance 4.93×10^5 AU -> 6.94×10^5 AU; Wolf-359 temperature 4.00×10^3 K -> 3.20×10^3 K; Sun temperature 6.00×10^3 K -> 6.70×10^3 K; luminosity 1.35×10^23 W -> 1.14×10^23 W; distance in metres 7.40×10^16 m -> 1.04×10^17 m; distance in parsec 2.39 pc -> 3.36 pc; surface area 9.30×10^15 m^2 -> 1.91×10^16 m^2
notes: check: the solver raised a concern: The Sun's apparent brightness is not given in the data, so part (c)(ii) needs a known value (about 1.4×10^3 W m^-2 at 1 AU) from outside the question. The Sun's temperature of 6.70×10^3 K is also...

### context p2-1826 (applicable: False, control right: None, 1 calls, $0.014)
**Original**
```
This question is about asteroids.
(a) [1] State the nature of an asteroid.
(b) [1] State the position of the asteroid belt in the solar system.
-- mark scheme --
(a) [1] minor planet / rocky/icy/metallic body;
(b) [1] situated between (orbits of) Mars and Jupiter; Allow answers in terms of near-Earth asteroids or Trojan asteroids.
```
Not applicable: The question is pure recall about asteroids and the asteroid belt, so the setting is the point of the question and cannot be changed without altering the science being tested.

### context p2-2889 (applicable: True, control right: True, 17 calls, $0.495)
**Original**
```
This question is about wind energy.

It is required to design wind turbines for a wind farm for which the following information is available.

Total required annual electrical energy output from the wind farm = 120 TJ
Maximum number of turbines for which there is space on the farm = 20
Average annual wind speed at the site = 9.0 m s^-1
(a) [3] Deduce that the average power output required from one turbine is 0.19 MW.
(b) [3] Estimate the blade radius of the wind turbine that will give a power output of 0.19 MW. (Density of air = 1.2 kg m^-3)
(c) [1] State one reason why your answer to (b) is only an estimate.
(d) [2] Discuss briefly one disadvantage of generating power from wind energy.
-- mark scheme --
(a) [3] power = energy/time = 120×10^12 / (60×60×24×365) | = 3.8×10^6 W | therefore, for one turbine = 0.19 MW
(b) [3] using p = 1/2 ρAv^3, A = 2p/(ρv^3) | therefore, A = (2×1.9×10^5)/(1.2×9.0^3) = 4.3×10^2 m^2 | use A = πr^2 to give r = 12 m
(c) [1] the wind speed varies over the year / not all the wind energy will be transferred into mechanical power / energy loss due to friction in the turbine / energy loss in converting to electrical energy / density of air varies with temperature. Do not accept something like "turbines are not 100 % efficient".
(d) [2] take up so much room; that not possible to produce enough energy to meet a country's requirements; OR noisy; and this could have an effect on local fauna; OWTTE | Award [1] for statement of disadvantage and [1] for some justification of statement.
```
**Variant 1: OK** (solver: agree, blind score 9/9, Underwater tidal stream turbines)
**Rewritten**
```
This question is about tidal stream energy.

It is required to design underwater turbines for a tidal stream farm for which the following information is available.

Total required annual electrical energy output from the farm = 120 TJ
Maximum number of turbines for which there is space on the sea bed = 20
Average speed of the tidal current at the site = 2.0 m s^{-1}

Assume that the turbine blades sweep out a circle and that the power available to a turbine is the kinetic energy per second of the water passing through that circle, P = 1/2 ρAv^{3}. The density of sea water is 1030 kg m^{-3}.
(a) [3] Deduce that the average power output required from one turbine is 0.19 MW.
(b) [3] Estimate the blade radius of the tidal turbine that will give a power output of 0.19 MW. State the area swept by the blades in your working.
(c) [1] State one reason why your answer to (b) is only an estimate.
(d) [2] Discuss briefly one disadvantage of generating power from tidal stream energy.
-- mark scheme --
(a) [3] power = energy / time = 120×10^{12} / (60×60×24×365) | = 3.8×10^{6} W for the whole farm | for one turbine 3.8×10^{6} / 20 = 1.9×10^{5} W = 0.19 MW
(b) [3] Rearranges P = 1/2 ρAv^3 to A = 2P/(ρv^3), OR substitutes A = (2 × 1.9×10^5)/(1030 × 2.0^3). Allow ECF from the value of P in (a). | States the swept area A ≈ 46 m^2 (accept 46.1 m^2, allow 46.1 to 46.2 m^2). Allow ECF. Do not penalise if the area appears only as part of the working, e.g. via r^2 ≈ 14.7 m^2 (14.68 m^2). | Uses A = πr^2 to give r = √(46.1/π) = 3.8 m (allow 3.83 to 3.84 m). Allow ECF from the value of A. Do not allow a radius without a unit (e.g. 3.8 on its own) or if no area is stated or implied in the working.
(c) [1] the speed of the current varies with the tide / over the year OR not all the kinetic energy of the water is transferred into mechanical power OR energy loss due to friction in the turbine OR energy loss in converting to electrical energy OR density of sea water varies with temperature / salinity. Do not allow 'turbines are not 100 % efficient'.
(d) [2] a valid disadvantage is stated, e.g. the turbines may harm marine life OR the structures obstruct shipping OR the installation is costly / hard to maintain in sea water | some justification, e.g. rotating blades can injure fish / the farm cannot be placed in some shipping lanes / corrosion damages equipment. OWTTE
```
changed: setting: wind farm -> tidal stream farm; fluid: air (1.2 kg m^-3) -> sea water (1030 kg m^-3); average speed 9.0 m s^-1 -> 2.0 m s^-1 (realistic for water); blade radius answer 12 m -> 3.8 m; context now states P = 1/2 ρAv^3 and part (b) asks for the swept area in the working, with mark points allowing ECF and the r^2 route; disadvantage and reason in (c),(d) reworded for tidal setting
notes: check: corrected after the checks found: the blind solver lost marks on calculation part (b) ((b): Area 46 m^2 was never stated; the student's r^2 = 14.7 is correct but the working was not the 'A =...; check: skills or steps differ from the original (The question now gives the power formula and asks students to state the swept area in their working, so the recall of P = 1/2 ρAv^3 is no...); check: the mark scheme was corrected after review ((b) A = 2×1.9×10^5/(1030×2.0^3) = 3.8×10^5/8240 = 46.1 m^2, which is correct, but the scheme says r^2 = 14.7 m^2 and r...); check: the mark scheme was corrected after review ((b) says r^2 ≈ 14.7 m^2 (14.68 m^2) and r = 3.83 to 3.84 m. These are correct: 2×1.9e5/(1030×8)=46.12 m^2...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer found no actual error: A = 2(1.9×10^5)/(1030×8) = 46.1 m^2, r^2 = 14.68 m^2 and r = 3.83 m ≈ 3.8 m, so the scheme's values are...)
**Variant 2: OK** (solver: agree, blind score 9/9, Floating river hydrokinetic turbines)
**Rewritten**
```
This question is about river energy.

It is required to design floating turbines that are anchored in a fast-flowing river for a hydrokinetic power scheme. The following information is available.

Total required annual electrical energy output from the scheme = 120 TJ
Maximum number of turbines for which there is space along the river = 20
Average speed of the river water at the site = 2.4 m s^{-1}

Assume that the turbine blades sweep out a circle and that the kinetic energy of the water passing through that circle is the energy available. The density of river water is 1000 kg m^{-3}.
(a) [3] Deduce that the average power output required from one turbine is 0.19 MW.
(b) [3] Estimate the blade radius of the river turbine that will give a power output of 0.19 MW.
(c) [1] State one reason why your answer to (b) is only an estimate.
(d) [2] Discuss briefly one disadvantage of generating power from river energy.
-- mark scheme --
(a) [3] power = energy / time = 120×10^{12} / (60×60×24×365) | = 3.8×10^{6} W for the whole scheme | for one turbine 3.8×10^{6} / 20 = 1.9×10^{5} W = 0.19 MW
(b) [3] Uses the kinetic energy flow rate P = 1/2 ρAv^3 with A = πr^2 for the swept circle, i.e. P = 1/2 ρπr^2 v^3 (or A = 2P/(ρv^3)). | Substitutes correctly: A = 2×1.9×10^5 / (1000 × 2.4^3) = 3.8×10^5 / 13824 = 27.5 m^2 (or r^2 = 8.75 m^2). Allow 27 or 28 m^2 from rounding. | Solves for r = sqrt(27.5/π) = 2.96 m, i.e. about 3.0 m. Allow 2.9 to 3.0 m (28 m^2 gives 2.98 m). Allow ECF from the area. Do not allow an answer with a wrong or missing unit.
(c) [1] the speed of the river varies with the season / rainfall OR not all the kinetic energy of the water is transferred into mechanical power OR energy loss due to friction in the turbine OR energy loss in converting to electrical energy OR density of water varies with temperature. Do not allow 'turbines are not 100 % efficient'.
(d) [2] a valid disadvantage is stated, e.g. the turbines obstruct boats OR may harm fish OR output depends on rainfall / drought | some justification, e.g. the river cannot then be used safely for navigation / blades can injure fish / output falls to near zero when the river flow is low. OWTTE
```
changed: setting: wind farm -> river turbine scheme; fluid: air (1.2 kg m^-3) -> river water (1000 kg m^-3); average speed 9.0 m s^-1 -> 2.4 m s^-1 (realistic for a fast river); blade radius answer 12 m -> 3.0 m; disadvantage and reason in (c),(d) reworded for river setting
notes: check: The formula is not given, but the question describes the kinetic energy of the water through the circle, which matches the original. Part (d) is now about river energy and is more open.; check: the mark scheme was corrected after review ((b) A = 3.8×10^5/(1000×13.824) = 27.5 m^2, which rounds to 27 or 28 m^2. With A = 28 m^2, r = sqrt(28/π) = 2.98 m...); check: the mark scheme was corrected after review ((b) A = 3.8×10^5/13824 = 27.49 m^2, which is fine. However r = sqrt(27.5/π) = sqrt(8.75) = 2.96 m, which is fine. The...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The scheme's values all recompute correctly: A = 3.8×10^5/13824 = 27.5 m^2, r^2 = 8.75 m^2, r = 2.96 m (about 3.0 m), and 28 m^2 gives 2.98...)

### context p2-2334 (applicable: False, control right: None, 1 calls, $0.020)
**Original**
```
The diagram shows a section AB of a long conductor carrying a current I. Above AB a conducting rod CD can slide up and down on two vertical metal rods while making electrical contact with them as shown. There is a small amount of friction as CD slides.
[figure] Circuit diagram: two vertical metal rods joined at the top by a wire containing a cell (battery) and a switch S. A horizontal conducting rod CD, with C on the l
(a) [0] When switch S is closed, so that current flows in CD, CD moves upwards and eventually comes to rest at a certain height above AB. Explain:
(a)(i) [1] why CD initially starts to move upwards.
(a)(ii) [2] why CD eventually comes to rest at a certain height above AB.
(b) [5] Given the following data, determine the height h to which CD rises.

Mass of CD: 10 g
Length of CD: 30 cm
Current in AB: 1000 A
Current in CD: 80 A
(c) [0] If there were no friction on CD, it would not actually come to rest at this position, but would oscillate up and down about the position.
(c)(i) [2] Explain this behaviour.
(c)(ii) [2] Would this oscillation be simple harmonic in nature? Explain.
(d) [3] The switch S is opened, so that the current does not flow in CD, and CD falls.
Explain why a potential difference arises between the ends of CD as it falls.
(e) [2] As CD falls lower, the potential difference between its ends increases. Give two reasons why it increases.
-- mark scheme --
(a)(i) [1] When CD is near AB the magnetic force on CD (in the magnetic field of AB) is greater than CD's weight
(a)(ii) [2] As CD gets further away, the magnetic force diminishes | When it is equal to CD's weight the net force on CD is zero and CD can remain in equilibrium
(b) [5] F/L = (mu0/2pi)(I1 I2/d) | At equilibrium F = mg, i.e. L x (mu0/2pi)(I1 I2/d) = mg | thus d = L x (mu0/2pi)(I1 I2/(mg)) | d = 0.3 x (4pi x 10^-7/2pi) x 1000 x 80 / ((10 x 10^-3) x 10) | = 4.8 x 10^-2 m = 4.8 cm
(c)(i) [2] Rod is moving as it reaches the equilibrium position of zero force, so it continues upwards, decelerating, stops higher up, | then comes back down, going past the equilibrium position again, etc.
(c)(ii) [2] Oscillation would not be simple harmonic | because the net force is not proportional to the displacement from equilibrium position
(d) [3] Conductor is moving perpendicular to a magnetic field, so emf arises (force on electrons) (or express in terms of changing flux through circuit) | Charge separation means ends become charged | resulting in PD between ends of rod
(e) [2] it falls faster | the magnetic field of AB gets greater as CD gets closer
```
Not applicable: The question depends on a diagram of a rod sliding on vertical rails above a long current-carrying conductor, and the available figure kinds (graph, grid, circuit, scale) cannot draw that geometry.

### both p2-688 (applicable: None, control right: None, 0 calls, $0.885)
**Original**
```
This question is in two parts. Part 1 is about energy sources and the greenhouse effect. Part 2 is about gravitational potential.

Part 1 Energy sources and the greenhouse effect
[figure] Graph of gravitational potential V / 10^6 J kg^-1 (vertical axis, from -0.5 at top to -2.0 at bottom, ticks at -0.5, -1.0, -1.5, -2.0) against R / 10^8 m (horiz
(a) [0] Nuclear fuels, unlike fossil fuels, produce no greenhouse gases.
(a)(i) [1] Identify two greenhouse gases.
(a)(ii) [4] Discuss, with reference to the mechanism of infrared absorption, why the temperature of the Earth's surface would be lower if there were no greenhouse gases present in the atmosphere.
(a)(iii) [1] State one advantage of power production using fossil fuels compared to using nuclear fuels.
(b) [3] Outline the reason why fuel enrichment is necessary for the fuel used in a commercial nuclear reactor.
(c) [0] A domestic water tank contains 620 kg of water. You are asked to compare raising the temperature of the water by 25 K using the energy available from nuclear fission and the energy available from the Sun. The following data are available.

Energy density of uranium-235 = 2.0×10^13 J kg^-1
Area of solar panels used = 23 m^2
Average solar power during daylight = 0.74 kW m^-2
Specific heat capacity of water = 4.2×10^3 J kg^-1 K^-1

Determine the
(c)(i) [2] mass of uranium-235 that is needed to raise the temperature of the water by 25 K.
(c)(ii) [2] time in hours required to raise the temperature of the water by 25 K using the solar panels.
(d) [2] The solar energy in (c) is used to heat the water directly, whereas the nuclear energy must first be converted into electrical energy in the nuclear power station. Outline the energy transformations that take place within the nuclear power station in the production of electrical power.
(e) [3] Define gravitational potential at a point in a gravitational field.
(f) [0] The graph shows how the gravitational potential V of Earth varies with distance R from the centre of Earth in the range R = 2.0×10^8 m to R = 5.0×10^8 m.

The Moon is at a distance of 4.0×10^8 m from the centre of Earth. At some time in the past it was at a distance of 2.7×10^8 m from the centre of Earth.

Use the graph opposite to determine
(f)(i) [4] the present day magnitude of the acceleration of the Moon.
(f)(ii) [2] by how much the potential energy of the Moon has changed as a result of moving from R = 2.7×10^8 m to R = 4.0×10^8 m. The mass of the Moon is 7.4×10^22 kg.
(g) [1] State why the change of potential energy in (f)(ii) is an increase.
-- mark scheme --
(a)(i) [1] methane/CH4, water vapour/H2O, carbon dioxide/CO2, nitrous oxide/N2O; Award [1] for two of the above.
(a)(ii) [4] Mechanism: mention of resonance; natural frequency of (resonating) greenhouse gas molecules is same as that of infrared radiation from Earth; OR mention of energy level differences; differences between energy levels of greenhouse gas molecules matches energy of infrared radiation from Earth; | Mechanism [2] as above (second mark point of the mechanism pair) | Explanation: less infrared trapped if absorption is reduced; so more infrared is transmitted through atmosphere; OR more infrared is trapped if absorption is increased; so more infrared is re-radiated back to Earth; | Explanation [2] as above (second mark point of the explanation pair). Allow only one variant for each alternative. [4 max]
(a)(iii) [1] no radioactive waste; no radiation risks to users; lower expense of decommissioning / easier to decommission / easier to install / lower set-up cost; transportation and storage less hazardous/safer; simpler technology; cannot be used for military purposes; fossil fuels can be extracted/found more easily; no chance of catastrophic accident/meltdown/Chernobyl; [1 max]
(b) [3] U-235 is (much) more fissionable that U-238 / U-238 is a good absorber of neutrons / U-238 removes neutrons from the reaction / U-238 cannot produce a chain/sustainable reaction; | (naturally occurring) uranium (ore) contains more U-238 (atoms) than U-235 (atoms) / very little U-235 in ore; | in fuel enrichment, U-238 is removed / the percentage of U-235 is increased / the ratio of U-235 to U-238 is increased / amount of U-235 increases;
(c)(i) [2] energy required = (620×25×4.2×10^3 =) 6.51×10^7 J; | mass of U-235 required = (6.51×10^7 / 2.0×10^13 =) 3.3×10^-6 kg;
(c)(ii) [2] energy supplied = 23×740×3600×time; | time = (6.51×10^7 / (23×740×3600) =) 1.1 hr / 1 hour 4 minutes; Award [1 max] for correct answer expressed in seconds (3825 s).
(d) [2] kinetic energy of fission fragments into thermal energy / nuclear energy into thermal energy of the coolant/water/steam; | thermal energy into kinetic energy of (rotating) magnets/coils/turbines/generators (then to electrical energy); Do not accept "heat energy" or "mechanical energy".
(e) [3] work done per unit mass; | in bringing (test) mass from infinity to point; | reference to small/point (test) mass;
(f)(i) [4] tangent construction attempted at R = 4.0×10^8 m; | triangle/pair of coordinates used in calculation; | attempt to calculate gradient; | 2.5×10^-3 m s^-2; (accept answers in the range of 2.2 to 2.7) Award [1 max] for V/R to give (-)2.1×10^-3.
(f)(ii) [2] change in V = 0.45×10^6 - 0.50×10^6 J kg^-1; | change in PE = (0.5×10^6 × 7.4×10^22 =) 3.3-3.7×10^28 J;
(g) [1] work is done against the gravitational field of Earth / Moon is now closer to infinity/further from Earth / -GMm/R means that as R increases potential increases/becomes less negative;
```

### both p2-1015 (applicable: True, control right: True, 5 calls, $0.117)
**Original**
```
The graph shows the variation with distance from the Earth of the recessional velocities of distant galaxies.
[figure] Line graph with grid. Vertical axis: recessional velocity / × 10^4 km s^-1, scale 0 to 6 in steps of 1. Horizontal axis: distance from Earth / Mpc, scale 0 to 8
(a) [2] Outline how Hubble measured the recessional velocities of galaxies.
(b) [3] Using the graph, determine in s, the age of the universe.
-- mark scheme --
(a) [2] measured redshift «z» of star | use of Doppler formula OR z~v/c OR v = cΔλ/λ to find v
(b) [3] use of gradient or any point on the line to obtain any expression for either H = v/d or t = d/v | correct conversion of d to m and v to m/s | = 4.6×10^17 «s»
```
**Variant 1: OK** (solver: agree, blind score 5/5, Survey telescope observing galaxy clusters)
**Rewritten**
```
A survey telescope measures the light from distant galaxy clusters. Fig. 1 shows the variation with distance from the Earth of the recessional velocities of the clusters. Assume the clusters have always moved at their present speed.
[figure] graph, x: distance from Earth / Mpc (0 to 800), y: recessional velocity / 10^{4} km s^{-1} (0 to 8), crosses at (100, 1); (200, 2); (400, 4); (600, 6); (800, 8)
(a) [2] Outline how astronomers determine the recessional velocity of a galaxy cluster from the light received from it.
(b) [3] Using Fig. 1, determine, in s, the age of the universe.
-- mark scheme --
(a) [2] Measures the redshift z (the shift in wavelength of spectral lines) of the light from the cluster | Uses the Doppler formula OR z ≈ v/c OR v = cΔλ/λ to find v
(b) [3] Uses the gradient OR any point on the line to obtain an expression for H = v/d OR t = d/v | Correct conversion of d to m (1 Mpc = 3.09×10^{22} m) and v to m s^{-1} | t = 3.1×10^{17} s (accept 3.09×10^{17} s)
```
changed: Hubble constant about 67 km s^{-1} Mpc^{-1} -> 100 km s^{-1} Mpc^{-1}; Graph points: line now rises to 8×10^{4} km s^{-1} at 800 Mpc (6.0×10^{4} km s^{-1} at 600 Mpc); Vertical axis maximum 6 -> 8; Age answer 4.6×10^{17} s -> 3.09×10^{17} s; Setting: galaxies -> galaxy clusters seen by a survey telescope; wording changed
notes: check: The line has gradient 1×10^4 km/s per 100 Mpc (a clean value), so the numbers are slightly easier to read than the original's ~5.2 at 780 Mpc. Adds an explicit assumption of constant speed.
**Variant 2: OK** (solver: concern, blind score 5/5, Supernova host galaxies observed by astronomers)
**Rewritten**
```
Astronomers record the light from Type Ia supernovae in distant host galaxies. Fig. 1 shows the variation of the recessional velocity of the host galaxies with their distance from the Earth. Assume the galaxies have always moved at their present speed.
[figure] graph, x: distance from Earth / Mpc (0 to 800), y: recessional velocity / 10^{4} km s^{-1} (0 to 5), crosses at (200, 1); (400, 2); (600, 3); (800, 4), line: st
(a) [2] Describe how the recessional velocity of a host galaxy is found from the spectrum of the light that astronomers receive from it.
(b) [3] Use Fig. 1 to calculate, in s, the age of the universe.
-- mark scheme --
(a) [2] Measures the redshift z (the shift in wavelength of spectral lines) of the light from the galaxy | Uses the Doppler formula OR z ≈ v/c OR v = cΔλ/λ to find v
(b) [3] Uses the gradient OR any point on the line to obtain an expression for H = v/d OR t = d/v | Correct conversion of d to m (1 Mpc = 3.09×10^{22} m) and v to m s^{-1} | t = 6.2×10^{17} s (accept 6.18×10^{17} s)
```
changed: Hubble constant about 67 km s^{-1} Mpc^{-1} -> 50 km s^{-1} Mpc^{-1}; Graph points: line now rises to 4.0×10^{4} km s^{-1} at 800 Mpc; Vertical axis maximum 6 -> 5; Age answer 4.6×10^{17} s -> 6.18×10^{17} s; Setting: galaxies -> Type Ia supernova host galaxies; wording changed
notes: check: the solver raised a concern: The question mentions Type Ia supernovae but the plotted data (v = 50 km/s/Mpc) is fine; however the Mpc-to-km conversion is not given so it must be recalled (1 Mpc = 3.09×10^19 km). Otherwise no...; check: skills or steps differ from the original (Command word in (a) changes from 'Outline' to 'Describe', and (b) from 'determine' to 'calculate'. These are close but not identical....)

### both p2-2501 (applicable: True, control right: False, 14 calls, $0.443)
**Original**
```
This question is about the relativistic motion of particles called pions.
(a) [0] One of the two postulates of Einstein's theory of Special Relativity can be stated as all inertial observers will measure the same value for the free space velocity of light.
(a)(i) [1] Explain what is meant by the term inertial observer.
(a)(ii) [1] State the other postulate of Special Relativity.
(b) [1] The accelerator at the Brookhaven National Laboratory produces a beam of pions. The pions are unstable and last on average 2.55×10^-8 s before decaying. This time is a proper time. Explain what is meant by the term proper time in this context.
(c) [0] After pions are produced they travel along a tube with a speed of 0.98c as measured in the laboratory frame of reference.

Determine, as measured in the laboratory frame of reference,
(c)(i) [3] the average time that the pions last before decaying.
(c)(ii) [2] the average distance the pions travel along the tube before decaying.
(d) [5] From the pions' point of view they are stationary and it is the tube that is moving past them. Confirm by calculation, using appropriate values of distance and time, that the speed of the tube relative to the pions is the same as the speed of the pions relative to the laboratory reference frame.
-- mark scheme --
(a)(i) [1] an observer at rest or moving with constant velocity (accept just constant velocity)
(a)(ii) [1] the laws of physics are the same for all inertial observers
(b) [1] the time as measured in the pion's reference frame
(c)(i) [3] calculation of γ = 5 | t = γt0 | = 5×2.55×10^-8 = 1.28×10^-7 s
(c)(ii) [2] s = vt | = 0.98×3×10^8×1.28×10^-7 = 37.6 m
(d) [5] length of tube that passed a pion before it decays L0 = L/γ | = 37.6/5 = 7.52 m (choosing length of tube = distance travelled before pions decay – no need for answers to state this, they could use other lengths) | speed of tube v = d/t = 7.52/2.55×10^-8 | = 2.95×10^8 m s^-1 | = 0.98c
```
**Variant 1: OK** (solver: uncertain, blind score 0/13, kaons in a particle accelerator beam line)
**Rewritten**
```
This question is about the relativistic motion of unstable particles called kaons.

Kaons are produced when a proton beam hits a target at a particle physics facility. They then travel along an evacuated beam line. The kaons are unstable and last on average 1.24×10^{-8} s, measured in their own frame of reference, before decaying. In the laboratory frame of reference the kaons travel along the beam line with a speed of 0.80c.
(a) [0] One of the two postulates of Einstein's theory of Special Relativity can be stated as: all inertial observers will measure the same value for the free space velocity of light.
(a)(i) [1] Explain what is meant by the term inertial observer.
(a)(ii) [1] State the other postulate of Special Relativity.
(b) [1] The lifetime of 1.24×10^{-8} s of the kaons is a proper time. Explain what is meant by the term proper time in this context.
(c) [0] Determine, as measured in the laboratory frame of reference,
(c)(i) [3] the average time that the kaons last before decaying.
(c)(ii) [2] the average distance the kaons travel along the beam line before decaying.
(d) [5] From the kaons' point of view they are stationary and it is the beam line that is moving past them. Confirm by calculation, using appropriate values of distance and time, that the speed of the beam line relative to the kaons is the same as the speed of the kaons relative to the laboratory reference frame.
-- mark scheme --
(a) [0] 
(a)(i) [1] an observer at rest or moving with constant velocity OR an observer who is not accelerating. Allow just 'constant velocity'.
(a)(ii) [1] the laws of physics are the same for all inertial observers OWTTE
(b) [1] the time interval between creation and decay as measured in the kaon's own (rest) frame of reference OWTTE
(c) [0] 
(c)(i) [3] Use of the time dilation relation t = γt0 with γ = 1/sqrt(1 - v^2/c^2) | γ = 1/sqrt(1 - 0.80^2) = 1/0.60 = 1.67 (allow 1.666 ) | t = 1.67×1.24×10^-8 = 2.07×10^-8 s (allow 2.06×10^-8 to 2.07×10^-8 s; 2.067×10^-8 s if unrounded)
(c)(ii) [2] Use of s = vt with v = 0.80×3.00×10^8 m s^-1 and the laboratory time from (c)(i) (ECF) | s = 0.80×3.00×10^8×2.07×10^-8 = 4.97 m (allow 4.96 m if unrounded 2.067×10^-8 s is used; allow 4.9 to 5.0 m; ECF from (c)(i))
(d) [5] Recognises that in the kaon frame the time before decay is the proper time, t0 = 1.24×10^-8 s, and that the beam line distance is length contracted (OWTTE) | Use of length contraction L = L0/γ, where L0 = 4.96 m (the lab-frame distance, i.e. the proper length of the beam line) and γ = 1.67 (ECF from (c)). Do not allow the contracted length to be labelled as L0 | L = 4.96/1.67 = 2.98 m (allow 2.97 to 2.98 m; ECF from (c)(ii)) | v = d/t = 2.98/1.24×10^-8 = 2.4×10^8 m s^-1 (2.40×10^8 m s^-1; ECF) | v = 2.4×10^8/3.0×10^8 = 0.80c, which is the same as the kaon speed in the laboratory frame (ECF). Allow the equivalent route using lab length 4.96 m and lab time 2.07×10^-8 s to give 2.4×10^8 m s^-1 = 0.80c
```
changed: particle pion -> kaon; proper lifetime 2.55×10^-8 s -> 1.24×10^-8 s; speed 0.98c -> 0.80c (1.19 is not a possible fraction of c); γ 5 -> 1.67; lab time 1.28×10^-7 s -> 2.07×10^-8 s; distance 37.6 m -> 4.96 m; contracted length 7.52 m -> 2.98 m; speed of tube 0.98c -> 0.80c; beam line made of evacuated tube
notes: check: the solver also lost marks on part (d), (c)(i), (c)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: the mark scheme was corrected after review ((d) 2.98/1.24×10^-8 = 2.4×10^8 m/s is correct only to 2 s.f.; the value is 2.40×10^8, which is fine. No error.); check: the mark scheme was corrected after review (In (d), the 'v = d/t = 2.98/1.24×10^-8' gives 2.40×10^8 m s^-1, which is correct. In (c)(ii), 4.96 m is slightly...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The values are consistent: unrounded γ=1.667 gives s=4.96 m (4.97 m with rounded 2.07×10^-8 s, and both are allowed in (c)(ii)), and...)
**Variant 2: OK** (solver: uncertain, blind score 0/13, cosmic-ray muons crossing the atmosphere)
**Rewritten**
```
This question is about the relativistic motion of unstable particles called muons.

Muons are created high in the Earth's atmosphere when cosmic rays collide with air molecules. The muons are unstable and last on average 2.20×10^{-6} s, measured in their own frame of reference, before decaying. They move vertically downwards towards the ground with a speed of 0.96c as measured in the Earth frame of reference.
(a) [0] One of the two postulates of Einstein's theory of Special Relativity can be stated as: all inertial observers will measure the same value for the free space velocity of light.
(a)(i) [1] Explain what is meant by the term inertial observer.
(a)(ii) [1] State the other postulate of Special Relativity.
(b) [1] The lifetime of 2.20×10^{-6} s of the muons is a proper time. Explain what is meant by the term proper time in this context.
(c) [0] Determine, as measured in the Earth frame of reference,
(c)(i) [3] the average time that the muons last before decaying.
(c)(ii) [2] the average distance the muons travel through the atmosphere before decaying.
(d) [5] From the muons' point of view they are stationary and it is the atmosphere that is moving past them. Confirm by calculation, using appropriate values of distance and time, that the speed of the atmosphere relative to the muons is the same as the speed of the muons relative to the Earth reference frame.
-- mark scheme --
(a) [0] 
(a)(i) [1] an observer at rest or moving with constant velocity OR an observer who is not accelerating. Allow just 'constant velocity'.
(a)(ii) [1] the laws of physics are the same for all inertial observers OWTTE
(b) [1] the time interval between creation and decay as measured in the muon's own (rest) frame of reference OWTTE
(c) [0] 
(c)(i) [3] use of γ = 1/sqrt(1 - v^{2}/c^{2}) | γ = 3.57 | t = γt_{0} = 3.57×2.20×10^{-6} = 7.86×10^{-6} s
(c)(ii) [2] s = vt = 0.96×3×10^{8}×7.86×10^{-6} | s = 2.26×10^{3} m. Allow 2.2×10^{3} to 2.3×10^{3} m.
(d) [5] Identifies the Earth-frame distance travelled by the muons (2.26×10^3 m from (c)(ii)) as the proper length L0 of the atmosphere, because it is at rest in the Earth frame. In the muon frame this length is contracted. Allow other valid choices of length and time that are used consistently. | Use of length contraction L = L0/γ with L0 = 2.26×10^3 m and γ = 3.57 (do not allow L0 = L/γ). ECF from (c). | L = 2.26×10^3/3.57 = 634 m (633.6 m; allow 630 to 640 m). | Uses the muons' proper lifetime t0 = 2.20×10^-6 s (the time in the muon frame) with the contracted length: v = L/t0 = 634/2.20×10^-6. | v = 2.88×10^8 m s^-1 (≈ 2.9×10^8 m s^-1), which is 0.96c, the same as the muons' speed relative to the Earth. A final statement of agreement is needed.
```
changed: particle pion -> muon; proper lifetime 2.55×10^-8 s -> 2.20×10^-6 s; speed 0.98c -> 0.96c (1.37 is not a possible fraction of c); γ 5 -> 3.57; Earth-frame time 1.28×10^-7 s -> 7.86×10^-6 s; distance 37.6 m -> 2.26×10^3 m; contracted length 7.52 m -> 634 m; relative speed 0.98c -> 0.96c; tube -> atmosphere
notes: check: the solver also lost marks on part (d), (c)(i), (c)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: the mark scheme was corrected after review ((c)(ii) 0.96×3×10^8×7.86×10^-6 = 2.26×10^3 m is correct, but (d) 634/2.20×10^-6 = 2.88×10^8 is correct too; no error.); check: the mark scheme was corrected after review (γ for v = 0.96c is 1/sqrt(1-0.9216) = 3.571, so that is fine; but (c)(ii) s = 0.96×3×10^8×7.86×10^-6 = 2.26×10^3 m is...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (Recomputing gives γ = 3.571, t = 7.86×10^-6 s, s ≈ 2.26×10^3 m, L = 2263/3.571 ≈ 634 m and v = 634/2.20×10^-6 ≈ 2.88×10^8 m/s = 0.96c, so...)

### both p2-3273 (applicable: True, control right: False, 6 calls, $0.055)
**Original**
```
This question is about metabolic rate.
(a) [2] Distinguish between metabolic rate and basal metabolic rate.
(b) [3] Whilst asleep, Esmeralda breathes in oxygen at the rate 4.0×10^-6 m^3 s^-1. Whilst running, her metabolic rate is 620 W and her rate of oxygen intake is 3.1×10^-5 m^3 s^-1. Assuming that the power generated by the body is proportional to the rate of oxygen intake, determine Esmeralda's basic metabolic rate and the extra power she needs for running.
-- mark scheme --
(a) [2] metabolic rate is the total rate at which the body uses/produces energy / OWTTE | bmr is the rate of energy consumption needed by the body when inactive/to maintain operation of basic functions e.g. breathing / OWTTE
(b) [3] oxygen consumption per W = 5.0×10^-8 | therefore bmr = 4.0×10^-6 / 5.0×10^-8 = 80 W | energy required for running = (620 - 80) = 540 W
```
**Variant 1: OK** (solver: uncertain, blind score 0/5, Sled dog pulling a sled)
**Rewritten**
```
This question is about metabolic rate in a dog.
(a) [2] Distinguish between metabolic rate and basal metabolic rate.
(b) [3] While asleep, a husky called Bruno takes in oxygen at the rate 6.0×10^{-6} m^{3} s^{-1}. While pulling a sled, his metabolic rate is 799 W and his rate of oxygen intake is 4.7×10^{-5} m^{3} s^{-1}. Assume that the power generated by the body is proportional to the rate of oxygen intake. Determine Bruno's basal metabolic rate and the extra power he needs for pulling the sled.
-- mark scheme --
(a) [2] Metabolic rate is the total rate at which the body uses/produces energy OWTTE | Basal metabolic rate is the rate of energy consumption needed by the body when at rest/inactive, to maintain basic functions e.g. breathing OWTTE
(b) [3] Oxygen intake per watt = 4.7×10^{-5} / 799 = 5.9×10^{-8} m^{3} J^{-1} (or use of proportionality) | Basal metabolic rate = 6.0×10^{-6} × 799 / 4.7×10^{-5} = 102 W | Extra power = 799 - 102 = 697 W (ECF from the basal metabolic rate)
```
changed: sleeping oxygen intake 4.0×10^-6 -> 6.0×10^-6 m^3 s^-1; running oxygen intake 3.1×10^-5 -> 4.7×10^-5 m^3 s^-1; metabolic rate while active 620 W -> 799 W; Esmeralda running -> husky pulling a sled; answers: BMR 80 W -> 102 W; extra power 540 W -> 697 W
notes: check: the solver raised a concern: Sleeping is taken as equal to basal metabolic rate, which is an approximation since BMR is defined for a resting, awake, fasting state; otherwise the question is consistent.; check: the solver also lost marks on part (b) of the ORIGINAL, so this is not held against the variant: please check that part; check: The oxygen rate per watt is not a round number here, so rounding gives a slightly different answer depending on the route (102 W vs about 101.7 W). The scheme's 102 W is fine.
**Variant 2: OK** (solver: uncertain, blind score 0/5, Racing cyclist)
**Rewritten**
```
This question is about metabolic rate in a cyclist.
(a) [2] Explain the difference between metabolic rate and basal metabolic rate.
(b) [3] While resting in a chair, a cyclist called Tomas takes in oxygen at the rate 5.0×10^{-6} m^{3} s^{-1}. During a race, his metabolic rate is 872 W and his rate of oxygen intake is 4.36×10^{-5} m^{3} s^{-1}. Assume that the power generated by the body is proportional to the rate of oxygen intake. Calculate Tomas's basal metabolic rate and the extra power he needs for racing.
-- mark scheme --
(a) [2] Metabolic rate is the total rate at which the body uses/produces energy OWTTE | Basal metabolic rate is the rate of energy consumption needed by the body when at rest/inactive, to maintain basic functions e.g. breathing OWTTE
(b) [3] Oxygen intake per watt = 4.36×10^{-5} / 872 = 5.0×10^{-8} m^{3} J^{-1} (or use of proportionality) | Basal metabolic rate = 5.0×10^{-6} / 5.0×10^{-8} = 100 W | Extra power = 872 - 100 = 772 W (ECF from the basal metabolic rate)
```
changed: resting oxygen intake 4.0×10^-6 -> 5.0×10^-6 m^3 s^-1; active oxygen intake 3.1×10^-5 -> 4.36×10^-5 m^3 s^-1; metabolic rate while active 620 W -> 872 W; Esmeralda running -> cyclist racing; answers: BMR 80 W -> 100 W; extra power 540 W -> 772 W
notes: check: the solver also lost marks on part (b) of the ORIGINAL, so this is not held against the variant: please check that part; check: skills or steps differ from the original (Command words changed from 'Distinguish between' to 'Explain the difference between' in (a) and from 'determine' to 'calculate' in (b). The...)
