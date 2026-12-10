# Pilot review: raw tags

Read each tag next to its question (images are in `site/`). Things to judge: are the concepts the right
size, are the links to the current guide sensible, would the currency rating (see `derive_tags.py`) be
right, and are the part marks correct?

## physics-p1a (5 questions)

### q132 - 2025 may hl
Image: `site/images/p1a/132.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Using a displacement-distance graph of a transverse wave with period 20 ms, find the average speed of a particle over one cycle and its direction of motion relative to the wave travel. The answer is 8 m/s, perpendicular.
- Concepts: transverse_wave, wavelength_from_graph, particle_motion_in_wave, average_speed_over_cycle
- Context: - | maths: graph_gradient_or_area, algebra | formulas: v = fλ; average speed over one period = 4A/T
- guide2025: C.2.1 (full, 0.8), C.2.2 (partial, 0.6), C.1.3 (partial, 0.5)
- guide2016: 4.1 (partial, 0.5), 9.1 (none, 0.3)
- Notes: HL question in a paper 1A set. Speed is taken as average over one cycle, which for SHM is 4A/T.

### q197 - 2025 may sl
Image: `site/images/p1a/197.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: An object starts from rest and has acceleration proportional to time (a = t in SI units). Find its speed at t = 8.0 s, which is 32 m/s.
- Concepts: non_uniform_acceleration, velocity_from_acceleration_time_graph, integration_of_acceleration
- Context: - | maths: graph_gradient_or_area, calculus, algebra | formulas: v = u + ∫a dt; area under a-t graph = change in velocity
- guide2025: A.1.7 (full, 0.8), A.1.2 (partial, 0.6)
- guide2016: 2.1 (full, 0.6)
- Notes: The graph is a straight line through the origin with gradient 1 m s^-3, so a = t.

### q262 - 2025 may sl
Image: `site/images/p1a/262.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Given that T^n is proportional to R^m for a planet's orbit, identify the pair of exponents that matches Kepler's third law. The answer is n = 1.0 and m = 1.5, because T² ∝ R³.
- Concepts: keplers_third_law, orbital_period_distance_relation, proportionality_exponents
- Context: planetary orbit | maths: algebra | formulas: T² ∝ R³; T^n ∝ R^m
- guide2025: D.1.1 (full, 0.9)
- guide2016: D.1 (full, 0.6), 6.2 (partial, 0.4)
- Notes: The answer is written as T^n ∝ R^m; an equivalent form has n = 2 and m = 3, so option B works after taking the square root.

### q327 - 2025 nov hl
Image: `site/images/p1a/327.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Given a circuit with a cell and two parallel branches (a resistor R and a 3R resistor) with currents I1, I2, I3, the question asks which equation relating the currents is correct. The answer is I1 = 4I2, since the voltages across both branches are equal, so I2 = I3/3 and I1 = I2 + I3.
- Concepts: kirchhoff_junction_rule, kirchhoff_voltage_rule, current_division_parallel_resistors
- Context: - | maths: algebra | formulas: I1 = I2 + I3; V = IR
- guide2025: B.5.13 (full, 0.8)
- guide2016: 5.3 (full, 0.6)
- Notes: Paper 1A HL question; the circuit analysis is standard, with Kirchhoff's laws used implicitly.

### q392 - 2025 nov sl
Image: `site/images/p1a/392.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Asks which statement is one of Kepler's laws of orbital motion. The correct statement is that the square of a planet's orbital period is proportional to the cube of the semi-major axis of its orbit (Kepler's third law).
- Concepts: keplers_third_law, orbital_period, semi_major_axis
- Context: planetary orbits | maths: algebra | formulas: T^2 ∝ a^3
- guide2025: D.1.1 (full, 0.95)
- guide2016: 6.2 (partial, 0.3)
- Notes: Option A and D distractors: B is Kepler's second law described incorrectly (equal areas, not arc lengths); D misplaces the Sun at the centre rather than at a focus.

## physics-p1 (8 questions)

### p1-7 - 2016 may hl
Image: `site/images/p1/7.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A 0.60 kg liquid is heated at constant power, and the temperature-time graph shows a flat plateau from 10 s to 50 s. Using the specific latent heat of vaporization, find the heater power.
- Concepts: specific_latent_heat, power_energy_transfer, phase_change
- Context: heating a liquid to boiling | maths: arithmetic, graph_gradient_or_area | formulas: Q = mL; P = E/t
- guide2025: B.1.8 (full, 0.8), B.1.9 (full, 0.8)
- guide2016: 3.1 (partial, 0.5)
- Notes: Flat section of the graph is the phase change at constant temperature, so the energy input over 40 s equals mL. The specific heat of the liquid is not needed.

### p1-323 - 2017 nov sl
Image: `site/images/p1/323.png` | difficulty 1 | **partly** (0.5): only partly covered by the current guide
- Summary: Asks what the area under a displacement-time graph represents. The correct answer is that it has no physical meaning.
- Concepts: displacement_time_graph, graph_area_meaning
- Context: - | maths: graph_gradient_or_area | formulas: -
- guide2025: A.1.2 (partial, 0.6)
- guide2016: 2.1 (partial, 0.6)
- Notes: Area under displacement-time graph has no physical meaning; the gradient gives velocity, and the area under a velocity-time graph gives displacement.

### p1-538 - 2018 nov sl
Image: `site/images/p1/538.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: A spring launches an object on a frictionless surface with speed v after compression x. Find the compression needed to launch it at v/2. Energy conservation gives v proportional to x, so the answer is x/2.
- Concepts: elastic_potential_energy, energy_conservation, kinetic_energy
- Context: spring launcher | maths: algebra | formulas: E_H = k(Δx)²/2; E_k = mv²/2
- guide2025: A.3.8 (full, 0.8), A.3.7 (partial, 0.6)
- guide2016: 2.3 (full, 0.7)
- Notes: Halving v needs a quarter of the energy, so compression is halved (x/2).

### p1-753 - 2019 nov sl
Image: `site/images/p1/753.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Given a transverse wave graph at one instant, with frequency 25 Hz and speed 100 m/s, identify which statement about the wave is correct. The correct answer is C: the horizontal distance between X and Z is 3.0 m.
- Concepts: wave_speed_frequency_wavelength, transverse_wave_displacement_graph, phase_difference
- Context: - | maths: arithmetic, graph_gradient_or_area | formulas: v = fλ
- guide2025: C.2.2 (full, 0.9), C.3.1 (partial, 0.3)
- guide2016: 4.2 (full, 0.6), 4.1 (partial, 0.4)
- Notes: Wavelength read from the graph (crest at λ/4, zero crossing at 3λ/4 so X to Z is 3λ/4 = 3 m with λ = 4 m); X and Y are half a wavelength apart, so not in phase.

### p1-917 - 2021 may hl
Image: `site/images/p1/917.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: Asked which change in particle mass and barrier length increases the probability of quantum tunnelling for fixed particle energy. The correct answer is A: decrease both mass and barrier length.
- Concepts: quantum_tunnelling, transmission_probability, wave_particle_duality
- Context: - | maths: algebra | formulas: T ≈ e^(−2κL); κ = √(2m(U−E))/ħ
- guide2025: E.2.5 (partial, 0.3)
- guide2016: 12.1 (partial, 0.3)
- Notes: Tunnelling probability falls exponentially with barrier length and with particle mass, so decreasing both increases it. Tunnelling is not named explicitly in the current or older guide, so links are only approximate.

### p1-1183 - 2022 may sl
Image: `site/images/p1/1183.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: For a satellite in circular orbit at constant speed, decide which of three statements about the resultant force are correct. The correct answer is D: all three (gravitational attraction, mass times acceleration, and centripetal force) hold.
- Concepts: centripetal_force, gravitational_force_as_centripetal, newton_second_law
- Context: satellite orbit | maths: - | formulas: F = ma; F = mv²/r; F = GMm/r²
- guide2025: A.2.15 (full, 0.8), A.2.6 (partial, 0.6)
- guide2016: 6.1 (full, 0.7), 6.2 (partial, 0.5)
- Notes: The resultant force is the gravitational force, which equals the centripetal force and gives the centripetal acceleration.

### p1-1398 - 2023 may sl
Image: `site/images/p1/1398.png` | difficulty 1 | **legacy** (0.0): not covered by the current guide
- Summary: Identifies which conservation law is violated by the proposed reaction p + n → p + π⁰, where the neutral pion is an up quark and an anti-up quark. The baryon count goes from 2 on the left to 1 on the right.
- Concepts: conservation_laws, baryon_number, quark_composition
- Context: - | maths: - | formulas: -
- guide2025: E.3.5 (none, 0.2)
- guide2016: 7.3 (partial, 0.3)
- Notes: Particle conservation laws (baryon number, strangeness, lepton number) are not explicitly listed in the 2025 guide; the 2016 guide's particle physics content is only loosely matched.

### p1-1613 - 2024 may hl
Image: `site/images/p1/1613.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A square loop of width w moves at constant speed v through a field region of width 2w, and the question asks which graph shows its induced current against time. The answer is a pulse of one sign while entering, zero while fully inside, and an opposite-sign pulse while leaving, each lasting w/v.
- Concepts: faradays_law, lenz_law, motional_emf, magnetic_flux
- Context: - | maths: graph_gradient_or_area | formulas: ε = -NΔΦ/Δt; ε = BvL; Φ = BA cosθ
- guide2025: D.4.2 (full, 0.9), D.4.3 (full, 0.85), D.4.4 (partial, 0.6)
- guide2016: 11.1 (full, 0.7), 11.2 (full, 0.7)
- Notes: Assessed at HL, covering electromagnetic induction (AHL topic in the 2016 guide, additional higher level in the 2025 guide).
