# Structured questions: rewriting pilot (physics-p2, 15 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$1.36** (280,336 tokens in, 100,658 out, 95 calls) in 6.3 minutes.

## numbers

- Tried 8; the AI judged 7 applicable (not applicable: {'the original has no numbers to change': 1}).
- Variants written: 17; passed every check: **14**; blind solver agreed: 7; uncertain (it lost marks on the original): 7; questions where it did: 3.
- Questions with at least one good variant: 7 of 7. Variants corrected by a repair call after failing a check: 0.
- 71 calls (about US$0.127 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x every calculated answer is the same as the original's: the values did not change
  - 1 x part (d): the working '(7.2/(5/3))/(1.80×10^{-8})' is not a plain arithmetic expression

## context

- Tried 4; the AI judged 1 applicable (not applicable: {'The question tests recall of the structure and function of the human eye (rods, cones, acc': 1, 'The question tests recall of specific astronomical bodies (star, constellation, galaxy), s': 1, 'The setting (the expanding universe, the Hubble constant and its age) is the science being': 1}).
- Variants written: 2; passed every check: **2**; blind solver agreed: 2; uncertain (it lost marks on the original): 0; questions where it did: 0.
- Questions with at least one good variant: 1 of 1. Variants corrected by a repair call after failing a check: 0.
- 11 calls (about US$0.039 per question; with several workers the cost is split by calls).
- Why variants failed:

## both

- Tried 3; the AI judged 2 applicable (not applicable: {'the original has no numbers to change': 1}).
- Variants written: 4; passed every check: **4**; blind solver agreed: 2; uncertain (it lost marks on the original): 2; questions where it did: 1.
- Questions with at least one good variant: 2 of 2. Variants corrected by a repair call after failing a check: 2.
- 13 calls (about US$0.062 per question; with several workers the cost is split by calls).
- Why variants failed:

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | both | 2 | 2 | 4 | 4 | 100% |
| A | context | 1 | 1 | 2 | 2 | 100% |
| A | numbers | 7 | 7 | 17 | 14 | 82% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 2 | 1 | every calculated answer is the same as the original's: the values did not change |
| 1 | 1 | part (P): the working '_' is not a plain arithmetic expression |

## Questions that never got a good variant (0): none

## Judged not applicable by the AI

- 2 x the original has no numbers to change
- 1 x The question tests recall of the structure and function of the human eye (rods, cones, accommodation), so the 
- 1 x The question tests recall of specific astronomical bodies (star, constellation, galaxy), so the setting is the
- 1 x The setting (the expanding universe, the Hubble constant and its age) is the science being tested, so it canno

## Every question

### numbers p2-32 (applicable: True, control right: False, 10 calls, $0.182)
**Original**
```
(a) [2] Define internal energy.
(b) [0] 0.46 mole of an ideal monatomic gas is trapped in a cylinder. The gas has a volume of 21 m^3 and a pressure of 1.4 Pa.
(b)(i) [1] State how the internal energy of an ideal gas differs from that of a real gas.
(b)(ii) [2] Determine, in kelvin, the temperature of the gas in the cylinder.
(b)(iii) [1] The kinetic theory of ideal gases is one example of a scientific model. Identify one reason why scientists find such models useful.
-- mark scheme --
(a) [2] mention of atoms/molecules/particles | sum/total of kinetic energy and «mutual/intermolecular» potential energy. Do not allow "kinetic energy and potential energy" bald. Do not allow "sum of average ke and pe" unless clearly referring to total ensemble.
(b)(i) [1] «intermolecular» potential energy/PE of an ideal gas is zero/negligible
(b)(ii) [2] English script only: use of T = PV/nR or T = (1.4 × 21)/(0.46 × 8.31). Award mark for correct re-arrangement as shown here not for quotation of Data Booklet version. | 7.7 K. Award [2] for a bald correct answer in K. Award [2 max] if correct 7.7 K seen followed by –265°C and mark BOD. However, if only –265°C seen, award [1 max]. Do not penalise use of "°K". (Spanish script only version: T = PV/nR; T = (1.4 × 2.1×10^-6)/(0.46 × 8.31), uses correct unit conversion for volume; T = 7.7×10^-6 K. Award [2] for a bald correct answer in K. Allow an ECF from MP2 if unit not converted, ie candidate uses 21 m3 and obtains 7.7 K. Do not penalise use of "°K".)
(b)(iii) [1] models used to predict/hypothesize OR explain OR simulate OR simplify/approximate. Allow similar responses which have equivalent meanings. Response needs to identify one reason.
```
**Variant 1: OK** (solver: uncertain, blind score 6/6)
**Rewritten**
```
(a) [2] Define internal energy.
(b) [0] 0.56 mole of an ideal monatomic gas is trapped in a cylinder. The gas has a volume of 25 m^{3} and a pressure of 1.2 Pa.
(b)(i) [1] State how the internal energy of an ideal gas differs from that of a real gas.
(b)(ii) [2] Determine, in kelvin, the temperature of the gas in the cylinder.
(b)(iii) [1] The kinetic theory of ideal gases is one example of a scientific model. Identify one reason why scientists find such models useful.
-- mark scheme --
(a) [2] Mention of atoms/molecules/particles | Sum/total of kinetic energy and «mutual/intermolecular» potential energy. Do not allow "kinetic energy and potential energy" bald. Do not allow "sum of average KE and PE" unless clearly referring to the total ensemble.
(b) [0] 
(b)(i) [1] «Intermolecular» potential energy/PE of an ideal gas is zero/negligible
(b)(ii) [2] Use of T = PV/nR OR T = (1.2 × 25)/(0.56 × 8.31). Award the mark for correct re-arrangement as shown here, not for quotation of the Data Booklet version. | 6.4 K. Award [2] for a bald correct answer in K. Award [2 max] if correct 6.4 K is seen followed by –267 °C and mark BOD. However, if only –267 °C is seen, award [1 max]. Do not penalise use of "°K".
(b)(iii) [1] Models used to predict/hypothesize OR explain OR simulate OR simplify/approximate. Allow similar responses which have equivalent meanings. Response needs to identify one reason.
```
changed: amount of gas 0.46 mol -> 0.56 mol; volume 21 m^3 -> 25 m^3; pressure 1.4 Pa -> 1.2 Pa; answer 7.7 K -> 6.4 K (–267 °C)
![alternatives-p2-trial1-images/physics-p2-p2-32-numbers-1-q1.png](alternatives-p2-trial1-images/physics-p2-p2-32-numbers-1-q1.png)
![alternatives-p2-trial1-images/physics-p2-p2-32-numbers-1-ms1.png](alternatives-p2-trial1-images/physics-p2-p2-32-numbers-1-ms1.png)
**Variant 2: OK** (solver: uncertain, blind score 6/6)
**Rewritten**
```
(a) [2] Define internal energy.
(b) [0] 0.25 mole of an ideal monatomic gas is trapped in a cylinder. The gas has a volume of 33 m^{3} and a pressure of 1.7 Pa.
(b)(i) [1] State how the internal energy of an ideal gas differs from that of a real gas.
(b)(ii) [2] Determine, in kelvin, the temperature of the gas in the cylinder.
(b)(iii) [1] The kinetic theory of ideal gases is one example of a scientific model. Identify one reason why scientists find such models useful.
-- mark scheme --
(a) [2] Mention of atoms/molecules/particles | Sum/total of kinetic energy and «mutual/intermolecular» potential energy. Do not allow "kinetic energy and potential energy" bald. Do not allow "sum of average KE and PE" unless clearly referring to the total ensemble.
(b) [0] 
(b)(i) [1] «Intermolecular» potential energy/PE of an ideal gas is zero/negligible
(b)(ii) [2] Use of T = PV/nR OR T = (1.7 × 33)/(0.25 × 8.31) OR 56.1/2.0775. Award the mark for the correct re-arrangement as shown here, not for quotation of the Data Booklet version PV = nRT. | T = 27 K (27.0 K; allow 27 K for R = 8.3 or 8.31). Award [2] for a bald correct answer in K. Award [2 max] if correct 27 K is seen followed by –246 °C (27 – 273) and mark BOD. If only –246 °C is seen, award [1 max]. Do not penalise use of "°K".
(b)(iii) [1] Models used to predict/hypothesize OR explain OR simulate OR simplify/approximate. Allow similar responses which have equivalent meanings. Response needs to identify one reason.
```
changed: amount of gas 0.46 mol -> 0.25 mol; volume 21 m^3 -> 33 m^3; pressure 1.4 Pa -> 1.7 Pa; answer 7.7 K -> 27 K (–246 °C)
notes: check: the mark scheme was corrected after review ((b)(ii) The answer 27 K is rounded too coarsely. 1.7 × 33 = 56.1 and 0.25 × 8.31 = 2.0775, so T = 27.0 K, which rounds...); check: the mark scheme was corrected after review (PV = 1.7 × 33 = 56.1 and nR = 0.25 × 8.31 = 2.0775, giving T = 27.0 K, which is correct. The conversion 27 − 273 = −246...)
![alternatives-p2-trial1-images/physics-p2-p2-32-numbers-2-q1.png](alternatives-p2-trial1-images/physics-p2-p2-32-numbers-2-q1.png)
![alternatives-p2-trial1-images/physics-p2-p2-32-numbers-2-ms1.png](alternatives-p2-trial1-images/physics-p2-p2-32-numbers-2-ms1.png)

### numbers p2-753 (applicable: True, control right: True, 6 calls, $0.158)
**Original**
```
This question is about internal energy.
(a) [3] Distinguish between thermal energy (heat) and temperature.
(b)(i) [2] Mathilde raises the temperature of water in a electric kettle to boiling point. Once the water is boiling steadily, she measures the change in the mass of the kettle and its contents over a period of time.

The following data are available.

Initial mass of kettle and water = 1.880 kg
Final mass of kettle and water = 1.580 kg
Time between mass measurements = 300 s
Power dissipation in the kettle = 2.5 kW

Determine the specific latent heat of vaporization of water.
(b)(ii) [2] Outline why your answer to (b)(i) is an overestimate of the specific latent heat of vaporization of water.
-- mark scheme --
(a) [3] heat/thermal energy is the sum of PE and KE in a body / heat/thermal energy is flow/transfer of energy | temperature is measure of average KE of particles / indicates direction of heat flow | temperature is measured in K and thermal energy measured in J (both needed)
(b)(i) [2] mass lost in 300 s = (1.880 - 1.580) = 0.3 (kg) (energy supplied = 750 kJ) (do not award credit for this line) | L = 2.5 MJ kg^-1 (unit must appear correctly here). Award [2] for a bald correct answer.
(b)(ii) [2] energy will be transferred to surroundings (accept energy is lost by/from kettle to surroundings) | so calculated energy to water is too large / change in mass too large (hence overestimate). Award [0] for a bald correct answer. Treat references to energy gained by kettle as neutral; the kettle is at a constant temperature.
```
**Variant 1: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
This question is about internal energy.
(a) [3] Distinguish between thermal energy (heat) and temperature.
(b)(i) [2] Mathilde raises the temperature of water in an electric kettle to boiling point. Once the water is boiling steadily, she measures the change in the mass of the kettle and its contents over a period of time.

The following data are available.

Initial mass of kettle and water = 2.220 kg
Final mass of kettle and water = 1.990 kg
Time between mass measurements = 148 s
Power dissipation in the kettle = 4.0 kW

Determine the specific latent heat of vaporization of water.
(b)(ii) [2] Outline why your answer to (b)(i) is an overestimate of the specific latent heat of vaporization of water.
-- mark scheme --
(a) [3] Thermal energy (heat) is the energy transferred/flowing from a hot body to a cold body OR thermal energy is the total/sum of the kinetic and potential energy of the particles in a body. | Temperature is a measure of the average (random) kinetic energy of the particles OR temperature determines the direction of thermal energy flow. | Thermal energy is measured in J and temperature is measured in K (or °C) (both needed) OR thermal energy depends on the amount of substance/mass but temperature does not.
(b)(i) [2] Mass lost = 2.220 - 1.990 = 0.23 kg and energy supplied = 4000 × 148 = 5.9 × 10^{5} J (do not award credit for this line alone); L = Pt/m. | L = 2.6 × 10^{6} J kg^{-1} (2.57 × 10^{6} J kg^{-1}) (unit must appear correctly here). Award [2] for a bald correct answer.
(b)(ii) [2] Some of the energy is transferred to the surroundings (allow energy lost from the kettle to the surroundings) OR not all the energy supplied is used to vaporize the water. | So the energy used to calculate L is too large / the energy that vaporized the water is smaller than the energy supplied, hence L is overestimated OWTTE. Award [0] for a bald correct answer. Treat references to energy gained by the kettle as neutral; the kettle is at a constant temperature.
```
changed: initial mass 1.880 kg -> 2.220 kg; final mass 1.580 kg -> 1.990 kg; time 300 s -> 148 s; power 2.5 kW -> 4.0 kW; answer recalculated: L = 2.6 × 10^6 J kg^-1
![alternatives-p2-trial1-images/physics-p2-p2-753-numbers-1-q1.png](alternatives-p2-trial1-images/physics-p2-p2-753-numbers-1-q1.png)
![alternatives-p2-trial1-images/physics-p2-p2-753-numbers-1-ms1.png](alternatives-p2-trial1-images/physics-p2-p2-753-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
This question is about internal energy.
(a) [3] Distinguish between thermal energy (heat) and temperature.
(b)(i) [2] Mathilde raises the temperature of water in an electric kettle to boiling point. Once the water is boiling steadily, she measures the change in the mass of the kettle and its contents over a period of time.

The following data are available.

Initial mass of kettle and water = 2.140 kg
Final mass of kettle and water = 1.750 kg
Time between mass measurements = 434 s
Power dissipation in the kettle = 2.1 kW

Determine the specific latent heat of vaporization of water.
(b)(ii) [2] Outline why your answer to (b)(i) is an overestimate of the specific latent heat of vaporization of water.
-- mark scheme --
(a) [3] Thermal energy (heat) is the energy transferred/flowing from a hot body to a cold body OR thermal energy is the total/sum of the kinetic and potential energy of the particles in a body. | Temperature is a measure of the average (random) kinetic energy of the particles OR temperature determines the direction of thermal energy flow. | Thermal energy is measured in J and temperature is measured in K (or °C) (both needed) OR thermal energy depends on the amount of substance/mass but temperature does not.
(b)(i) [2] Mass lost = 2.140 - 1.750 = 0.39 kg and energy supplied = 2100 × 434 = 9.1 × 10^{5} J (do not award credit for this line alone); L = Pt/m. | L = 2.3 × 10^{6} J kg^{-1} (2.34 × 10^{6} J kg^{-1}) (unit must appear correctly here). Award [2] for a bald correct answer.
(b)(ii) [2] Some of the energy is transferred to the surroundings (allow energy lost from the kettle to the surroundings) OR not all the energy supplied is used to vaporize the water. | So the energy used to calculate L is too large / the energy that vaporized the water is smaller than the energy supplied, hence L is overestimated OWTTE. Award [0] for a bald correct answer. Treat references to energy gained by the kettle as neutral; the kettle is at a constant temperature.
```
changed: initial mass 1.880 kg -> 2.140 kg; final mass 1.580 kg -> 1.750 kg; time 300 s -> 434 s; power 2.5 kW -> 2.1 kW; answer recalculated: L = 2.3 × 10^6 J kg^-1; suggested final mass 1.83 kg would exceed the initial mass, so 2.140 kg and 1.750 kg were chosen instead
![alternatives-p2-trial1-images/physics-p2-p2-753-numbers-2-q1.png](alternatives-p2-trial1-images/physics-p2-p2-753-numbers-2-q1.png)
![alternatives-p2-trial1-images/physics-p2-p2-753-numbers-2-ms1.png](alternatives-p2-trial1-images/physics-p2-p2-753-numbers-2-ms1.png)

### numbers p2-822 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
An electron and a positron have identical speeds but are travelling in opposite directions. Their collision results in the annihilation of both particles and the production of two photons of identical energy. The initial kinetic energy of the electron is 2.00 MeV.
(a) [1] Explain, in terms of a conservation law, why two photons need to be created.
(b) [3] Determine the speed of the incoming electron.
(c) [2] Calculate the energy and the momentum for each photon after the collision.
-- mark scheme --
(a) [1] as the total initial momentum is zero, it must be zero after the collision
(b) [3] 2 = (γ - 1) m0c^2 = (γ - 1) 0.511 | γ = 4.91 | v = 0.978c
(c) [2] «2 + 2 + 2×0.511 = 5.02 MeV» so each photon is 2.51 «MeV» | p = E/c = 2.51 «MeV c^-1»
```
Not applicable: the original has no numbers to change

### numbers p2-1389 (applicable: True, control right: True, 6 calls, $0.096)
**Original**
```
This question is about the wave nature of matter and quantum energy states.
(a) [2] Describe what is meant by the de Broglie hypothesis.
(b) [3] An electron is confined to one dimension in a "box" of length L. The de Broglie waves associated with the particle form standing waves in the box with wavelengths given by 2L/n where n is =1, 2, 3, etc.

Show that the energy levels E_n for the particle are given by E_n = n^2 h^2/(8mL^2) where h is Planck's constant.
(c) [0] The electron makes a transition from the energy state given by n=4 to n=2. The length L=1.3×10^-9 m. Calculate the
(c)(i) [2] energy of the photon emitted.
(c)(ii) [2] wavelength of the photon emitted.
-- mark scheme --
(a) [2] every particle has a wavelength associated with it / exhibits wave-like properties | given by λ = Planck constant / momentum of particle
(b) [3] λ = h/p = 2L/n | kinetic energy = p^2/2m | combined to get result
(c)(i) [2] ΔE = [16 − 4]h^2/(8 m_e L^2) | = 4.3×10^-19 J
(c)(ii) [2] λ = hc/E | = 4.6×10^-7 m
```
**Variant 1: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
This question is about the wave nature of matter and quantum energy states.
(a) [2] Describe what is meant by the de Broglie hypothesis.
(b) [3] An electron is confined to one dimension in a "box" of length L. The de Broglie waves associated with the particle form standing waves in the box with wavelengths given by 2L/n where n = 1, 2, 3, etc.

Show that the energy levels E_{n} for the particle are given by E_{n} = n^{2}h^{2}/(8mL^{2}) where h is the Planck constant.
(c) [0] The electron makes a transition from the energy state n = 5 to n = 2. The length L = 1.0 × 10^{-9} m. Calculate the
(c)(i) [2] energy of the photon emitted.
(c)(ii) [2] wavelength of the photon emitted.
-- mark scheme --
(a) [2] Every particle has a wavelength associated with it OR exhibits wave-like properties | Wavelength is given by λ = Planck constant / momentum of the particle (λ = h/p)
(b) [3] λ = h/p = 2L/n so p = nh/2L | Kinetic energy E = p^{2}/2m | Combining to get E_{n} = n^{2}h^{2}/(8mL^{2})
(c) [0] 
(c)(i) [2] ΔE = (25 − 4)h^{2}/(8m_{e}L^{2}) | = 1.3 × 10^{-18} J (1.27 × 10^{-18} J)
(c)(ii) [2] λ = hc/E | = 1.6 × 10^{-7} m (1.57 × 10^{-7} m) ECF from (c)(i)
```
changed: L 1.3 × 10^-9 m -> 1.0 × 10^-9 m; initial state n = 4 -> n = 5; answers now 1.27 × 10^-18 J and 1.57 × 10^-7 m; the 8 in the formula is a fixed part of the energy-level expression and cannot change
![alternatives-p2-trial1-images/physics-p2-p2-1389-numbers-1-q1.png](alternatives-p2-trial1-images/physics-p2-p2-1389-numbers-1-q1.png)
![alternatives-p2-trial1-images/physics-p2-p2-1389-numbers-1-ms1.png](alternatives-p2-trial1-images/physics-p2-p2-1389-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
This question is about the wave nature of matter and quantum energy states.
(a) [2] Describe what is meant by the de Broglie hypothesis.
(b) [3] An electron is confined to one dimension in a "box" of length L. The de Broglie waves associated with the particle form standing waves in the box with wavelengths given by 2L/n where n = 1, 2, 3, etc.

Show that the energy levels E_{n} for the particle are given by E_{n} = n^{2}h^{2}/(8mL^{2}) where h is the Planck constant.
(c) [0] The electron makes a transition from the energy state n = 6 to n = 2. The length L = 1.8 × 10^{-9} m. Calculate the
(c)(i) [2] energy of the photon emitted.
(c)(ii) [2] wavelength of the photon emitted.
-- mark scheme --
(a) [2] Every particle has a wavelength associated with it OR exhibits wave-like properties | Wavelength is given by λ = Planck constant / momentum of the particle (λ = h/p)
(b) [3] λ = h/p = 2L/n so p = nh/2L | Kinetic energy E = p^{2}/2m | Combining to get E_{n} = n^{2}h^{2}/(8mL^{2})
(c) [0] 
(c)(i) [2] ΔE = (36 − 4)h^{2}/(8m_{e}L^{2}) | = 6.0 × 10^{-19} J (5.96 × 10^{-19} J)
(c)(ii) [2] λ = hc/E | = 3.3 × 10^{-7} m (3.34 × 10^{-7} m) ECF from (c)(i)
```
changed: L 1.3 × 10^-9 m -> 1.8 × 10^-9 m; initial state n = 4 -> n = 6; answers now 5.96 × 10^-19 J and 3.34 × 10^-7 m; the 8 in the formula is a fixed part of the energy-level expression and cannot change
![alternatives-p2-trial1-images/physics-p2-p2-1389-numbers-2-q1.png](alternatives-p2-trial1-images/physics-p2-p2-1389-numbers-2-q1.png)
![alternatives-p2-trial1-images/physics-p2-p2-1389-numbers-2-ms1.png](alternatives-p2-trial1-images/physics-p2-p2-1389-numbers-2-ms1.png)

### numbers p2-1719 (applicable: True, control right: False, 8 calls, $0.328)
**Original**
```
This question is about some of the properties of the star Aldebaran and also about galactic distances.
(a) [0] Aldebaran is a red giant star in the constellation of Taurus.
(a)(i) [3] Describe the differences between a constellation and a stellar cluster.
(a)(ii) [1] Define the luminosity of a star.
(a)(iii) [3] The apparent brightness of Aldebaran is 3.3×10^-8 W m^-2 and the luminosity of the Sun is 3.9×10^26 W. The luminosity of Aldebaran is 370 times that of the Sun. Show that Aldebaran is at a distance of 19 pc from Earth. (1 pc = 3.1×10^16 m)
(b) [0] The apparent magnitude of Aldebaran is 0.75.
(b)(i) [1] State what is meant by the apparent magnitude of a star.
(b)(ii) [2] Use the answer to (a)(iii) to determine the absolute magnitude of Aldebaran.
(c) [0] Betelgeuse in the constellation of Orion is a red supergiant star.
(c)(i) [2] Compare the fate of Aldebaran to that of Betelgeuse.
(c)(ii) [3] Outline, with reference to the Chandrasekhar limit, the circumstances under which the final state of Betelgeuse could be the same as the final state of Aldebaran.
(d) [5] Distances to galaxies may be determined by using Cepheid variable stars.

By considering the nature and properties of Cepheid variable stars, explain how such stars are used to determine galactic distances.
-- mark scheme --
(a)(i) [3] a constellation is a collection of stars that form a (recognizable) pattern (as viewed from Earth) | the distances between the stars may be very large | a stellar cluster is a group of stars held together by (mutual) gravitational attraction/gravity/are physically relatively close | there can be many thousands of stars in the cluster | all stars in the cluster were created about the same time (3 max)
(a)(ii) [1] the (total) power radiated/emitted/produced (by the star)
(a)(iii) [3] luminosity of Aldebaran = 370×3.9×10^26 = 1.44×10^29 (W) | d = sqrt(1.44×10^29 / (4π×3.3×10^-8)) = 5.9×10^17 | = 5.9×10^17 / 3.1×10^16 = 19 pc
(b)(i) [1] a measure of how bright a star appears / a (logarithmic) measure of apparent brightness
(b)(ii) [2] expressing d in pc | M = -0.64
(c)(i) [2] Aldebaran: it forms a planetary nebula which then becomes a white dwarf | Betelgeuse: it forms a supernova which then becomes a neutron star/black hole/pulsar. To award [2] both phases are required in both responses. Award [1 max] if intermediate stages (planetary nebula, supernova) are omitted.
(c)(ii) [3] reference to 1.4 solar mass (Chandrasekhar limit for white dwarfs) | if Betelgeuse blows away sufficient mass (in the supernova stage) | and is left with a core mass below the Chandrasekhar limit; the core can form a white dwarf
(d) [5] the (outer layers of the star) undergo a (periodic) expansion and contraction | which produces a (periodic) variation in its luminosity/apparent brightness | the (average) luminosity depends on the period of variation | by measuring the period, the luminosity can be found | by then measuring its apparent brightness, its distance from Earth can be found
```
**Variant 1: OK** (solver: uncertain, blind score 0/20)
**Rewritten**
```
This question is about some of the properties of the star Aldebaran and also about galactic distances.
(a) [0] Aldebaran is a red giant star in the constellation of Taurus.
(a)(i) [3] Describe the differences between a constellation and a stellar cluster.
(a)(ii) [1] Define the luminosity of a star.
(a)(iii) [3] The apparent brightness of Aldebaran is 9.4×10^-8 W m^-2 and a reference star has a luminosity of 2.7×10^26 W. The luminosity of Aldebaran is 512 times that of the reference star. Show that Aldebaran is at a distance of 11 pc from Earth. (1 pc = 3.1×10^16 m)
(b) [0] The apparent magnitude of Aldebaran is 1.12.
(b)(i) [1] State what is meant by the apparent magnitude of a star.
(b)(ii) [2] Use the answer to (a)(iii) to determine the absolute magnitude of Aldebaran.
(c) [0] Betelgeuse in the constellation of Orion is a red supergiant star.
(c)(i) [2] Compare the fate of Aldebaran to that of Betelgeuse.
(c)(ii) [3] Outline, with reference to the Chandrasekhar limit, the circumstances under which the final state of Betelgeuse could be the same as the final state of Aldebaran.
(d) [5] Distances to galaxies may be determined by using Cepheid variable stars.

By considering the nature and properties of Cepheid variable stars, explain how such stars are used to determine galactic distances.
-- mark scheme --
(a) [0] 
(a)(i) [3] A constellation is a collection of stars that form a (recognizable) pattern (as viewed from Earth). | The distances between the stars in a constellation may be very large. | A stellar cluster is a group of stars held together by (mutual) gravitational attraction / are physically relatively close / there can be many thousands of stars in the cluster / all stars in the cluster were created at about the same time. (3 max)
(a)(ii) [1] The (total) power radiated / emitted / produced (by the star).
(a)(iii) [3] Luminosity of Aldebaran = 512 × 2.7×10^26 = 1.38×10^29 (W). | d = sqrt(1.38×10^29 / (4π × 9.4×10^-8)) = 3.4×10^17 (m). | d = 3.4×10^17 / 3.1×10^16 = 11 pc (accept 11.0 pc).
(b) [0] 
(b)(i) [1] A measure of how bright a star appears / a (logarithmic) measure of apparent brightness.
(b)(ii) [2] Expressing d in pc and using M = m - 5 log(d/10), i.e. 1.12 - 5 log(11/10). | M = 0.91 (accept 0.90 to 0.92).
(c) [0] 
(c)(i) [2] Aldebaran: it forms a planetary nebula which then becomes a white dwarf. | Betelgeuse: it forms a supernova which then becomes a neutron star / black hole / pulsar. Both phases are required in both responses for [2]; award [1 max] if intermediate stages (planetary nebula, supernova) are omitted.
(c)(ii) [3] Reference to 1.4 solar masses (Chandrasekhar limit for white dwarfs). | If Betelgeuse blows away sufficient mass (in the supernova stage) | and is left with a core mass below the Chandrasekhar limit; the core can form a white dwarf.
(d) [5] The (outer layers of the) star undergo a (periodic) expansion and contraction. | This produces a (periodic) variation in its luminosity / apparent brightness. | The (average) luminosity depends on the period of variation. | By measuring the period, the luminosity can be found. | By then measuring its apparent brightness, its distance from Earth can be found (using b = L / 4πd^2).
```
changed: apparent brightness 3.3×10^-8 -> 9.4×10^-8 W m^-2; reference luminosity 3.9×10^26 -> 2.7×10^26 W (Sun replaced by a reference star); luminosity factor 370 -> 512; distance 19 pc -> 11 pc; apparent magnitude 0.75 -> 1.12; absolute magnitude -0.64 -> 0.91; 1 pc = 3.1×10^16 m kept as a unit conversion
notes: check: the solver also lost marks on part (a)(iii), (b)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: Only the numbers change, and the Sun's luminosity becomes a 'reference star'. The original's 'Show that' result of 19 pc becomes 11 pc.
**Variant 2: OK** (solver: uncertain, blind score 0/20)
**Rewritten**
```
This question is about some of the properties of the star Aldebaran and also about galactic distances.
(a) [0] Aldebaran is a red giant star in the constellation of Taurus.
(a)(i) [3] Describe the differences between a constellation and a stellar cluster.
(a)(ii) [1] Define the luminosity of a star.
(a)(iii) [3] The apparent brightness of Aldebaran is 1.5×10^-8 W m^-2 and a reference star has a luminosity of 1.9×10^26 W. The luminosity of Aldebaran is 554 times that of the reference star. Show that Aldebaran is at a distance of 24 pc from Earth. (1 pc = 3.1×10^16 m)
(b) [0] The apparent magnitude of Aldebaran is 1.06.
(b)(i) [1] State what is meant by the apparent magnitude of a star.
(b)(ii) [2] Use the answer to (a)(iii) to determine the absolute magnitude of Aldebaran.
(c) [0] Betelgeuse in the constellation of Orion is a red supergiant star.
(c)(i) [2] Compare the fate of Aldebaran to that of Betelgeuse.
(c)(ii) [3] Outline, with reference to the Chandrasekhar limit, the circumstances under which the final state of Betelgeuse could be the same as the final state of Aldebaran.
(d) [5] Distances to galaxies may be determined by using Cepheid variable stars.

By considering the nature and properties of Cepheid variable stars, explain how such stars are used to determine galactic distances.
-- mark scheme --
(a) [0] 
(a)(i) [3] A constellation is a collection of stars that form a (recognizable) pattern (as viewed from Earth). | The distances between the stars in a constellation may be very large. | A stellar cluster is a group of stars held together by (mutual) gravitational attraction / are physically relatively close / there can be many thousands of stars in the cluster / all stars in the cluster were created at about the same time. (3 max)
(a)(ii) [1] The (total) power radiated / emitted / produced (by the star).
(a)(iii) [3] Luminosity of Aldebaran = 554 × 1.9×10^26 = 1.05×10^29 (W). | d = sqrt(1.05×10^29 / (4π × 1.5×10^-8)) = 7.5×10^17 (m). | d = 7.5×10^17 / 3.1×10^16 = 24 pc (accept 24.1 pc).
(b) [0] 
(b)(i) [1] A measure of how bright a star appears / a (logarithmic) measure of apparent brightness.
(b)(ii) [2] Expressing d in pc and using M = m - 5 log(d/10), i.e. 1.06 - 5 log(24/10). | M = -0.85 (accept -0.84 to -0.86).
(c) [0] 
(c)(i) [2] Aldebaran: it forms a planetary nebula which then becomes a white dwarf. | Betelgeuse: it forms a supernova which then becomes a neutron star / black hole / pulsar. Both phases are required in both responses for [2]; award [1 max] if intermediate stages (planetary nebula, supernova) are omitted.
(c)(ii) [3] Reference to 1.4 solar masses (Chandrasekhar limit for white dwarfs). | If Betelgeuse blows away sufficient mass (in the supernova stage) | and is left with a core mass below the Chandrasekhar limit; the core can form a white dwarf.
(d) [5] The (outer layers of the) star undergo a (periodic) expansion and contraction. | This produces a (periodic) variation in its luminosity / apparent brightness. | The (average) luminosity depends on the period of variation. | By measuring the period, the luminosity can be found. | By then measuring its apparent brightness, its distance from Earth can be found (using b = L / 4πd^2).
```
changed: apparent brightness 3.3×10^-8 -> 1.5×10^-8 W m^-2; reference luminosity 3.9×10^26 -> 1.9×10^26 W (Sun replaced by a reference star); luminosity factor 370 -> 554; distance 19 pc -> 24 pc; apparent magnitude 0.75 -> 1.06; absolute magnitude -0.64 -> -0.85; 1 pc = 3.1×10^16 m kept as a unit conversion
notes: check: the solver also lost marks on part (a)(iii), (b)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: Only the numbers change, and the Sun's luminosity becomes a 'reference star'. The original's 'Show that' result of 19 pc becomes 24 pc.; check: the mark scheme was corrected after review ((a)(iii): 554 × 1.9×10^26 = 1.05×10^29 W is correct, but d = sqrt(1.05×10^29/(4π×1.5×10^-8)) = 2.4×10^17 m, not...)

### numbers p2-2501 (applicable: True, control right: False, 20 calls, $0.611)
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
**Variant 1: FAILED: part (d): the working '(7.2/(5/3))/(1.80×10^{-8})' is not a plain arithmetic expression** (solver: uncertain, blind score 0/13)
**Rewritten**
```
This question is about the relativistic motion of particles called pions.
(a) [0] One of the two postulates of Einstein's theory of Special Relativity can be stated as all inertial observers will measure the same value for the free space velocity of light.
(a)(i) [1] Explain what is meant by the term inertial observer.
(a)(ii) [1] State the other postulate of Special Relativity.
(b) [1] The accelerator at the Brookhaven National Laboratory produces a beam of pions. The pions are unstable and last on average 1.80×10^{-8} s before decaying. This time is a proper time. Explain what is meant by the term proper time in this context.
(c) [0] After pions are produced they travel along a tube with a speed of 0.80c as measured in the laboratory frame of reference.

Determine, as measured in the laboratory frame of reference,
(c)(i) [3] the average time that the pions last before decaying.
(c)(ii) [2] the average distance the pions travel along the tube before decaying.
(d) [5] From the pions' point of view they are stationary and it is the tube that is moving past them. Confirm by calculation, using appropriate values of distance and time, that the speed of the tube relative to the pions is the same as the speed of the pions relative to the laboratory reference frame.
-- mark scheme --
(a) [0] 
(a)(i) [1] an observer at rest or moving with constant velocity. Allow just constant velocity
(a)(ii) [1] the laws of physics are the same for all inertial observers
(b) [1] the time as measured in the pion's reference frame OWTTE
(c) [0] 
(c)(i) [3] calculation of γ = 1/sqrt(1 - 0.80^2) = 1.67 | use of t = γt_{0} = 1.67 × 1.80×10^{-8} | t = 3.00×10^{-8} s
(c)(ii) [2] use of s = vt = 0.80 × 3.00×10^{8} × 3.00×10^{-8}. ECF from (c)(i) | s = 7.2 m
(d) [5] the length of tube that passes a pion before it decays is the contracted length L = L_0/γ, where L_0 is the proper length (the length in the lab frame, in which the tube is at rest). Taking L_0 as the distance travelled in the lab (7.2 m) is an appropriate choice; other lengths are allowed | L = 7.2/1.67 = 4.3 m (4.32 m). Allow ECF from (c)(ii) | the time in the pion frame is the proper time, 1.80×10^{-8} s | v = d/t = 4.32/1.80×10^{-8} = 2.4×10^{8} m s^{-1} | = 0.80c, the same as the speed of the pions in the laboratory frame
```
changed: proper lifetime 2.55×10^-8 s -> 1.80×10^-8 s; speed 0.98c -> 0.80c (suggested 1.19c is greater than c and not possible); all answers recalculated: γ 1.67, t 3.00×10^-8 s, s 7.2 m, L0 4.32 m, v 2.4×10^8 m/s = 0.80c
notes: check: the solver also lost marks on part (c)(i), (c)(ii), (d) of the ORIGINAL, so this is not held against the variant: please check that part; check: judged easier than the original (Using v = 0.80c gives γ = 5/3 exactly, so the numbers are easier to handle than the original's γ = 5 at 0.98c, which needs more careful...); check: the mark scheme was corrected after review ((d) L_0 = 7.2/1.67 = 4.32 m is correct only for the rounded γ. The exact value is 7.2/(5/3) = 4.32 m, so this is fine....)
**Variant 2: OK** (solver: uncertain, blind score 0/13)
**Rewritten**
```
This question is about the relativistic motion of particles called pions.
(a) [0] One of the two postulates of Einstein's theory of Special Relativity can be stated as all inertial observers will measure the same value for the free space velocity of light.
(a)(i) [1] Explain what is meant by the term inertial observer.
(a)(ii) [1] State the other postulate of Special Relativity.
(b) [1] The accelerator at the Brookhaven National Laboratory produces a beam of pions. The pions are unstable and last on average 2.80×10^{-8} s before decaying. This time is a proper time. Explain what is meant by the term proper time in this context.
(c) [0] After pions are produced they travel along a tube with a speed of 0.60c as measured in the laboratory frame of reference.

Determine, as measured in the laboratory frame of reference,
(c)(i) [3] the average time that the pions last before decaying.
(c)(ii) [2] the average distance the pions travel along the tube before decaying.
(d) [5] From the pions' point of view they are stationary and it is the tube that is moving past them. Confirm by calculation, using appropriate values of distance and time, that the speed of the tube relative to the pions is the same as the speed of the pions relative to the laboratory reference frame.
-- mark scheme --
(a) [0] 
(a)(i) [1] an observer at rest or moving with constant velocity. Allow just constant velocity
(a)(ii) [1] the laws of physics are the same for all inertial observers
(b) [1] the time as measured in the pion's reference frame OWTTE
(c) [0] 
(c)(i) [3] calculation of γ = 1/sqrt(1 - 0.60^2) = 1.25 | use of t = γt_{0} = 1.25 × 2.80×10^{-8} | t = 3.50×10^{-8} s
(c)(ii) [2] use of s = vt = 0.60 × 3.00×10^{8} × 3.50×10^{-8}. ECF from (c)(i) | s = 6.3 m
(d) [5] length of tube that passes a pion before it decays is the contracted length L_{0} = L/γ (the tube length equal to the distance travelled in the laboratory is an appropriate choice; other lengths are allowed) | L_{0} = 6.3/1.25 = 5.04 m | time in the pion frame is the proper time 2.80×10^{-8} s | v = d/t = 5.04/2.80×10^{-8} = 1.8×10^{8} m s^{-1} | = 0.60c, the same as the speed of the pions in the laboratory frame
```
changed: proper lifetime 2.55×10^-8 s -> 2.80×10^-8 s; speed 0.98c -> 0.60c (suggested 1.37c is greater than c and not possible); all answers recalculated: γ 1.25, t 3.50×10^-8 s, s 6.3 m, L0 5.04 m, v 1.8×10^8 m/s = 0.60c
notes: check: the solver also lost marks on part (c)(i), (c)(ii), (d) of the ORIGINAL, so this is not held against the variant: please check that part; check: judged easier than the original (Using v = 0.60c gives γ = 1.25 exactly, so the arithmetic is simpler than in the original (γ = 5). The skills and steps are the same.)
**Variant 3: OK** (solver: uncertain, blind score 0/13)
**Rewritten**
```
This question is about the relativistic motion of particles called pions.
(a) [0] One of the two postulates of Einstein's theory of Special Relativity can be stated as all inertial observers will measure the same value for the free space velocity of light.
(a)(i) [1] Explain what is meant by the term inertial observer.
(a)(ii) [1] State the other postulate of Special Relativity.
(b) [1] The accelerator at the Brookhaven National Laboratory produces a beam of pions. The pions are unstable and last on average 2.20×10^{-8} s before decaying. This time is a proper time. Explain what is meant by the term proper time in this context.
(c) [0] After pions are produced they travel along a tube with a speed of 0.69c as measured in the laboratory frame of reference. Determine, as measured in the laboratory frame of reference,
(c)(i) [3] the average time that the pions last before decaying.
(c)(ii) [2] the average distance the pions travel along the tube before decaying.
(d) [5] From the pions' point of view they are stationary and it is the tube that is moving past them. Confirm by calculation, using appropriate values of distance and time, that the speed of the tube relative to the pions is the same as the speed of the pions relative to the laboratory reference frame.
-- mark scheme --
(a) [0] 
(a)(i) [1] an observer at rest or moving with constant velocity OR Allow just constant velocity
(a)(ii) [1] the laws of physics are the same for all inertial observers
(b) [1] the time as measured in the pion's reference frame OR the time measured by a clock at rest relative to the pion OWTTE
(c) [0] 
(c)(i) [3] calculation of γ = 1/sqrt(1 - 0.69^{2}) = 1.38 | use of t = γt_{0} OR 1.38×2.20×10^{-8} | t = 3.04×10^{-8} s
(c)(ii) [2] use of s = vt OR 0.69×3×10^{8}×3.04×10^{-8} | s = 6.29 m ECF from (c)(i)
(d) [5] Recognises that the time in the pion frame is the proper time, t0 = 2.20×10^-8 s, and that the tube moves past the pion over this time (Allow other valid choices of length and time, e.g. proper length in the lab frame with dilated time 3.04×10^-8 s) | Identifies 6.29 m as the proper length L0 of the tube, measured in the tube's rest frame (the laboratory) (ECF from (c)(ii)) | Length contraction used in the pion frame: L = L0/γ = 6.29/1.38 | L = 4.56 m (Allow 4.55 m if unrounded values of γ or L0 are used, e.g. 0.69×3.00×10^8×2.20×10^-8 = 4.55 m, which is numerically the same contracted length) | v = L/t0 = 4.56/2.20×10^-8 = 2.07×10^8 m s^-1 (Allow 2.07–2.08×10^8 m s^-1) = 0.69c (2.07×10^8/3.00×10^8 = 0.69), the same as the speed of the pions in the laboratory frame
```
changed: proper lifetime 2.55×10^-8 s -> 2.20×10^-8 s; speed 0.98c -> 0.69c; γ 5 -> 1.38; answers recalculated: t = 3.04×10^-8 s, s = 6.29 m, L0 = 4.55 m, v = 2.07×10^8 m/s
notes: check: the solver also lost marks on part (c)(i), (c)(ii), (d) of the ORIGINAL, so this is not held against the variant: please check that part; check: the mark scheme was corrected after review ((c)(i) the scheme gives γ = 1.38, but 1/sqrt(1-0.69^2) = 1/sqrt(0.5239) = 1.382, so that is correct. However (d) 'L_0 =...); check: the mark scheme was corrected after review ((d) '4.56 m' and '2.07×10^8' are slightly off: 6.29/1.38 = 4.558 ≈ 4.56 is fine, but the note 'Allow 4.55 m from 0.69c...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer found no actual error: γ = 1/√(1−0.69²) = 1.38, t = 3.04×10^-8 s, s = 6.29 m, L = 6.29/1.38 = 4.56 m (4.55 m unrounded) and v...)
**Variant 4: FAILED: not needed (enough variants already)** (solver: uncertain, blind score 0/13)
**Rewritten**
```
This question is about the relativistic motion of particles called pions.
(a) [0] One of the two postulates of Einstein's theory of Special Relativity can be stated as all inertial observers will measure the same value for the free space velocity of light.
(a)(i) [1] Explain what is meant by the term inertial observer.
(a)(ii) [1] State the other postulate of Special Relativity.
(b) [1] The accelerator at the Brookhaven National Laboratory produces a beam of pions. The pions are unstable and last on average 1.90×10^{-8} s before decaying. This time is a proper time. Explain what is meant by the term proper time in this context.
(c) [0] After pions are produced they travel along a tube with a speed of 0.85c as measured in the laboratory frame of reference. Determine, as measured in the laboratory frame of reference,
(c)(i) [3] the average time that the pions last before decaying.
(c)(ii) [2] the average distance the pions travel along the tube before decaying.
(d) [5] From the pions' point of view they are stationary and it is the tube that is moving past them. Confirm by calculation, using appropriate values of distance and time, that the speed of the tube relative to the pions is the same as the speed of the pions relative to the laboratory reference frame.
-- mark scheme --
(a) [0] 
(a)(i) [1] an observer at rest or moving with constant velocity OR Allow just constant velocity
(a)(ii) [1] the laws of physics are the same for all inertial observers
(b) [1] the time as measured in the pion's reference frame OR the time measured by a clock at rest relative to the pion OWTTE
(c) [0] 
(c)(i) [3] Calculation of gamma: γ = 1/sqrt(1 - 0.85^2) = 1.898 ≈ 1.90 | Use of t = γt0 (dilated time in the laboratory frame) with t0 = 1.90×10^-8 s | t = 1.90 × 1.90×10^-8 = 3.61×10^-8 s (Allow 3.607×10^-8 s if γ is unrounded)
(c)(ii) [2] Use of s = vt with v = 0.85c = 2.55×10^8 m s^-1 and the time from (c)(i). ECF from (c)(i) | s = 2.55×10^8 × 3.61×10^-8 = 9.21 m (Allow 9.2 m; Allow 9.20 m if the unrounded t = 3.607×10^-8 s is used)
(d) [5] The distance travelled by the tube past a pion before it decays is a contracted length, because the laboratory distance is the proper length (the tube is at rest in the laboratory frame). OWTTE (Allow other valid choices of length) | Use of L = L0/γ (or L0 = L×γ) with the laboratory distance L0 = 9.21 m from (c)(ii) and γ = 1.90 | Contracted length = 9.21/1.90 = 4.85 m (Allow 4.84 m if 9.20 m is used). ECF from (c)(ii) | In the pion frame the time is the proper time 1.90×10^-8 s, so v = d/t = 4.85/1.90×10^-8 = 2.55×10^8 m s^-1 (Allow 2.5×10^8 m s^-1 or 2.6×10^8 m s^-1 from rounding) | v/c = 2.55×10^8/3.00×10^8 = 0.85, so the speed is 0.85c, the same as the speed of the pions in the laboratory frame
```
changed: proper lifetime 2.55×10^-8 s -> 1.90×10^-8 s; speed 0.98c -> 0.85c (1.31 suggested was above c so a valid speed was chosen); γ 5 -> 1.90; answers recalculated: t = 3.61×10^-8 s, s = 9.20 m, L0 = 4.85 m, v = 2.55×10^8 m/s
notes: check: the solver also lost marks on part (c)(i), (c)(ii), (d) of the ORIGINAL, so this is not held against the variant: please check that part; check: the mark scheme was corrected after review ((c)(i) γ = 1/sqrt(1-0.85^2) = 1/sqrt(0.2775) = 1.898 ≈ 1.90, fine. (c)(ii) s = 0.85×3×10^8×3.61×10^-8 = 9.21 m (not...); check: the mark scheme was corrected after review ((c)(i) γ = 1/sqrt(1-0.85^2) = 1.898 ≈ 1.90 is fine, but t = 1.90×1.90×10^-8 = 3.61×10^-8 s only holds with rounded γ...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (All values recompute correctly: γ = 1/√(1−0.85²) = 1.898, t = 3.61×10^-8 s, s = 2.55×10^8 × 3.61×10^-8 = 9.21 m (9.20 m unrounded)...)

### numbers p2-2822 (applicable: True, control right: True, 6 calls, $0.137)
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

A police car P is stationary by the side of a road. A car S, exceeding the speed limit, passes the police car P at a constant speed of 24 m s^{-1}. The police car P sets off to catch car S just as car S passes the police car P. Car P accelerates at 8.0 m s^{-2} for a time of 4.0 s and then continues at constant speed. Car P takes a time t seconds to draw level with car S.
(a)(i) [1] State an expression, in terms of t, for the distance car S travels in t seconds.
(a)(ii) [1] Calculate the distance travelled by the police car P during the first 4.0 seconds of its motion.
(a)(iii) [1] Calculate the speed of the police car P after it has completed its acceleration.
(a)(iv) [1] State an expression, in terms of t, for the distance travelled by the police car P during the time that it is travelling at constant speed.
(b) [2] Using your answers to (a), determine the total time t taken for the police car P to draw level with car S.
-- mark scheme --
(a)(i) [1] 24t
(a)(ii) [1] s = 1/2 × 8.0 × 4^2 = 64 m
(a)(iii) [1] v = at = 4 × 8.0 = 32 m s^{-1}
(a)(iv) [1] 32(t – 4)
(b) [2] Idea of (a)(i) = (a)(ii) + (a)(iv); 24t = 64 + 32(t – 4) | t = 16 s
```
changed: speed of S 18 m/s -> 24 m/s; acceleration 4.5 m/s^2 -> 8.0 m/s^2 (the suggested 5.6 would not let P catch S); acceleration time 6.0 s -> 4.0 s; answers now 24t, 64 m, 32 m/s, 32(t-4), 16 s
**Variant 2: OK** (solver: agree, blind score 6/6)
**Rewritten**
```
This question is about linear motion.

A police car P is stationary by the side of a road. A car S, exceeding the speed limit, passes the police car P at a constant speed of 12 m s^{-1}. The police car P sets off to catch car S just as car S passes the police car P. Car P accelerates at 2.0 m s^{-2} for a time of 8.0 s and then continues at constant speed. Car P takes a time t seconds to draw level with car S.
(a)(i) [1] State an expression, in terms of t, for the distance car S travels in t seconds.
(a)(ii) [1] Calculate the distance travelled by the police car P during the first 8.0 seconds of its motion.
(a)(iii) [1] Calculate the speed of the police car P after it has completed its acceleration.
(a)(iv) [1] State an expression, in terms of t, for the distance travelled by the police car P during the time that it is travelling at constant speed.
(b) [2] Using your answers to (a), determine the total time t taken for the police car P to draw level with car S.
-- mark scheme --
(a)(i) [1] 12t
(a)(ii) [1] s = 1/2 × 2.0 × 8^2 = 64 m
(a)(iii) [1] v = at = 8 × 2.0 = 16 m s^{-1}
(a)(iv) [1] 16(t – 8)
(b) [2] Idea of (a)(i) = (a)(ii) + (a)(iv); 12t = 64 + 16(t – 8) | t = 16 s
```
changed: speed of S 18 m/s -> 12 m/s; acceleration 4.5 m/s^2 -> 2.0 m/s^2 (the suggested 6.8 would let P catch S before it finishes accelerating); acceleration time 6.0 s -> 8.0 s; answers now 12t, 64 m, 16 m/s, 16(t-8), 16 s

### numbers p2-3273 (applicable: True, control right: True, 15 calls, $0.239)
**Original**
```
This question is about metabolic rate.
(a) [2] Distinguish between metabolic rate and basal metabolic rate.
(b) [3] Whilst asleep, Esmeralda breathes in oxygen at the rate 4.0×10^-6 m^3 s^-1. Whilst running, her metabolic rate is 620 W and her rate of oxygen intake is 3.1×10^-5 m^3 s^-1. Assuming that the power generated by the body is proportional to the rate of oxygen intake, determine Esmeralda's basic metabolic rate and the extra power she needs for running.
-- mark scheme --
(a) [2] metabolic rate is the total rate at which the body uses/produces energy / OWTTE | bmr is the rate of energy consumption needed by the body when inactive/to maintain operation of basic functions e.g. breathing / OWTTE
(b) [3] oxygen consumption per W = 5.0×10^-8 | therefore bmr = 4.0×10^-6 / 5.0×10^-8 = 80 W | energy required for running = (620 - 80) = 540 W
```
**Variant 1: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: concern, blind score 5/5)
**Rewritten**
```
This question is about metabolic rate.
(a) [2] Distinguish between metabolic rate and basal metabolic rate.
(b) [3] Whilst asleep, Esmeralda breathes in oxygen at the rate 5.0×10^{-6} m^{3} s^{-1}. Whilst running, her metabolic rate is 799 W and her rate of oxygen intake is 3.8×10^{-5} m^{3} s^{-1}. Assuming that the power generated by the body is proportional to the rate of oxygen intake, determine Esmeralda's basal metabolic rate and the extra power she needs for running.
-- mark scheme --
(a) [2] Metabolic rate is the total rate at which the body uses/produces energy OWTTE | Basal metabolic rate is the rate of energy consumption needed by the body when inactive/to maintain basic functions, e.g. breathing OWTTE
(b) [3] Uses proportionality of power to oxygen intake rate: oxygen per joule = 3.8×10^-5 / 799 = 4.76×10^-8 m^3 J^-1 (unrounded) OR BMR = 799 × (5.0×10^-6 / 3.8×10^-5). Allow 4.8×10^-8 if rounded. | Basal metabolic rate = 5.0×10^-6 / 4.756×10^-8 = 105 W (105.1 W). Allow 104 W to 105 W if the rounded value 4.8×10^-8 is used. Do not allow a value that is clearly inconsistent with the ratio method. | Extra power for running = 799 - 105 = 694 W (allow 694 to 695 W). ECF from the candidate's basal metabolic rate.
```
changed: sleeping oxygen intake 4.0×10^-6 -> 5.0×10^-6 m^3 s^-1; running oxygen intake 3.1×10^-5 -> 3.8×10^-5 m^3 s^-1; running metabolic rate 620 W -> 799 W; answers: BMR 80 W -> 105 W; extra power 540 W -> 694 W
notes: check: the solver raised a concern: Taking the sleeping oxygen intake rate as the basal rate is an approximation (sleeping rate is slightly below or near BMR); otherwise the question is consistent.; check: the mark scheme was corrected after review (Oxygen per watt = 3.8e-5/799 = 4.756e-8, which rounds to 4.8e-8. BMR = 5.0e-6/4.756e-8 = 105.1 W, so 105 W is correct....)
**Variant 2: OK** (solver: agree, blind score 5/5)
**Rewritten**
```
This question is about metabolic rate.
(a) [2] Distinguish between metabolic rate and basal metabolic rate.
(b) [3] Whilst asleep, Esmeralda breathes in oxygen at the rate 3.0×10^{-6} m^{3} s^{-1}. Whilst running, her metabolic rate is 872 W and her rate of oxygen intake is 4.4×10^{-5} m^{3} s^{-1}. Assuming that the power generated by the body is proportional to the rate of oxygen intake, determine Esmeralda's basal metabolic rate and the extra power she needs for running.
-- mark scheme --
(a) [2] Metabolic rate is the total rate at which the body uses/produces energy OWTTE | Basal metabolic rate is the rate of energy consumption needed by the body when inactive/to maintain basic functions, e.g. breathing OWTTE
(b) [3] Oxygen consumption per watt = 4.4×10^{-5} / 872 = 5.05×10^{-8} m^{3} J^{-1} (accept 5.0×10^{-8}), OR use of the ratio of oxygen intake rates (BMR = 872 × 3.0×10^{-6} / 4.4×10^{-5}). Allow ECF for the rest of the question only if the same value is used consistently. | Basal metabolic rate = 3.0×10^{-6} / 5.05×10^{-8} = 59 W (59.5 W unrounded). Allow 60 W if 5.0×10^{-8} was used. Do not allow a mix of 5.0×10^{-8} and 59 W. Award the mark for a correct unit (W). | Extra power for running = 872 - 59 = 813 W (812.5 W unrounded). Allow 812 W if BMR = 60 W was used. ECF from the basal metabolic rate.
```
changed: sleeping oxygen intake 4.0×10^-6 -> 3.0×10^-6 m^3 s^-1; running oxygen intake 3.1×10^-5 -> 4.4×10^-5 m^3 s^-1; running metabolic rate 620 W -> 872 W; answers: BMR 80 W -> 59 W; extra power 540 W -> 813 W
notes: check: examiner said: Sheet 3 (b): the mark scheme is internally inconsistent. It computes 4.4×10^-5/872 = 5.0×10^-8 but then divides by 5.05×10^-8, and the exact BMR is 59.5 W. The student's 59.5 W (≈59-60 W) and extra...; check: The scheme gives 5.0×10^-8 in one line and 5.05×10^-8 in the next, which is inconsistent. The final answers are still right.; check: the mark scheme was corrected after review (The scheme says 4.4e-5/872 = 5.0e-8, which is a rounding of 5.046e-8, but then divides by 5.05e-8. The value should be...)
**Variant 3: OK** (solver: concern, blind score 5/5)
**Rewritten**
```
This question is about metabolic rate.
(a) [2] Distinguish between metabolic rate and basal metabolic rate.
(b) [3] Whilst asleep, Esmeralda breathes in oxygen at the rate 5.6×10^{-6} m^{3} s^{-1}. Whilst running, her metabolic rate is 915 W and her rate of oxygen intake is 3.66×10^{-5} m^{3} s^{-1}. Assuming that the power generated by the body is proportional to the rate of oxygen intake, determine Esmeralda's basal metabolic rate and the extra power she needs for running.
-- mark scheme --
(a) [2] Metabolic rate is the total rate at which the body uses/produces energy OWTTE | Basal metabolic rate is the rate of energy consumption needed by the body when inactive/to maintain basic functions e.g. breathing OWTTE
(b) [3] Oxygen consumption per watt = 3.66×10^{-5} / 915 = 4.0×10^{-8} m^{3} s^{-1} W^{-1} (OR equivalent ratio) | Basal metabolic rate = 5.6×10^{-6} / 4.0×10^{-8} = 140 W | Extra power for running = 915 - 140 = 775 W. Allow ECF from the basal metabolic rate
```
changed: oxygen intake asleep 4.0×10^-6 -> 5.6×10^-6 m^3 s^-1; running metabolic rate 620 W -> 915 W; running oxygen intake 3.1×10^-5 -> 3.66×10^-5 m^3 s^-1; answers: BMR 80 W -> 140 W; extra power 540 W -> 775 W
notes: check: the solver raised a concern: Using the sleeping oxygen intake as the basal rate is a simplification, since sleeping metabolic rate is slightly below or different from true BMR. The value of 140 W is realistic, though.
**Variant 4: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: concern, blind score 5/5)
**Rewritten**
```
This question is about metabolic rate.
(a) [2] Distinguish between metabolic rate and basal metabolic rate.
(b) [3] Whilst asleep, Esmeralda breathes in oxygen at the rate 3.0×10^{-6} m^{3} s^{-1}. Whilst running, her metabolic rate is 853 W and her rate of oxygen intake is 2.6×10^{-5} m^{3} s^{-1}. Assuming that the power generated by the body is proportional to the rate of oxygen intake, determine Esmeralda's basal metabolic rate and the extra power she needs for running.
-- mark scheme --
(a) [2] Metabolic rate is the total rate at which the body uses/produces energy OWTTE | Basal metabolic rate is the rate of energy consumption needed by the body when inactive/to maintain basic functions e.g. breathing OWTTE
(b) [3] Oxygen consumption per watt = 2.6×10^-5 / 853 = 3.05×10^-8 m^3 s^-1 W^-1 (OR equivalent ratio, e.g. 3.0×10^-6 / 2.6×10^-5 = 0.115) | Basal metabolic rate = 3.0×10^-6 / 3.05×10^-8 = 98 W (allow 98.4 W; allow 98 - 99 W depending on rounding of the ratio) | Extra power for running = 853 - 98.4 = 755 W (allow 754.6 W; allow 755 W). Allow ECF from the basal metabolic rate
```
changed: oxygen intake asleep 4.0×10^-6 -> 3.0×10^-6 m^3 s^-1; running metabolic rate 620 W -> 853 W; running oxygen intake 3.1×10^-5 -> 2.6×10^-5 m^3 s^-1; answers: BMR 80 W -> 98 W; extra power 540 W -> 755 W
notes: check: the solver raised a concern: Assuming sleeping rate equals basal rate is an approximation (BMR is measured awake at rest), but the question tells us to use it; otherwise no issue.; check: The numbers are less clean than the original (853 W, and a ratio that is not a round value), so the arithmetic is slightly messier for students.; check: the mark scheme was corrected after review (The ratio is 2.6×10^-5/853 = 3.05×10^-8, not 3.0×10^-8 as written; the scheme then uses 3.05×10^-8 in the next line...)

### context p2-235 (applicable: True, control right: True, 8 calls, $0.157)
**Original**
```
(a) [0] Titan is a moon of Saturn. The Titan-Sun distance is 9.3 times greater than the Earth-Sun distance.
(a)(i) [1] Show that the intensity of the solar radiation at the location of Titan is 16 W m^-2
(a)(ii) [3] Titan has an atmosphere of nitrogen. The albedo of the atmosphere is 0.22. The surface of Titan may be assumed to be a black body. Explain why the average intensity of solar radiation absorbed by the whole surface of Titan is 3.1 W m^-2
(a)(iii) [1] Show that the equilibrium surface temperature of Titan is about 90 K.
(b)(i) [2] The orbital radius of Titan around Saturn is R and the period of revolution is T. Show that T^2 = 4π^2R^3/(GM) where M is the mass of Saturn.
(b)(ii) [2] The orbital radius of Titan around Saturn is 1.2 × 10^9 m and the orbital period is 15.9 days. Estimate the mass of Saturn.
-- mark scheme --
(a)(i) [1] incident intensity = 1360/9.3^2 OR 15.7 ≈ 16 «W m^-2» (Allow the use of 1400 for the solar constant.)
(a)(ii) [3] exposed surface is 1/4 of the total surface | absorbed intensity = (1-0.22) × incident intensity | 0.78 × 0.25 × 15.7 OR 3.07 «W m^-2» (Allow 3.06 from rounding and 3.12 if they use 16 W m^-2)
(a)(iii) [1] σT^4 = 3.07 OR T = 86 «K»
(b)(i) [2] correct equating of gravitational force / acceleration to centripetal force / acceleration (Allow use of sqrt(GM/R) = 2πR/T for MP1) | correct rearrangement to reach the expression given
(b)(ii) [2] T = 15.9 x 24 x 3600 «s» | M = 4π^2(1.2×10^9)^3 / (6.67×10^-11 × (15.9×24×3600)^2) = 5.4×10^26 «kg» (Award [2] marks for a bald correct answer. Allow ECF from MP1)
```
**Variant 1: OK** (solver: agree, blind score 9/9, Planet orbiting a Sun-like star with a carbon dioxide atmosphere, and its moon)
**Rewritten**
```
(a) [0] Tarn is a planet that orbits a star identical to the Sun. The Tarn-star distance is 9.3 times greater than the Earth-Sun distance.
(a)(i) [1] Show that the intensity of the star's radiation at the location of Tarn is 16 W m^{-2}.
(a)(ii) [3] Tarn has an atmosphere of carbon dioxide. The albedo of the atmosphere is 0.22. The surface of Tarn may be assumed to be a black body. Explain why the average intensity of radiation absorbed by the whole surface of Tarn is 3.1 W m^{-2}.
(a)(iii) [1] Show that the equilibrium surface temperature of Tarn is about 90 K.
(b)(i) [2] A moon orbits Tarn at orbital radius R with period T. Show that T^{2} = 4π^{2}R^{3}/(GM), where M is the mass of Tarn.
(b)(ii) [2] The orbital radius of the moon around Tarn is 1.2 × 10^{9} m and the orbital period is 15.9 days. Estimate the mass of Tarn.
-- mark scheme --
(a) [0] 
(a)(i) [1] incident intensity = 1360/9.3^{2} OR 15.7 ≈ 16 «W m^{-2}» (Allow the use of 1400 for the solar constant.)
(a)(ii) [3] only a quarter of the total surface area is exposed to the radiation at any time (the planet's cross-section is 1/4 of its surface area) OR average over the whole surface = incident intensity × 1/4 | absorbed fraction = (1 - 0.22) = 0.78 of the incident intensity | absorbed intensity = 0.78 × 0.25 × 15.7 = 3.07 «W m^{-2}» (Allow 3.06 from rounding and 3.12 if 16 W m^{-2} is used.)
(a)(iii) [1] σT^{4} = 3.07 OR T = 86 «K»
(b)(i) [2] correct equating of gravitational force/acceleration to centripetal force/acceleration (Allow use of sqrt(GM/R) = 2πR/T for this mark.) | correct rearrangement to reach the expression given
(b)(ii) [2] T = 15.9 × 24 × 3600 «s» and substitution into M = 4π^{2}R^{3}/(GT^{2}) | M = 5.4 × 10^{26} «kg» (Award [2] for a bald correct answer. Allow ECF from the first mark.)
```
changed: Titan/Saturn replaced by fictional planet Tarn orbiting a Sun-like star; nitrogen atmosphere changed to carbon dioxide; moon of the planet introduced in (b); numerical values unchanged
notes: check: Numerically identical to the original, with only the context changed (planet and moon, CO2 atmosphere).
**Variant 2: OK** (solver: agree, blind score 9/9, Argon-atmosphere planet orbiting a Sun-like star, with an orbiting moon)
**Rewritten**
```
(a) [0] Calix is a planet that orbits a star identical to the Sun. The Calix-star distance is 5.2 times greater than the Earth-Sun distance.
(a)(i) [1] Show that the intensity of the star's radiation at the location of Calix is 50 W m^{-2}.
(a)(ii) [3] Calix has a thick atmosphere of argon. The albedo of the atmosphere is 0.30. The surface of Calix may be assumed to be a black body. Explain why the average intensity of radiation absorbed by the whole surface of Calix is 8.8 W m^{-2}.
(a)(iii) [1] Show that the equilibrium surface temperature of Calix is about 110 K.
(b)(i) [2] A moon orbits Calix at orbital radius R with period T. Show that T^{2} = 4π^{2}R^{3}/(GM), where M is the mass of Calix.
(b)(ii) [2] The orbital radius of the moon around Calix is 1.9 × 10^{9} m and the orbital period is 16.7 days. Estimate the mass of Calix.
-- mark scheme --
(a) [0] 
(a)(i) [1] incident intensity = 1360/5.2^{2} OR 50.3 ≈ 50 «W m^{-2}» (Allow the use of 1400 for the solar constant.)
(a)(ii) [3] only a quarter of the total surface area is exposed to the radiation at any time (the planet's cross-section is 1/4 of its surface area) OR average over the whole surface = incident intensity × 1/4 | absorbed fraction = (1 - 0.30) = 0.70 of the incident intensity | absorbed intensity = 0.70 × 0.25 × 50.3 = 8.8 «W m^{-2}» (Allow 8.75 if 50 W m^{-2} is used.)
(a)(iii) [1] σT^{4} = 8.8 OR T = 112 «K»
(b)(i) [2] correct equating of gravitational force/acceleration to centripetal force/acceleration (Allow use of sqrt(GM/R) = 2πR/T for this mark.) | correct rearrangement to reach the expression given
(b)(ii) [2] Converts T = 16.7 × 24 × 3600 = 1.44 × 10^6 «s» (1.443 × 10^6 s) and substitutes into M = 4π²R³/(GT²) = 4π² × (1.9 × 10^9)³ / (6.67 × 10^-11 × (1.443 × 10^6)²) | M = 1.95 × 10^27 «kg» (accept 2.0 × 10^27 kg or 2 × 10^27 kg to 2 s.f.) (Allow 1.9 × 10^27 kg if truncated rather than rounded. Award [2] for a bald correct answer. Allow ECF from the first mark, e.g. if T is left in days or the unit conversion is wrong.)
```
changed: Titan/Saturn replaced by fictional planet Calix; distance factor 9.3 -> 5.2, so intensity 16 -> 50 W m^{-2}; atmosphere nitrogen -> argon; albedo 0.22 -> 0.30; absorbed intensity 3.1 -> 8.8 W m^{-2}; equilibrium temperature about 90 K -> about 110 K; orbital radius 1.2e9 m -> 1.9e9 m; period 15.9 -> 16.7 days; mass 5.4e26 -> 1.9e27 kg
notes: check: Same structure with new numbers. The (b)(ii) scheme gives 1.9×10^27 kg and also allows 1.95×10^27 kg, which is a little loose.; check: the mark scheme was corrected after review ((a)(ii) 'Allow 8.75 if 50 W m^-2 is used': 0.70×0.25×50 = 8.75, so this is fine, but (b)(ii) is wrong: M =...)

### context p2-2075 (applicable: False, control right: None, 1 calls, $0.002)
**Original**
```
This question is about the eye and sight.
(a) [2] Compare the functions of the rods and cones in the retina.
(b) [2] Outline the process of accommodation of the eye.
-- mark scheme --
(a) [2] cones are sensitive to colour while rods provide black and white vision | cones provide photopic vision while rods provide scotopic vision | cones work under bright/normal light conditions while rods function under low light conditions | [2 max]
(b) [2] accommodation is the process by which the eye can focus on objects at different distances | this is accomplished by changes in the lens shape (as a result of changes in tension in the suspensory ligaments and the ciliary muscle)
```
Not applicable: The question tests recall of the structure and function of the human eye (rods, cones, accommodation), so the setting is the point of the question and cannot be changed without altering the science te

### context p2-2677 (applicable: False, control right: None, 1 calls, $0.002)
**Original**
```
This question is about various bodies in the universe.
(a) [2] Briefly describe the nature of a star.
(b) [4] Distinguish between a constellation and a galaxy.
-- mark scheme --
(a) [2] massive body of gas / gas/plasma; | giving off light / radiant energy / electromagnetic radiation etc.; Allow alternative acceptable comments.
(b) [4] constellation: pattern of stars as seen from Earth; | not close to one another in space; | galaxy: large group of stars; | other detail e.g. ≈10^10 stars, diameter ≈10^5 ly etc.; Award other detail [1] for constellation or galaxy.
```
Not applicable: The question tests recall of specific astronomical bodies (star, constellation, galaxy), so the setting is the point of the question and cannot be changed to a different context without altering the s

### context p2-975 (applicable: False, control right: None, 1 calls, $0.005)
**Original**
```
The Hubble constant is accepted to be 70 km s^-1 Mpc^-1. This value of the Hubble constant gives an age for the universe of 14.0 billion years.

The accepted value of the Hubble constant has changed over the past decades.
(a) [1] Explain how international collaboration has helped to refine this value.
(b) [2] The redshift of a galaxy is measured to be z = 0.19.

Estimate, in Mpc, the distance between the galaxy and the Earth.
(c) [3] Determine, in years, the approximate age of the universe at the instant when the detected light from the distant galaxy was emitted.
-- mark scheme --
(a) [1] experiments and collecting data are extremely costly OR data from many projects around the world can be collated (1 max) OWTTE
(b) [2] v = zc = 0.19 × 3 × 10^8 = 5.7 × 10^7 «m s^-1» (correct units must be present for MP2 to be awarded) | d = v/H0 = 5.7 × 10^4 / 70 = 810 Mpc OR 8.1 × 10^8 pc (award [2] for BCA)
(c) [3] ALTERNATIVE 1: R_now/R_then = 1 + z = 1.19 (MP1 can be awarded if MP2 clearly seen) | so (assuming constant expansion rate) t_now/t = 1.19 | t = 14/1.19 = 11.7 By = 12 «By (billion years)» | ALTERNATIVE 2: light has travelled a distance: (810 × 10^6 × 3.26 =) 2.6 × 10^9 ly (accept 2.5 × 10^25 m for MP1; MP1 can be awarded if MP2 clearly seen) | so light was emitted: 2.6 billion years ago | so the universe was 11.4 billion years old
```
Not applicable: The setting (the expanding universe, the Hubble constant and its age) is the science being tested, so it cannot be replaced by a different scenario without changing the question.

### both p2-269 (applicable: True, control right: True, 6 calls, $0.345)
**Original**
```
Polonium-210 (Po-210) decays by alpha emission into lead-206 (Pb-206).

The following data are available.

Nuclear mass of Po-210 = 209.93676 u
Nuclear mass of Pb-206 = 205.92945 u
Mass of the alpha particle = 4.00151 u
(a) [2] Outline, by reference to nuclear binding energy, why the mass of a nucleus is less than the sum of the masses of its constituent nucleons.
(b)(i) [2] Calculate, in MeV, the energy released in this decay.
(b)(ii) [3] The polonium nucleus was stationary before the decay.

Show, by reference to the momentum of the particles, that the kinetic energy of the alpha particle is much greater than the kinetic energy of the lead nucleus.
(b)(iii) [3] In the decay of polonium–210, alpha emissions can be accompanied by the emissions of gamma photons, all of the same wavelength of 1.54 × 10^-12 m.

Discuss how this observation provides evidence for discrete nuclear energy levels.
(c) [3] A sample contains 5.0 g of pure polonium-210. The decay constant of polonium-210 is 5.8 × 10^-8 s^-1. Lead-206 is stable.

Calculate the mass of lead-206 present in the sample after one year.
-- mark scheme --
(a) [2] according to ΔE = Δmc^2 / identifies mass energy equivalence (Accept protons and neutrons) | energy is released when nucleons come together / a nucleus is formed «so nucleus has less mass than individual nucleons» OR energy is required to «completely» separate the nucleons / break apart a nucleus «so individual nucleons have more mass than nucleus»
(b)(i) [2] (m_polonium − m_lead − m_α)c^2 OR (209.93676 − 205.92945 − 4.00151) OR mass difference = 5.8x10^-3 (Allow ECF from MP1) | conversion to MeV using 931.5 to give 5.4 «MeV» (Award [2] for a BCA. Award [1] for 8.6 x 10^-13 J)
(b)(ii) [3] ALTERNATIVE 1: energy ratio expressed in terms of momentum, e.g. E_α/E_lead = (p_α^2/2m_α)/(p_lead^2/2m_lead) | p_α = p_lead hence E_α/E_lead = m_lead/m_α | m_lead/m_α ≈ 206/4 = 51.5 ⇒ E_α = 51.5E_lead «so α has a much greater KE» OR m_lead «much» greater than m_alpha «so α has a much greater KE» | ALTERNATIVE 2: alpha particle and lead particle have equal and opposite momenta; so their velocities are inversely proportional to mass; but KE ∝ v^2 «so α has a much greater KE»
(b)(iii) [3] photon energy is determined by its wavelength | photons are emitted when nucleus undergoes transitions between its «nuclear» energy levels OR photon energy equals the difference between «nuclear» energy levels | photons have the same energy / a fixed value OR energy is quantized / discrete
(c) [3] undecayed mass = 5.0 × e^(−5.8×10^-8 × 365×24×60×60) «= 0.8 g» (Allow [2] max for answers that ignore mass difference between Pb and Po (4.2 g); Allow calculations in number of particles or moles for MP1 and MP2; Allow ECF from MP1 and MP2) | mass of decayed polonium «= 5.0 − undecayed mass» = 4.2 «g» | mass of lead «= 206/210 × 4.2» = 4.1 «g»
```
**Variant 1: OK** (solver: agree, blind score 13/13, Rare carbon-14 cluster emission from radium-223)
**Rewritten**
```
Radium-223 (Ra-223) very rarely decays by emitting a carbon-14 nucleus (C-14), leaving lead-209 (Pb-209).

The following data are available.

Nuclear mass of Ra-223 = 222.97023 u
Nuclear mass of Pb-209 = 208.93611 u
Nuclear mass of the C-14 nucleus = 13.99995 u
(a) [2] Outline, by reference to nuclear binding energy, why the mass of a nucleus is less than the sum of the masses of its constituent nucleons.
(b)(i) [2] Calculate, in MeV, the energy released in this decay.
(b)(ii) [3] The radium nucleus was stationary before the decay.

Show, by reference to the momentum of the particles, that the kinetic energy of the C-14 nucleus is much greater than the kinetic energy of the lead nucleus.
(b)(iii) [3] In this decay, the emission of the carbon-14 nucleus can be accompanied by the emission of gamma photons, all of the same wavelength of 2.05 × 10^-12 m.

Discuss how this observation provides evidence for discrete nuclear energy levels.
(c) [3] A sample contains 8.0 g of pure radium-223. The decay constant of radium-223 is 7.0 × 10^-7 s^-1. Assume that every decay follows the route described above and that lead-209 is stable.

Calculate the mass of lead-209 present in the sample after 20 days.
-- mark scheme --
(a) [2] Energy is released when nucleons come together to form a nucleus (ΔE = Δmc^2) OR energy must be supplied to separate the nucleons OR identifies mass-energy equivalence. Allow protons and neutrons. | So the nucleus has less mass than the separate nucleons OR the separated nucleons have more mass than the nucleus OWTTE.
(b)(i) [2] Mass difference = 222.97023 - 208.93611 - 13.99995 = 0.03417 u. Allow ECF from this point. | Conversion to MeV using 931.5 MeV per u gives 31.8 MeV. Award [2] for a bald correct answer. Award [1] for 5.1 × 10^-12 J.
(b)(ii) [3] Momentum is conserved, so the initial momentum is zero and the two nuclei have equal and opposite momenta (p_C = p_Pb). | Kinetic energy E = p^2/2m, so E_C/E_Pb = m_Pb/m_C. | m_Pb/m_C ≈ 209/14 ≈ 15, so the C-14 nucleus has much greater kinetic energy. Allow the argument that the lighter nucleus has the greater speed and KE is proportional to v^2.
(b)(iii) [3] Photon energy is determined by its wavelength. | Photons are emitted when the nucleus makes transitions between nuclear energy levels OR photon energy equals the difference between two energy levels. | All photons have the same energy / a fixed value, so the energy levels are quantized / discrete.
(c) [3] Undecayed mass = 8.0 × e^(-7.0×10^-7 × 20×24×60×60) = 2.4 g. Allow calculations in numbers of particles or moles. | Mass of decayed radium = 8.0 - 2.4 = 5.6 g. Allow ECF from the previous point. | Mass of lead = 209/223 × 5.6 = 5.3 g. Allow ECF. Allow a maximum of [2] for answers that ignore the mass difference between Pb and Ra (5.6 g).
```
changed: Isotope: Po-210 alpha decay -> Ra-223 emitting C-14 to give Pb-209; Parent nuclear mass 209.93676 u -> 222.97023 u; Daughter nuclear mass 205.92945 u -> 208.93611 u; Emitted particle mass 4.00151 u -> 13.99995 u (C-14 nucleus); Gamma wavelength 1.54e-12 m -> 2.05e-12 m; Sample mass 5.0 g -> 8.0 g; Decay constant 5.8e-8 s^-1 -> 7.0e-7 s^-1; Time one year -> 20 days; Mass ratio 206/4 -> 209/14; Mass number ratio 206/210 -> 209/223; Answers: energy 5.4 MeV -> 31.8 MeV; lead mass 4.1 g -> 5.3 g
**Variant 2: OK** (solver: agree, blind score 13/13, Rare oxygen-20 cluster emission from thorium-228)
**Rewritten**
```
Thorium-228 (Th-228) very rarely decays by emitting an oxygen-20 nucleus (O-20), leaving lead-208 (Pb-208).

The following data are available.

Nuclear mass of Th-228 = 227.97937 u
Nuclear mass of Pb-208 = 207.93167 u
Nuclear mass of the O-20 nucleus = 19.99969 u
(a) [2] Outline, by reference to nuclear binding energy, why the mass of a nucleus is less than the sum of the masses of its constituent nucleons.
(b)(i) [2] Calculate, in MeV, the energy released in this decay.
(b)(ii) [3] The thorium nucleus was stationary before the decay.

Show, by reference to the momentum of the particles, that the kinetic energy of the O-20 nucleus is much greater than the kinetic energy of the lead nucleus.
(b)(iii) [3] In this decay, the emission of the oxygen-20 nucleus can be accompanied by the emission of gamma photons, all of the same wavelength of 9.2 × 10^-13 m.

Discuss how this observation provides evidence for discrete nuclear energy levels.
(c) [3] A sample contains 3.0 g of pure thorium-228. The decay constant of thorium-228 is 1.2 × 10^-8 s^-1. Assume that every decay follows the route described above and that lead-208 is stable.

Calculate the mass of lead-208 present in the sample after two years.
-- mark scheme --
(a) [2] Energy is released when nucleons come together to form a nucleus (ΔE = Δmc^2) OR energy must be supplied to separate the nucleons OR identifies mass-energy equivalence. Allow protons and neutrons. | So the nucleus has less mass than the separate nucleons OR the separated nucleons have more mass than the nucleus OWTTE.
(b)(i) [2] Mass difference = 227.97937 - 207.93167 - 19.99969 = 0.04801 u. Allow ECF from this point. | Conversion to MeV using 931.5 MeV per u gives 44.7 MeV. Award [2] for a bald correct answer. Award [1] for 7.2 × 10^-12 J.
(b)(ii) [3] Momentum is conserved, so the initial momentum is zero and the two nuclei have equal and opposite momenta (p_O = p_Pb). | Kinetic energy E = p^2/2m, so E_O/E_Pb = m_Pb/m_O. | m_Pb/m_O ≈ 208/20 ≈ 10, so the O-20 nucleus has much greater kinetic energy. Allow the argument that the lighter nucleus has the greater speed and KE is proportional to v^2.
(b)(iii) [3] Photon energy is determined by its wavelength. | Photons are emitted when the nucleus makes transitions between nuclear energy levels OR photon energy equals the difference between two energy levels. | All photons have the same energy / a fixed value, so the energy levels are quantized / discrete.
(c) [3] Undecayed mass = 3.0 × e^(-1.2×10^-8 × 2×365×24×60×60) = 1.4 g. Allow calculations in numbers of particles or moles. | Mass of decayed thorium = 3.0 - 1.4 = 1.6 g. Allow ECF from the previous point. | Mass of lead = 208/228 × 1.6 = 1.5 g. Allow ECF. Allow a maximum of [2] for answers that ignore the mass difference between Pb and Th (1.6 g).
```
changed: Isotope: Po-210 alpha decay -> Th-228 emitting O-20 to give Pb-208; Parent nuclear mass 209.93676 u -> 227.97937 u; Daughter nuclear mass 205.92945 u -> 207.93167 u; Emitted particle mass 4.00151 u -> 19.99969 u (O-20 nucleus); Gamma wavelength 1.54e-12 m -> 9.2e-13 m; Sample mass 5.0 g -> 3.0 g; Decay constant 5.8e-8 s^-1 -> 1.2e-8 s^-1; Time one year -> two years; Mass ratio 206/4 -> 208/20; Mass number ratio 206/210 -> 208/228; Answers: energy 5.4 MeV -> 44.7 MeV; lead mass 4.1 g -> 1.5 g
notes: check: examiner said: Sheet 3 (c): the mark scheme's arithmetic is wrong. With λt = 1.2e-8 × 6.31e7 = 0.757, the undecayed mass is 3.0 × e^-0.757 = 1.41 g (it says 1.4 g, which is fine), but 3.0 − 1.4 = 1.6 g is correct...

### both p2-822 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
An electron and a positron have identical speeds but are travelling in opposite directions. Their collision results in the annihilation of both particles and the production of two photons of identical energy. The initial kinetic energy of the electron is 2.00 MeV.
(a) [1] Explain, in terms of a conservation law, why two photons need to be created.
(b) [3] Determine the speed of the incoming electron.
(c) [2] Calculate the energy and the momentum for each photon after the collision.
-- mark scheme --
(a) [1] as the total initial momentum is zero, it must be zero after the collision
(b) [3] 2 = (γ - 1) m0c^2 = (γ - 1) 0.511 | γ = 4.91 | v = 0.978c
(c) [2] «2 + 2 + 2×0.511 = 5.02 MeV» so each photon is 2.51 «MeV» | p = E/c = 2.51 «MeV c^-1»
```
Not applicable: the original has no numbers to change

### both p2-2501 (applicable: True, control right: False, 7 calls, $0.342)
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
**Variant 1: OK** (solver: uncertain, blind score 0/13, Kaons in a vacuum pipe at a research facility)
**Rewritten**
```
This question is about the relativistic motion of particles called muons that are created by cosmic rays in the upper atmosphere.
(a) [0] One of the two postulates of Einstein's theory of Special Relativity can be stated as all inertial observers will measure the same value for the free space velocity of light.
(a)(i) [1] Explain what is meant by the term inertial observer.
(a)(ii) [1] State the other postulate of Special Relativity.
(b) [1] High in the atmosphere, collisions between cosmic rays and air molecules create muons. The muons are unstable and last on average 2.20×10^{-6} s before decaying. This time is a proper time. Explain what is meant by the term proper time in this context.
(c) [0] After the muons are created they travel vertically downwards through the atmosphere with a speed of 0.60c as measured in the frame of reference of an observer on the Earth's surface.

Determine, as measured in the Earth's frame of reference,
(c)(i) [3] the average time that the muons last before decaying.
(c)(ii) [2] the average distance the muons travel through the atmosphere before decaying.
(d) [5] From the muons' point of view they are stationary and it is the atmosphere that is moving upwards past them. Confirm by calculation, using appropriate values of distance and time, that the speed of the atmosphere relative to the muons is the same as the speed of the muons relative to the Earth's frame of reference.
-- mark scheme --
(a) [0] 
(a)(i) [1] An observer at rest or moving with constant velocity OR not accelerating. Allow just 'constant velocity'.
(a)(ii) [1] The laws of physics are the same for all inertial observers OR are the same in all inertial frames of reference.
(b) [1] The time interval measured in the muon's own reference frame OR measured by an observer at rest relative to the muon (where both events occur at the same place). OWTTE
(c) [0] 
(c)(i) [3] Calculation of the Lorentz factor γ = 1/sqrt(1 - 0.60^{2}) = 1.25. | Use of t = γt_{0} = 1.25 × 2.20×10^{-6}. | t = 2.75×10^{-6} s.
(c)(ii) [2] Use of s = vt = 0.60 × 3.00×10^{8} × 2.75×10^{-6}. ECF from (c)(i). | s = 495 m (500 m).
(d) [5] Thickness of atmosphere passing a muon before it decays is the contracted length L = L_{0}/γ, with L_{0} = 495 m (any other consistent length may be used). | L = 495/1.25 OR 495 × 0.8. | L = 396 m. | Speed of atmosphere v = d/t = 396/2.20×10^{-6}, using the proper time. | v = 1.8×10^{8} m s^{-1} = 0.60c, the same as the speed of the muons in the Earth's frame.
```
changed: particle: pions -> muons created by cosmic rays; tube/pipe -> atmosphere, laboratory frame -> Earth's frame; proper time 2.55×10^-8 s -> 2.20×10^-6 s; speed 0.98c -> 0.60c; γ 5 -> 1.25; t 1.28×10^-7 s -> 2.75×10^-6 s; distance 37.6 m -> 495 m; contracted length 7.52 m -> 396 m; speed of atmosphere relative to muons 0.98c -> 0.60c (1.8×10^8 m s^-1)
notes: check: corrected after the checks found: the wording is too close to the original: change the setting more; check: the solver also lost marks on part (c)(i), (c)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: judged easier than the original (Gamma at 0.60c is exactly 1.25 (a simple fraction), easier to compute than 5 in the original; context changed to muons and atmosphere.)
**Variant 2: OK** (solver: uncertain, blind score 0/13, Muons in an evacuated channel at a particle detector facility)
**Rewritten**
```
This question is about unstable particles created high in the Earth's atmosphere by cosmic rays.
(a) [0] One of the two postulates of Einstein's theory of Special Relativity can be stated as all inertial observers will measure the same value for the free space velocity of light.
(a)(i) [1] Explain what is meant by the term inertial observer.
(a)(ii) [1] State the other postulate of Special Relativity.
(b) [1] Cosmic rays striking air molecules at the top of the atmosphere produce particles called muons. The muons are unstable and last on average 1.8×10^{-6} s before decaying. This time is a proper time. Explain what is meant by the term proper time in this context.
(c) [0] After they are produced, the muons travel vertically downwards through the atmosphere with a speed of 0.80c as measured in the Earth's frame of reference.

Determine, as measured in the Earth's frame of reference,
(c)(i) [3] the average time that the muons last before decaying.
(c)(ii) [2] the average distance the muons travel through the atmosphere before decaying.
(d) [5] From the muons' point of view they are stationary and it is the atmosphere that is moving upwards past them. Confirm by calculation, using appropriate values of distance and time, that the speed of the atmosphere relative to the muons is the same as the speed of the muons relative to the Earth's reference frame.
-- mark scheme --
(a) [0] 
(a)(i) [1] An observer at rest or moving with constant velocity OR not accelerating. Allow just 'constant velocity'.
(a)(ii) [1] The laws of physics are the same for all inertial observers OR are the same in all inertial frames of reference.
(b) [1] The time interval measured in the muon's own reference frame OR measured by an observer at rest relative to the muon (where both events occur at the same place). OWTTE
(c) [0] 
(c)(i) [3] Calculation of the Lorentz factor γ = 1/sqrt(1 - 0.80^{2}) = 1.67 (5/3). | Use of t = γt_{0} = 1.67 × 1.8×10^{-6}. | t = 3.0×10^{-6} s.
(c)(ii) [2] Use of s = vt = 0.80 × 3×10^{8} × 3.0×10^{-6}. ECF from (c)(i). | s = 720 m.
(d) [5] The depth of atmosphere passing a muon before it decays is the contracted length L = L_{0}/γ, with L_{0} = 720 m (any other consistent length may be used). | L = 720/1.67 OR 720 × 0.60. | L = 432 m. | Speed of atmosphere v = d/t = 432/1.8×10^{-6}, using the proper time. | v = 2.4×10^{8} m s^{-1} = 0.80c, the same as the speed of the muons in the Earth's frame.
```
changed: setting: particle beam in a laboratory tube -> cosmic-ray muons descending through the atmosphere; laboratory frame -> Earth's frame; tube/channel -> atmosphere; proper time 2.55×10^-8 s -> 1.8×10^-6 s; speed 0.98c -> 0.80c; γ 5 -> 1.67 (5/3); t 1.28×10^-7 s -> 3.0×10^-6 s; distance 37.6 m -> 720 m; contracted length 7.52 m -> 432 m; speed of atmosphere relative to muons 0.98c -> 0.80c (2.4×10^8 m s^-1)
notes: check: corrected after the checks found: the wording is too close to the original: change the setting more; check: the solver also lost marks on part (c)(i), (c)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: Gamma 5/3 at 0.80c is a non-integer, similar in difficulty to the original; context changed to muons in the atmosphere.
