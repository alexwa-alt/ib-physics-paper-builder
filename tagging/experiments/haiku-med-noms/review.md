# Pilot review: raw tags

Read each tag next to its question (images are in `site/`). Things to judge: are the concepts the right
size, are the links to the current guide sensible, would the currency rating (see `derive_tags.py`) be
right, and are the part marks correct?

## physics-p1a (5 questions)

### q132 - 2025 may hl
Image: `site/images/p1a/132.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A transverse wave of period 20 ms has a displacement-distance graph showing a 4.0 cm amplitude and a 20 cm wavelength. Students must find the particle's average speed over one cycle and the direction of particle motion relative to the wave's travel direction.
- Concepts: transverse_wave, wave_speed_v_equals_f_lambda, particle_average_speed_over_cycle, particle_motion_perpendicular_to_wave_direction
- Context: - | maths: arithmetic | formulas: v = fλ; average speed of particle over one cycle = 4A/T
- guide2025: C.2.2 (full, 0.8), C.2.1 (full, 0.85), C.1.3 (partial, 0.5)
- guide2016: 4.1 (full, 0.75), 9.1 (partial, 0.3)
- Notes: The particle's average speed over one cycle is 4 × amplitude / period (16 cm per 20 ms = 8 m/s), not the wave speed (10 m/s), which is the distractor in options C and D. Options A and B differ only in the direction, which is perpendicular for a transverse wave.

### q197 - 2025 may sl
Image: `site/images/p1a/197.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: The graph shows acceleration increasing linearly from zero with time, reaching 10 m s⁻² at t = 10 s. Starting from rest, students must find the speed at t = 8.0 s.
- Concepts: non_uniform_acceleration, velocity_as_area_under_acceleration_time_graph, acceleration_as_rate_of_change_of_velocity, initial_rest_condition
- Context: - | maths: graph_gradient_or_area, algebra, calculus | formulas: a = Δv/Δt; v = ∫a dt; a = kt, so v = kt²/2
- guide2025: A.1.7 (full, 0.8), A.1.2 (full, 0.7), A.1.5 (partial, 0.3)
- guide2016: 2.1 (full, 0.75)
- Notes: Intended answer v = (8.0)²/2 = 32 m s⁻¹. Option C (50) appears to come from using a different area, and option D (64) from using v = at² or a = t²/… rather than v = t²/2.

### q262 - 2025 may sl
Image: `site/images/p1a/262.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Given that a planet's orbital period T and orbital radius R satisfy T^n ∝ R^m, students must choose the pair of constants (n, m) that is consistent with the physics of planetary orbits.
- Concepts: keplers_third_law, orbital_period_radius_proportionality, gravitational_force_providing_centripetal_force
- Context: planetary orbits around the Sun | maths: algebra | formulas: T² ∝ R³ (Kepler's third law); GMm/R² = mv²/R; v = 2πR/T
- guide2025: D.1.1 (full, 0.95), D.1.2 (partial, 0.5)
- guide2016: 6.2 (full, 0.8), 6.1 (partial, 0.4)
- Notes: Kepler's third law gives T² ∝ R³, i.e. T ∝ R^1.5. Only option B (n = 1.0, m = 1.5) matches this. Option C has the correct m but the wrong n, so it is a distractor.

### q327 - 2025 nov hl
Image: `site/images/p1a/327.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A cell with negligible internal resistance drives current through two parallel branches: a resistor R on the left and a resistor 3R in the middle, with the cell's current I1 splitting into I2 and I3. Students must identify which equation relating the branch currents is correct, using the fact that the two branches share the same voltage.
- Concepts: kirchhoffs_current_law, parallel_resistor_current_division, ohms_law, potential_difference_across_parallel_branches
- Context: - | maths: algebra | formulas: I1 = I2 + I3; V = IR; I3 R = I2 (3R)
- guide2025: B.5.13 (full, 0.9), B.5.8 (partial, 0.6)
- guide2016: 5.3 (full, 0.6)
- Notes: Options of this item are equations relating currents; the cell's emf and internal resistance are irrelevant because internal resistance is negligible. Kirchhoff's current law is not named in the current guide, which relies on charge conservation.

### q392 - 2025 nov sl
Image: `site/images/p1a/392.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: The question asks which of four statements correctly expresses one of Kepler's laws of orbital motion. The correct statement is that the square of a planet's orbital period is proportional to the cube of the semi-major axis of its orbit (Kepler's third law).
- Concepts: keplers_third_law, keplers_second_law, keplers_first_law, orbital_period_and_semi_major_axis
- Context: planetary orbits around the Sun | maths: - | formulas: T² ∝ a³
- guide2025: D.1.1 (full, 0.95)
- guide2016: 6.2 (partial, 0.4), D.1 (partial, 0.5)
- Notes: Option B (C) is a correct form of the third law but is worded as proportionality to the cube of the axis, not the square of the period, so the answer is A as worded. Option B describes equal areas (second law) incorrectly as equal arc lengths. Option D is wrong because the Sun is at a focus, not the centre.

## physics-p1 (8 questions)

### p1-7 - 2016 may hl
Image: `site/images/p1/7.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A 0.60 kg liquid sample on a heater has a temperature-time graph with a warming stage, a long flat plateau (phase change), and a final warming stage. Given the specific latent heat of vaporization of 200 kJ kg⁻¹, the question asks for the heater power. The plateau lasts 40 s, during which all the heater energy goes into vaporizing the liquid.
- Concepts: latent_heat_of_vaporization, phase_change_at_constant_temperature, heating_power, energy_equals_power_times_time
- Context: heating a liquid on a heater until it vaporizes | maths: arithmetic, graph_gradient_or_area | formulas: Q = mL; P = E/t
- guide2025: B.1.8 (full, 0.85), B.1.9 (full, 0.9), A.3.9 (partial, 0.6)
- guide2016: 3.2 (full, 0.85), 2.4 (partial, 0.5)
- Notes: The question is labelled HL in the metadata, but the content is core thermal physics and power. The 2016 paper 1 style is a multiple-choice question with a graph.

### p1-323 - 2017 nov sl
Image: `site/images/p1/323.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Asks what physical quantity the area under a displacement-time graph represents. Options are no physical quantity, velocity, acceleration and impulse. The correct idea is that displacement times time has no standard physical meaning.
- Concepts: displacement_time_graph, graphical_interpretation_of_area, velocity_as_gradient_of_displacement_time_graph
- Context: - | maths: graph_gradient_or_area | formulas: v = Δs/Δt; area = s × t
- guide2025: A.1.2 (full, 0.8), A.1.1 (partial, 0.6)
- guide2016: 2.1 (full, 0.8)
- Notes: Standard kinematics recall. The item tests understanding of graph gradients and areas, so the wording of the physics is key.

### p1-538 - 2018 nov sl
Image: `site/images/p1/538.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A spring compressed by distance x launches a block on a frictionless horizontal surface with speed v. The question asks what compression is needed for the block to leave at speed v/2. The answer is x/2, from energy conservation.
- Concepts: elastic_potential_energy, conservation_of_energy, kinetic_energy, spring_launch
- Context: spring launcher on a frictionless horizontal surface | maths: algebra | formulas: E_H = ½kx²; E_k = ½mv²; E_H = E_k
- guide2025: A.3.1 (full, 0.8), A.3.8 (full, 0.9), A.3.7 (partial, 0.5)
- guide2016: 2.4 (full, 0.8), 2.2 (partial, 0.3)
- Notes: Elastic potential energy is taught in the energy topic of the older guide. The proportionality argument (E ∝ x² and E ∝ v²) gives the answer directly.

### p1-753 - 2019 nov sl
Image: `site/images/p1/753.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A transverse travelling wave is shown as a displacement-distance snapshot, with points X, Y and Z marked, at a frequency of 25 Hz and speed of 100 m/s. The question asks which statement about the wave is correct: whether X and Y are in phase, whether the particle velocity at X is maximum, the horizontal distance between X and Z, or whether the particle velocity at Y equals the wave speed.
- Concepts: transverse_wave, wave_speed_frequency_wavelength, phase_difference_along_wave, particle_velocity_vs_wave_speed, reading_displacement_distance_graph
- Context: - | maths: arithmetic, graph_gradient_or_area | formulas: v = fλ
- guide2025: C.2.1 (full, 0.8), C.2.2 (full, 0.9), C.4.2 (partial, 0.4)
- guide2016: 4.2 (full, 0.7), 4.3 (partial, 0.6)
- Notes: Wavelength is 4.0 m, so the horizontal separation X to Z is 0.75λ = 3.0 m. X and Y are half a wavelength apart, so they are in antiphase. Particle velocity at X is zero (at a crest) and the particle velocity at Y is not the wave speed.

### p1-917 - 2021 may hl
Image: `site/images/p1/917.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: A particle of fixed energy E meets a potential barrier and may tunnel through it. The question asks which combination of changes in particle mass and barrier length increases the tunnelling probability.
- Concepts: quantum_tunnelling, tunnelling_probability_dependence_on_mass, tunnelling_probability_dependence_on_barrier_wid, wave_particle_duality
- Context: - | maths: - | formulas: T ≈ exp(−2κL); κ = √(2m(U − E))/ħ
- guide2025: E.2.5 (none, 0.3)
- guide2016: 12.1 (none, 0.3)
- Notes: Tunnelling probability falls exponentially with barrier width and with particle mass. So reducing both mass and barrier length increases the probability, giving option A. Tunnelling is not an explicit objective of the current guide, so coverage is none.

### p1-1183 - 2022 may sl
Image: `site/images/p1/1183.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: A satellite moves in a circular orbit at constant speed. The question asks which of three statements is correct: that the resultant force equals the gravitational force on the satellite, that it equals mass times acceleration, and that it equals the centripetal force.
- Concepts: centripetal_force, gravitational_force_as_centripetal_force, newtons_second_law, uniform_circular_motion, orbital_motion
- Context: satellite orbit | maths: - | formulas: F = ma; F = mv²/r; F = GMm/r²
- guide2025: A.2.14 (full, 0.8), A.2.15 (full, 0.8), A.2.6 (partial, 0.6), D.1.2 (partial, 0.5)
- guide2016: 6.1 (full, 0.8), 6.2 (partial, 0.6)
- Notes: All three statements are correct. In a steady circular orbit the resultant force is the gravitational attraction, which is the centripetal force and gives the satellite its acceleration, so the answer is D.

### p1-1398 - 2023 may sl
Image: `site/images/p1/1398.png` | difficulty 1 | **legacy** (0.0): not covered by the current guide
- Summary: Given the proposed reaction p + n → p + π⁰, where the neutral pion is an up quark and an anti-up quark, identify which conservation law the equation violates from four options: baryon number, charge, lepton number, or strangeness. The answer is baryon number (A): the left side has baryon number 2 and the right side has 1, since a pion is a meson with baryon number 0. Charge, lepton number and strangeness are all conserved.
- Concepts: conservation_laws, baryon_number, charge_conservation, quark_composition, hadron_reactions
- Context: - | maths: - | formulas: -
- guide2025: E.3.1 (none, 0.2)
- guide2016: 7.1 (none, 0.2)
- Notes: Paper 1 multiple-choice question from a 2023 May SL paper. Tests a particle-physics idea that appears only weakly in the current guide's objectives.

### p1-1613 - 2024 may hl
Image: `site/images/p1/1613.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A square wire loop of width w is pulled at constant speed v into, across, and out of a region of uniform magnetic field (into the page) of width 2w. Choose the graph of induced current I against time t. The answer is C: a constant current in one direction while the loop enters (time w/v), zero current while fully inside (time w/v), then a constant current of equal magnitude in the opposite direction while it exits (time w/v).
- Concepts: electromagnetic_induction, faradays_law, motional_emf, lenz_law, flux_change, induced_current_direction
- Context: - | maths: graph_gradient_or_area | formulas: ε = BvL; ε = -NΔΦ/Δt; I = ε/R
- guide2025: D.4.3 (full, 0.85), D.4.2 (partial, 0.6), D.4.4 (partial, 0.6)
- guide2016: 11.1 (full, 0.8)
- Notes: Paper 1 HL multiple-choice question from a 2024 May paper. The loop's motion takes equal time w/v in each phase, which fixes the rectangular shape of the graph.

## physics-p1b (3 questions)

### p1b-14 - 2025 may hl
Image: `site/images/p1b/14_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A double-slit experiment with variable slit separation d measures the fringe spacing s to find the wavelength of monochromatic light. The question asks how to reduce the absolute uncertainty in s, how a smaller d affects the fractional uncertainty in s, which variable to plot against s for a straight line, and how to record λ = 611.089 nm with a ±5% uncertainty to the correct significant figures.
- Concepts: double_slit_interference, fringe_spacing, measurement_uncertainty_reduction, fractional_uncertainty, linearising_graph, significant_figures_and_uncertainty
- Context: laboratory measurement of light wavelength using Young's double slit | maths: algebra, graph_gradient_or_area, uncertainty_propagation, arithmetic | formulas: s = λD/d; percentage uncertainty = (absolute uncertainty / value) × 100
- guide2025: C.3.11 (full, 0.9), C.3.8 (partial, 0.4)
- guide2016: 9.3 (partial, 0.5), 1.2 (full, 0.8)
  - part (a) [2] describe: measurement_uncertainty_reduction -> C.3.11/partial
  - part (b) [2] discuss: fractional_uncertainty, double_slit_interference -> C.3.11/partial
  - part (c)(i) [1] state: linearising_graph, double_slit_interference -> C.3.11/full
  - part (c)(ii) [2] deduce: significant_figures_and_uncertainty, fractional_uncertainty -> C.3.11/partial
- Notes: The absolute uncertainty is about 30.6 nm, quoted to 1 s.f. as 30 nm, so the value is recorded as λ = 610 ± 30 nm (or 611 ± 31 nm if the uncertainty is kept to 2 s.f.). Part (c)(i) requires plotting s against 1/d, since s = λD/d gives a straight line through the origin with gradient λD. The guide2016 code for double-slit interference is uncertain.

### p1b-22 - 2025 nov hl
Image: `site/images/p1b/22_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A digital caliper with a non-zero zero-offset measures the diameter of a metal sphere, and the student computes D and its percentage uncertainty. The question then asks for one procedural improvement, and uses the mass and diameter uncertainties to find the percentage uncertainty in density and state ρ with its absolute uncertainty.
- Concepts: zero_error_correction, measurement_uncertainty_reduction, percentage_uncertainty, uncertainty_propagation_in_density, density
- Context: measuring the density of a metal sphere | maths: arithmetic, uncertainty_propagation, algebra | formulas: ρ = 6M/(πD³); percentage uncertainty in D³ = 3 × percentage uncertainty in D; percentage uncertainty = (absolute uncertainty / value) × 100
- guide2025: B.1.2 (partial, 0.5)
- guide2016: 1.2 (full, 0.9), 1.1 (partial, 0.4)
  - part (a)(i) [1] calculate: zero_error_correction -> no current link
  - part (a)(ii) [1] calculate: percentage_uncertainty -> no current link
  - part (b) [1] state: zero_error_correction, measurement_uncertainty_reduction -> no current link
  - part (c)(i) [2] calculate: uncertainty_propagation_in_density, percentage_uncertainty -> B.1.2/partial
  - part (c)(ii) [1] state: significant_figures_and_uncertainty, density -> B.1.2/partial
- Notes: Caliper reading 20.6 mm with a closed-jaw reading of −0.3 mm means the true diameter is 20.9 mm. Substituting gives ρ ≈ 1.13 × 10⁴ kg m⁻³, consistent with the stated value. The question is in the HL paper but the uncertainty skills are core to the measurement topic.

### p1b-30 - 2025 nov sl
Image: `site/images/p1b/30_1.png` | difficulty 2 | **partly** (0.83): only partly covered by the current guide
- Summary: Students determine the density and viscosity of a liquid using a sphere weighed in air and in the liquid, then drop the sphere through the liquid and measure its terminal velocity. The question asks for the precision of m, the buoyancy force, the liquid density, how to verify terminal velocity from the position-time graph, a line of best fit, the viscosity with its absolute uncertainty, and a conclusion comparing the result with a literature value.
- Concepts: buoyancy, density, viscous_drag, terminal_velocity, stokes_law_viscosity, line_of_best_fit, measurement_precision, percentage_uncertainty, uncertainty_propagation, experimental_conclusion
- Context: falling-sphere viscometer measurement of a liquid | maths: arithmetic, algebra, graph_gradient_or_area, uncertainty_propagation | formulas: F_b = ρVg; F_b = (m_air − m_immersed)g; η = (m_air g − ρVg)/(6π r v_t); ρ = m/V; percentage uncertainty = (absolute uncertainty / value) × 100
- guide2025: A.2.5 (full, 0.9), A.1.9 (partial, 0.6), A.1.2 (partial, 0.5)
- guide2016: 2.2 (partial, 0.6), 2.1 (partial, 0.5), 1.2 (full, 0.8)
  - part (a) [1] state: measurement_precision -> no current link
  - part (b) [1] show: buoyancy -> A.2.5/full
  - part (c) [2] calculate: density, buoyancy -> B.1.2/partial
  - part (d) [2] draw: line_of_best_fit, terminal_velocity -> A.1.9/partial
  - part (e) [1] outline: terminal_velocity, line_of_best_fit -> A.1.9/full
  - part (f) [4] calculate: stokes_law_viscosity, viscous_drag, percentage_uncertainty, uncertainty_propagation -> A.2.5/full
  - part (g) [1] suggest: experimental_conclusion -> no current link
- Notes: Buoyancy ≈ 2.1 × 10⁻³ N. Liquid density ≈ 1.2 × 10³ kg m⁻³. In (f), numerator ≈ 0.01185 N and denominator ≈ 0.0471 N m⁻¹·s (with 6π r v_t), so η ≈ 0.25 Pa s. The v_t uncertainty of 7% gives Δη ≈ 0.02 Pa s, so η = (0.25 ± 0.02) Pa s. The literature value 0.24 Pa s lies within the uncertainty, so the students' value agrees with it. Part (d) is a drawing task, so no single numeric answer is required.

## physics-p2 (4 questions)

### p2-225 - 2021 nov hl
Image: `site/images/p2/225_1.png` | difficulty 3 | **partly** (0.87): only partly covered by the current guide
- Summary: A nuclear physics and photoelectric question on Pu-238 alpha decay. It asks for the definition of binding energy, a BE/A versus A sketch, the most stable region, the decay mode of neutron-rich nuclei, the Q-value of the decay, the ratio of kinetic energies of the products, the decay power of a 33 kg plutonium source at launch and after 7.2 years, and how photoelectron energy and photoelectric current change for a spacecraft receding from the Sun.
- Concepts: binding_energy, binding_energy_per_nucleon, nuclear_stability, beta_minus_decay, alpha_decay, mass_defect_q_value, momentum_conservation_in_decay, radioactive_decay_constant, activity, exponential_decay
- Context: spacecraft radioisotope power source | maths: arithmetic, algebra, estimation, logs_exponentials, graph_gradient_or_area | formulas: BE = (Zm_p + Nm_n - m_nucleus)c^2; Q = (m_initial - m_final)c^2; p_alpha = p_U; E_k = p^2/2m; A = lambda N; N = (m/M) N_A; P = A E; N = N_0 e^(-lambda t); E_max = hf - phi
- guide2025: E.3.2 (full, 0.9), E.3.3 (full, 0.9), E.3.15 (partial, 0.6), E.3.8 (partial, 0.6), E.3.4 (partial, 0.6), E.3.11 (full, 0.8), E.3.21 (full, 0.7), E.2.3 (full, 0.8), C.5.3 (partial, 0.6)
- guide2016: 7.2 (full, 0.6), 7.1 (partial, 0.5), 12.2 (partial, 0.5), 12.1 (full, 0.6), 9.5 (partial, 0.3)
  - part (a)(i) [1] state: binding_energy -> E.3.2/full
  - part (a)(ii) [2] draw: binding_energy_per_nucleon, nuclear_stability -> E.3.3/full
  - part (a)(iii) [1] identify: nuclear_stability -> E.3.3/full
  - part (a)(iv) [1] suggest: beta_minus_decay -> E.3.15/partial
  - part (b)(i) [3] show: q_value_mass_defect, binding_energy_per_nucleon -> E.3.2/full, E.3.4/partial
  - part (b)(ii) [2] calculate: momentum_conservation_in_decay, kinetic_energy_momentum_relation -> A.2.7/partial
  - part (c)(i) [3] estimate: activity, radioactive_decay_constant, mole_and_avogadro_number -> E.3.11/full
  - part (c)(ii) [2] estimate: exponential_decay, activity -> E.3.21/full
  - part (d)(i) [2] other: photoelectric_effect, doppler_effect_light, photon_energy_and_work_function -> E.2.3/full, C.5.3/partial
  - part (d)(ii) [2] other: intensity_inverse_square_law, photoelectric_effect -> E.2.1/partial
- Notes: The question appears in both HL and older-guide content: binding energy, decay and photoelectric effect. Part (c)(ii) uses the decay constant over a small lambda*t, so the fractional drop is small (about 6%). Part (b)(i) gives about 5.5 MeV, which is consistent with 'about 6 MeV'.

### p2-306 - 2023 may hl
Image: `site/images/p2/306_1.png` | difficulty 2 | **partly** (0.72): only partly covered by the current guide
- Summary: A thin-film interference question. A transparent coating on a car window reflects white light; one wavelength is missing from the reflected light, which the student must explain and then calculate from the coating's refractive index and thickness. The second part concerns the Doppler shift of a car's loudspeaker as it moves directly away from a stationary listener, with an explanation of why the driver and listener hear different frequencies and a calculation of the emitted frequency.
- Concepts: thin_film_interference, phase_change_on_reflection, destructive_interference, path_difference, refractive_index, doppler_effect_sound, moving_source
- Context: anti-reflection coating on car window; moving loudspeaker in car | maths: arithmetic, algebra | formulas: 2nt = m lambda (destructive, one phase change); f' = f v/(v + u_s)
- guide2025: C.3.10 (partial, 0.6), C.3.9 (partial, 0.5), C.3.6 (partial, 0.5), C.5.5 (full, 0.8), C.5.2 (partial, 0.5)
- guide2016: 9.3 (partial, 0.4), 4.4 (partial, 0.4), 9.5 (full, 0.4)
  - part (a) [2] outline: thin_film_interference, phase_change_on_reflection, destructive_interference -> C.3.10/partial
  - part (b) [3] determine: thin_film_interference, refractive_index, destructive_interference -> C.3.10/partial, C.3.6/partial
  - part (c)(i) [2] outline: doppler_effect_sound, moving_source -> C.5.5/full, C.5.2/partial
  - part (c)(ii) [2] calculate: doppler_effect_sound, moving_source -> C.5.5/full
- Notes: Thin-film interference is not named explicitly in the current guide; the nearest objectives are the interference conditions and refractive index. The reflection at the top surface (air to coating) involves a phase change of pi, while the reflection at the lower surface (coating n = 1.63 to glass n = 1.52) does not, so the condition for destructive interference is 2nt = m lambda. The first visible missing wavelength is m = 1, giving 466 nm.

### p2-370 - 2024 may sl
Image: `site/images/p2/370_1.png` | difficulty 2 | **current** (0.93): covered by the current guide
- Summary: A question on radioactive decay and nuclear fusion. It asks for the definition of half-life, the half-life of tritium given that the activity falls to A0/8 in 37.0 years, the identity of the product X in the D-T fusion reaction, and the energy released using binding energies per nucleon, with an explanation of why mass is not conserved.
- Concepts: half_life, exponential_decay, nuclear_fusion, binding_energy_per_nucleon, mass_energy_equivalence, mass_defect_q_value, conservation_of_nucleon_number
- Context: deuterium-tritium fusion reactor | maths: arithmetic, algebra, logs_exponentials | formulas: A = A0 (1/2)^(t/T1/2); E = (sum of nucleons x binding energy per nucleon)_products - (reactants); E = mc^2
- guide2025: E.3.11 (full, 0.8), E.3.12 (full, 0.7), E.3.8 (partial, 0.6), E.5.2 (partial, 0.6), E.3.2 (full, 0.8), E.3.4 (full, 0.7)
- guide2016: 7.1 (full, 0.6), 7.2 (full, 0.6), 8.2 (partial, 0.4)
  - part (a) [1] state: half_life -> E.3.11/full
  - part (b) [2] calculate: half_life, exponential_decay -> E.3.12/full
  - part (c) [1] identify: conservation_of_nucleon_number, nuclear_fusion -> E.3.8/partial
  - part (d)(i) [2] show: binding_energy_per_nucleon, mass_defect_q_value -> E.3.2/full
  - part (d)(ii) [1] outline: mass_energy_equivalence, mass_defect_q_value -> E.3.4/full
- Notes: The question is in the core only (SL). The fusion reaction D + T gives helium-4 and a neutron, so X = 4 2 He. The energy released is about 17.6 MeV, which is consistent with 'about 18 MeV'.

### p2-434 - 2025 may sl
Image: `site/images/p2/434_1.png` | difficulty 2 | **partly** (0.89): only partly covered by the current guide
- Summary: Alpha decay of a stationary Ra-226 nucleus into Rn-222 and an alpha particle is analysed. Students identify the daughter proton number, show from atomic masses that the energy released is about 5 MeV, and show that the alpha particle carries about 98% of that energy using momentum conservation. The final parts ask for two Geiger–Marsden observations from the gold-foil scattering experiment and an outline of how they were interpreted to give the nuclear model of the atom.
- Concepts: alpha_decay, nuclear_notation, mass_defect, mass_energy_equivalence, conservation_of_momentum_in_decay, kinetic_energy_sharing_in_decay, rutherford_scattering, nuclear_model_of_atom
- Context: alpha decay of radium-226 and the gold-foil scattering experiment | maths: arithmetic, algebra | formulas: ZX^A notation for nuclides; Δm = mass of parent − (mass of daughter + mass of alpha); E = Δm c² (1 u ≈ 931.5 MeV/c²); p = mv; Ek = p²/2m; Ek_alpha / Ek_total = m_Rn / (m_Rn + m_alpha)
- guide2025: E.1.1 (full, 0.85), E.1.2 (full, 0.8), E.3.2 (full, 0.9), E.3.4 (full, 0.9), E.3.7 (full, 0.85), E.3.8 (partial, 0.6), A.2.7 (partial, 0.7), A.3.8 (partial, 0.6)
- guide2016: 7.1 (full, 0.8), 7.2 (full, 0.8), 2.2 (partial, 0.4)
  - part (a)(i) [1] identify: nuclear_notation -> E.1.2/full
  - part (a)(ii) [2] show: mass_defect, mass_energy_equivalence, alpha_decay -> E.3.2/full, E.3.4/full
  - part (a)(iii) [2] show: conservation_of_momentum_in_decay, kinetic_energy_sharing_in_decay -> A.2.7/partial, A.3.8/partial
  - part (b)(i) [2] describe: rutherford_scattering -> E.1.1/full
  - part (b)(ii) [2] outline: nuclear_model_of_atom, rutherford_scattering -> E.1.1/full
- Notes: The 98% argument uses momentum conservation and Ek = p²/2m, with the Rn recoil mass taken as roughly 222 u against 226 u. Part (b)(ii) requires linking the observations to a small, dense, positive nucleus. The question is set on Paper 2 with 9 marks in total.

## physics-p3 (6 questions)

### p3-153 - 2017 nov hl
Image: `site/images/p3/153_1.png` | difficulty 2 | **partly** (0.88): parts (b)(i) are not in the current guide
- Summary: Two bright objects, Jupiter and Vega, appear equally bright from Earth. Part (a) asks for the energy-production mechanism in stars and why their apparent brightnesses are similar. Part (b) asks what a constellation is, how stellar parallax is measured, and asks the student to show that a parallax of 0.13 arcsec gives a distance of about 25 ly.
- Concepts: stellar_fusion, apparent_brightness, luminosity_vs_brightness, constellation, stellar_parallax, parsec_distance, unit_conversion_parsec_to_light_year
- Context: observing bright objects in the night sky | maths: arithmetic, estimation | formulas: d (parsec) = 1 / p (arcsec); 1 pc = 3.26 ly; b = L / (4πd²)
- guide2025: E.5.2 (full, 0.9), B.1.16 (full, 0.8), E.5.6 (full, 0.9)
- guide2016: D.1 (partial, 0.35), D.2 (partial, 0.3)
  - part (a)(i) [1] identify: stellar_fusion -> E.5.2/full
  - part (a)(ii) [2] outline: apparent_brightness, luminosity_vs_brightness, inverse_square_law -> B.1.16/full
  - part (b)(i) [1] outline: constellation -> E.5.5/none
  - part (b)(ii) [2] outline: stellar_parallax, parallax_method -> E.5.6/full
  - part (b)(iii) [2] show: parsec_distance, unit_conversion_parsec_to_light_year, stellar_parallax -> E.5.6/full
- Notes: The question is from Option D (Astrophysics) of the 2017 guide. The 2025 guide puts the same content in E.5 and B.1. The constellation part has no direct 2025 objective. Option codes are approximate.

### p3-218 - 2018 may sl
Image: `site/images/p3/218_1.png` | difficulty 3 | **partly** (0.83): only partly covered by the current guide
- Summary: Star X's spectrum is compared with the hydrogen emission spectrum to suggest it is a main-sequence star. The student uses Wien's law to show its temperature is about 10000 K, reads its luminosity from an HR diagram, and estimates its radius and mass in solar units. Finally, the student outlines why a white dwarf's radius stabilises.
- Concepts: absorption_spectrum_composition, main_sequence_star, wiens_displacement_law, hr_diagram, stefan_boltzmann_law, stellar_radius_from_luminosity, mass_luminosity_relation, white_dwarf_stability, electron_degeneracy_pressure
- Context: stellar spectrum and HR diagram analysis of star X | maths: arithmetic, algebra, logs_exponentials, estimation | formulas: λmax T = 2.9 × 10⁻³ m K; L = 4πR²σT⁴; L ∝ M^3.5 (main sequence)
- guide2025: B.1.17 (full, 0.9), B.1.14 (full, 0.75), E.5.5 (full, 0.85), E.5.7 (full, 0.9), E.5.1 (partial, 0.6), E.1.6 (partial, 0.6)
- guide2016: D.1 (partial, 0.3), D.2 (partial, 0.3)
  - part (a)(i) [2] suggest: absorption_spectrum_composition, main_sequence_star -> E.1.6/full, E.5.5/full
  - part (a)(ii) [2] show: wiens_displacement_law -> B.1.17/full
  - part (b)(i) [1] other: hr_diagram, luminosity_vs_brightness -> E.5.5/full
  - part (b)(ii) [3] determine: stefan_boltzmann_law, stellar_radius_from_luminosity -> E.5.7/full, B.1.14/full
  - part (b)(iii) [2] estimate: mass_luminosity_relation -> E.5.4/partial
  - part (c) [2] outline: white_dwarf_stability, electron_degeneracy_pressure -> E.5.1/partial, E.5.4/partial
- Notes: The question is from Option D (Astrophysics) of the 2018 May SL paper. Reading the graphs gives approximate values, so the answers are estimates. The mass estimate uses the approximate main-sequence mass-luminosity relation. The white-dwarf part needs electron degeneracy pressure, which is not explicitly named in the 2025 SL objectives, so the coverage is partial.

### p3-306 - 2019 may hl
Image: `site/images/p3/306_1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: Explains how a type Ia supernova forms in a binary system so that it can serve as a standard candle, then describes the r-process of neutron capture that produces heavy elements in type II supernova nucleosynthesis.
- Concepts: type_ia_supernova, white_dwarf_accretion, chandrasekhar_limit, standard_candle, r_process_nucleosynthesis, neutron_capture, beta_decay
- Context: binary star systems and supernova cosmology | maths: - | formulas: -
  - part (a) [3] explain: type_ia_supernova, white_dwarf_accretion, chandrasekhar_limit, standard_candle -> E.5.4/partial, E.5.1/none
  - part (b) [2] describe: r_process_nucleosynthesis, neutron_capture, beta_decay -> E.3.8/partial, E.3.15/partial
- Notes: The option D guide was used for this 2019 paper, so the 2016 guide is the relevant one. Option D topic numbers are recalled and should be verified. Nucleosynthesis and standard candles are largely outside the current guide.

### p3-393 - 2020 nov sl
Image: `site/images/p3/393_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Explains the direction a person-turntable system rotates when a spinning bicycle wheel is flipped, using conservation of angular momentum. Then explains how the rotational kinetic energy of the system changes.
- Concepts: conservation_of_angular_momentum, angular_momentum_of_spinning_wheel, rotational_kinetic_energy, internal_work_by_person
- Context: turntable and spinning bicycle wheel demonstration | maths: - | formulas: L = Iω; E_k = Iω²/2 = L²/2I
  - part (a) [3] explain: conservation_of_angular_momentum, angular_momentum_of_spinning_wheel -> A.4.10/full, A.4.9/full
  - part (b) [2] explain: rotational_kinetic_energy, internal_work_by_person -> A.4.12/full, A.3.2/partial
- Notes: Angular momentum conservation for this system is a HL idea (A.4) in the current guide, though the question is at SL level under the older option B. The initial state has a non-zero wheel angular momentum, so the turntable must acquire 2Iω in the direction of the original spin, which is anticlockwise from above.

### p3-480 - 2023 nov hl
Image: `site/images/p3/480_1.png` | difficulty 1 | **legacy** (0.0): not covered by the current guide
- Summary: Constructs a ray diagram for an object in front of a converging mirror, then outlines how the magnification changes when the mirror is moved a large distance away from the object.
- Concepts: converging_mirror_ray_diagram, focal_point, image_formation, magnification, object_distance_effect
- Context: concave mirror imaging | maths: - | formulas: m = v/u; 1/f = 1/u + 1/v; m = f/(u − f)
  - part (a) [2] construct: converging_mirror_ray_diagram, focal_point, image_formation -> C.3.1/partial, C.3.2/partial
  - part (b) [2] outline: magnification, object_distance_effect, focal_point -> C.3.1/none
- Notes: Mirror imaging belongs to the older Option C (Imaging). The current guide has no direct mirror-imaging objective, so the links are mainly to wave-optics basics. The expected answer for (b): as the object distance u grows large, the magnification m = f/(u − f) tends to zero, so the image becomes smaller, real and inverted, and forms close to F.

### p3-593 - 2024 may sl
Image: `site/images/p3/593_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Using a spacetime diagram drawn in observer P's frame, students determine observer Q's speed from the slope of the ct′ axis, draw the x′ axis, list events simultaneous for P, identify which event occurs first for Q, and explain why light from events A and D reaches Q simultaneously. The diagram shows events A, B, C and D, the ct′ axis of Q, and a light path L at 45°.
- Concepts: spacetime_diagram, lorentz_transformation_of_axes, relativity_of_simultaneity, speed_from_spacetime_slope, light_postulate_constant_speed, simultaneity_in_different_frames, light_signal_reception
- Context: - | maths: graph_gradient_or_area, algebra | formulas: tanθ = v/c (ct′ axis at ct/x = c/v); ct′ = γ(ct − vx/c²); x′ = γ(x − vt)
- guide2025: A.5.13 (full, 0.9), A.5.14 (full, 0.85), A.5.12 (full, 0.85), A.5.5 (partial, 0.5), A.5.1 (partial, 0.4)
- guide2016: A.3 (full, 0.5), A.1 (partial, 0.4), A.2 (partial, 0.35)
  - part (a)(i) [2] determine: speed_from_spacetime_slope -> A.5.14/full
  - part (a)(ii) [1] draw: lorentz_transformation_of_axes -> A.5.13/full
  - part (b) [1] list: relativity_of_simultaneity -> A.5.12/full
  - part (c) [2] identify: relativity_of_simultaneity, simultaneity_in_different_frames -> A.5.12/full
  - part (d) [2] explain: light_signal_reception, light_postulate_constant_speed -> A.5.5/partial, A.5.13/full
- Notes: Option A, paper 3, 8 marks in total: (a)(i) 2, (a)(ii) 1, (b) 1, (c) 2, (d) 2. The speed of Q is about 0.6c, read from the ct′ axis slope (about c/v ≈ 1.7). The x′ axis is the reflection of ct′ in the light line, so it has slope v/c ≈ 0.6 through the origin. Simultaneous events for P are A and D (same ct). First event for Q is C, the lowest ct′ value on projection parallel to the x′ axis. Light from A and D reaches Q's worldline at the same ct′ because the two events are equidistant from Q in its frame. The guide2016 codes are approximate, since the older Option A topic numbering is not given in the provided list.
