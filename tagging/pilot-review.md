# Pilot review: raw tags

Read each tag next to its question (images are in `site/`). Things to judge: are the concepts the right
size, are the links to the current guide sensible, would the currency rating (see `derive_tags.py`) be
right, and are the part marks correct?

## physics-p1a (5 questions)

### q327 - 2025 nov hl
Image: `site/images/p1a/327.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A cell with negligible internal resistance drives current I1 through a resistor R, which then meets a parallel junction. The branch containing 3R carries I2 and the plain wire branch carries I3. The question asks which current equation is correct.
- Concepts: parallel_circuit_short_circuit, kirchhoff_junction_rule, current_division, series_parallel_resistors
- Context: - | maths: algebra | formulas: V = IR; I1 = I2 + I3
- guide2025: B.5.13 (full, 0.7), B.5.8 (partial, 0.5)
- Notes: The circuit diagram is ambiguous. Treat the stated answer B (I1 = 4I2) as given. This implies the 3R resistor and a wire branch carrying I3 are in parallel with the cell, so I2 = I1/4 follows from the circuit as drawn. Check this against the original paper.

### q392 - 2025 nov sl
Image: `site/images/p1a/392.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Select the correct statement of one of Kepler's laws of planetary motion. The correct one is T² ∝ a³.
- Concepts: kepler_third_law, kepler_laws, orbital_period, elliptical_orbits, equal_areas_law
- Context: planetary orbits | maths: - | formulas: T^2 ∝ a^3
- guide2025: D.1.1 (full, 0.95)

### q132 - 2025 may hl
Image: `site/images/p1a/132.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A transverse wave of period 20 ms has a displacement-distance graph with amplitude 4.0 cm. The question asks for the average speed of a particle over one cycle and the direction of particle motion relative to the wave travel.
- Concepts: transverse_wave, particle_oscillation_average_speed, amplitude, wave_period, particle_vs_wave_direction
- Context: - | maths: arithmetic, graph_gradient_or_area | formulas: average speed = total distance / time; distance per cycle = 4 × amplitude
- guide2025: C.2.1 (full, 0.8), C.2.2 (partial, 0.5), A.1.5 (partial, 0.4)
- Notes: Answer B: distance per cycle = 16 cm over 0.020 s = 8 m/s. Perpendicular motion for a transverse wave.

### q197 - 2025 may sl
Image: `site/images/p1a/197.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: An object starts from rest with acceleration increasing linearly with time (a = t, from the graph). The question asks for its speed at t = 8.0 s.
- Concepts: non_uniform_acceleration, area_under_acceleration_time_graph, velocity_from_acceleration_graph
- Context: - | maths: graph_gradient_or_area, arithmetic | formulas: Δv = area under a-t graph
- guide2025: A.1.7 (full, 0.8), A.1.2 (partial, 0.6)

### q262 - 2025 may sl
Image: `site/images/p1a/262.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Given T^n ∝ R^m for planetary orbits, the question asks for a possible pair of n and m. This is Kepler's third law, T² ∝ R³.
- Concepts: keplers_third_law, orbital_period_radius_relationship, proportionality_powers
- Context: planetary orbit around the Sun | maths: algebra | formulas: T² ∝ R³; T² = 4π²R³/(GM)
- guide2025: D.1.1 (full, 0.9)
- Notes: Answer B (1.0, 1.5) gives T ∝ R^1.5, equivalent to T² ∝ R³.

## physics-p1 (8 questions)

### p1-7 - 2016 may hl
Image: `site/images/p1/7.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A 0.60 kg liquid is heated; a temperature-time graph shows a flat section (boiling) from 10 s to 50 s. Using the latent heat of vaporization of 200 kJ/kg, find the heater power.
- Concepts: specific_latent_heat, power_of_heater, phase_change_plateau, temperature_time_graph
- Context: liquid heated on a heater | maths: arithmetic, graph_gradient_or_area | formulas: Q = mL; P = Q/t
- guide2025: B.1.9 (full, 0.85), B.1.8 (partial, 0.6)
- guide2016: 3.2 (full, 0.9)
- Notes: Heater assumed to supply energy at a constant rate with no losses.

### p1-323 - 2017 nov sl
Image: `site/images/p1/323.png` | difficulty 1 | **partly** (0.5): only partly covered by the current guide
- Summary: For a displacement-time graph, what physical quantity does the area under the graph represent?
- Concepts: displacement_time_graph, area_under_graph, kinematics_graphs
- Context: - | maths: graph_gradient_or_area | formulas: -
- guide2025: A.1.5 (partial, 0.6), A.1.2 (partial, 0.5)
- guide2016: 2.1 (full, 0.85)

### p1-538 - 2018 nov sl
Image: `site/images/p1/538.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A spring compressed by x launches an object at speed v on a frictionless surface. Find the compression needed for the launch speed to be v/2.
- Concepts: elastic_potential_energy, energy_conservation, spring_launch, kinetic_energy
- Context: spring-launched object | maths: algebra | formulas: E = ½kx²; Ek = ½mv²
- guide2025: A.3.8 (full, 0.85), A.3.7 (partial, 0.6)
- guide2016: 2.3 (full, 0.85)

### p1-753 - 2019 nov sl
Image: `site/images/p1/753.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A displacement-distance graph of a transverse wave (f = 25 Hz, v = 100 m/s) is shown with points X (crest), Y (trough) and Z (zero crossing). Students choose the correct statement; the wavelength is 4.0 m, so X to Z is 3λ/4 = 3.0 m.
- Concepts: wave_speed_equation, wavelength_from_graph, phase_of_particles_in_wave, transverse_wave_displacement_graph, particle_velocity_in_wave
- Context: - | maths: arithmetic, graph_gradient_or_area | formulas: v = fλ
- guide2025: C.2.2 (full, 0.85), C.2.1 (partial, 0.5)
- guide2016: 4.3 (full, 0.85)

### p1-917 - 2021 may hl
Image: `site/images/p1/917.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: A particle of fixed energy E meets a barrier. Which changes in particle mass and barrier length raise the probability of quantum tunnelling? Tunnelling probability falls as mass or barrier width increases, so both should decrease.
- Concepts: quantum_tunnelling, tunnelling_probability, barrier_width_dependence, particle_mass_dependence
- Context: - | maths: - | formulas: T ∝ exp(−2κL); κ = √(2m(U−E))/ħ
- guide2025: E.2.5 (none, 0.5)
- guide2016: 12.1 (full, 0.7)
- Notes: Quantum tunnelling was in the 2016 guide (topic 12.1) but is not in the 2025 guide's listed objectives.

### p1-1183 - 2022 may sl
Image: `site/images/p1/1183.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: For a satellite in a circular orbit at constant speed, decide which of three statements about the resultant force are correct: equal to the gravitational force, equal to ma, and equal to the centripetal force. All three are correct.
- Concepts: centripetal_force, circular_orbit, newtons_second_law, gravitational_force, resultant_force
- Context: satellite orbit | maths: - | formulas: F = ma; F = mv²/r; F = GMm/r²
- guide2025: A.2.15 (full, 0.8), D.1.2 (partial, 0.5)
- guide2016: 6.1 (full, 0.7), 6.2 (partial, 0.5)

### p1-1398 - 2023 may sl
Image: `site/images/p1/1398.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: A proposed reaction p + n → p + π0 is given, with the neutral pion made of an up quark and an anti-up quark. The student must identify which conservation law the reaction violates.
- Concepts: baryon_number_conservation, conservation_laws_particle_reactions, quark_composition, charge_conservation, lepton_number, strangeness
- Context: particle collision | maths: arithmetic | formulas: baryon number = (number of quarks − number of antiquarks)/3
- guide2025: E.3.9 (none, 0.3)
- guide2016: 7.3 (full, 0.9)
- Notes: Particle physics (quarks, conservation laws) is in the 2016 guide Topic 7.3 but has been removed from the 2025 guide.

### p1-1613 - 2024 may hl
Image: `site/images/p1/1613.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A square loop of width w is pulled at constant velocity through a magnetic field region of width 2w. The student must choose the graph of induced current against time.
- Concepts: faraday_law, lenz_law, motional_emf, induced_current_in_loop, magnetic_flux_change, current_direction_reversal
- Context: conducting loop moving through a magnetic field region | maths: graph_gradient_or_area | formulas: ε = −NΔΦ/Δt; ε = BvL; I = ε/R
- guide2025: D.4.2 (full, 0.85), D.4.4 (full, 0.8), D.4.3 (partial, 0.6)
- guide2016: 11.2 (full, 0.85), 11.1 (partial, 0.5)
- Notes: Correct answer C: current of one sign while entering, zero while fully inside, opposite sign while leaving.

## physics-p1b (3 questions)

### p1b-14 - 2025 may hl
Image: `site/images/p1b/14_1.png` | difficulty 2 | **partly** (0.43): parts (c)(ii) are not in the current guide
- Summary: In a double-slit experiment with variable slit separation d, the question asks how to reduce the absolute uncertainty in the fringe separation s (measure across many fringes and divide), how the fractional uncertainty in s changes with smaller d, which variable to plot against s for a straight line (1/d), and how to quote λ = 611.089 nm with ±5% uncertainty to appropriate significant figures.
- Concepts: double_slit_interference, fringe_separation, absolute_uncertainty, fractional_uncertainty, linearising_graph, significant_figures, measurement_technique
- Context: Young's double-slit experiment with students measuring fringe spacing | maths: arithmetic, graph_gradient_or_area, uncertainty_propagation | formulas: s = λD/d
- guide2025: C.3.11 (full, 0.8), A.1.1 (none, 0.2)
  - part (a) [2] describe: absolute_uncertainty, measurement_technique -> C.3.11/partial
  - part (b) [2] discuss: fractional_uncertainty, fringe_separation -> C.3.11/partial
  - part (c)(i) [1] state: linearising_graph -> C.3.11/full
  - part (c)(ii) [2] deduce: significant_figures, absolute_uncertainty -> C.3.11/none
- Notes: Mainly the inquiry and uncertainty tools (Tool 3, Inquiry 2) rather than a content objective.

### p1b-22 - 2025 nov hl
Image: `site/images/p1b/22_1.png` | difficulty 2 | **legacy** (0.33): not covered by the current guide
- Summary: A sphere's diameter is measured with a digital caliper that has a zero error of -0.3 mm and a reading of 20.6 mm. The question asks for the corrected diameter, its percentage uncertainty, a way to improve the procedure, and the percentage and absolute uncertainty in density ρ = 6M/(πD³) given M = 54.0 ± 0.2 g.
- Concepts: zero_error, percentage_uncertainty, uncertainty_propagation_powers, density_measurement, digital_caliper, absolute_uncertainty, measurement_technique
- Context: Measuring the density of a metal sphere with a caliper and balance | maths: arithmetic, uncertainty_propagation | formulas: ρ = 6M/(πD³); %Δρ = %ΔM + 3×%ΔD
- guide2025: B.1.2 (partial, 0.5)
  - part (a)(i) [1] calculate: zero_error -> no current link
  - part (a)(ii) [1] calculate: percentage_uncertainty -> no current link
  - part (b) [1] state: measurement_technique, zero_error -> no current link
  - part (c)(i) [2] calculate: uncertainty_propagation_powers -> B.1.2/partial
  - part (c)(ii) [1] state: absolute_uncertainty -> no current link
- Notes: Tests the uncertainty-handling tools (Tool 3) rather than a content topic.

### p1b-30 - 2025 nov sl
Image: `site/images/p1b/30_1.png` | difficulty 2 | **partly** (0.67): parts (d) are not in the current guide
- Summary: Students find a liquid's density from the apparent mass loss of an immersed sphere (buoyancy), then find its viscosity from the terminal velocity of the sphere dropped in the liquid. The question asks about precision, buoyancy force and density, a line of best fit on a position-time graph, how to verify terminal velocity, a viscosity calculation with uncertainty in an appropriate number of significant figures and units, and a conclusion against a literature value.
- Concepts: buoyancy, upthrust, terminal_velocity, viscous_drag, stokes_law, precision_of_instrument, line_of_best_fit, position_time_graph, uncertainty_propagation, significant_figures
- Context: Sphere falling through a liquid to find density and viscosity | maths: arithmetic, graph_gradient_or_area, uncertainty_propagation | formulas: F_b = ρVg; η = (m_air g − ρVg)/(6πr v_t); %uncertainty
- guide2025: A.2.5 (full, 0.8), A.1.9 (partial, 0.6), A.1.5 (partial, 0.4)
  - part (a) [1] state: precision_of_instrument -> no current link
  - part (b) [1] show: buoyancy -> A.2.5/full
  - part (c) [2] calculate: density_measurement, buoyancy -> A.2.5/full
  - part (d) [2] draw: line_of_best_fit, position_time_graph -> A.1.7/partial
  - part (e) [1] outline: terminal_velocity -> A.1.9/full
  - part (f) [4] calculate: stokes_law, uncertainty_propagation, significant_figures -> A.2.5/partial
  - part (g) [1] suggest: accuracy_vs_uncertainty -> no current link
- Notes: Includes practical and uncertainty skills (Tool 3 and Inquiry 3). Stokes' law is given in the question.

## physics-p2 (7 questions)

### p2-5 - 2016 may hl
Image: `site/images/p2/5_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: (a) Outline escape speed. (b) A probe is launched vertically at 3/4 of escape speed from an airless planet of radius R; find the maximum height in terms of R. (c) Suggest the effect of a small frictional force on the speed of a probe in low orbit, given E = -GMm/2r.
- Concepts: escape_speed, gravitational_potential_energy, energy_conservation_in_gravitational_field, orbital_energy, orbital_decay_drag, orbital_speed
- Context: probe launched from a planet / satellite in low orbit | maths: algebra, arithmetic | formulas: v_esc = sqrt(2GM/R); E_p = -GMm/r; E = -GMm/2r; v_orbital = sqrt(GM/r); (1/2)mv^2 - GMm/R = -GMm/r_max
- guide2025: D.1.13 (full, 0.85), D.1.15 (full, 0.8), D.1.7 (partial, 0.6), D.1.14 (partial, 0.5)
- guide2016: 10.2 (full, 0.85), 6.2 (partial, 0.4)
  - part (a) [1] outline: escape_speed -> D.1.13/full
  - part (b) [3] determine: energy_conservation_in_gravitational_field, escape_speed, gravitational_potential_energy -> D.1.13/full, D.1.7/partial
  - part (c) [3] suggest: orbital_decay_drag, orbital_energy, orbital_speed -> D.1.15/full
- Notes: Effect of drag on orbit is explicit in the 2025 guide (D.1.15); in 2016 it falls under the orbital energy part of topic 10.

### p2-119 - 2018 nov sl
Image: `site/images/p2/119_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A pipe open at both ends carries a first-harmonic standing wave, shown as a displacement graph. (a) Describe the motion of an air molecule at X over one cycle. (b) Use f = 120 Hz, L = 1.4 m and density 1.3 kg m^-3 to find K in c = sqrt(K/ρ). (c) A ray diagram shows a wall acting as a plane mirror for EM waves: (i) construct a second ray to show the image position, (ii) outline why the signal intensity varies as the boat moves.
- Concepts: standing_waves_in_pipes, open_pipe_first_harmonic, wave_speed, speed_of_sound, plane_mirror_reflection, image_formation, two_source_interference, path_difference
- Context: open organ pipe; radio waves reflected from a wall received by a boat | maths: algebra, arithmetic | formulas: v = fλ; λ = 2L; K = ρc^2; path difference = nλ
- guide2025: C.4.3 (full, 0.8), C.2.2 (partial, 0.6), C.3.8 (full, 0.6), C.3.2 (partial, 0.5)
- guide2016: 4.5 (full, 0.75), 4.4 (partial, 0.6), 4.3 (partial, 0.5), 9.3 (full, 0.5)
  - part (a) [2] describe: standing_waves_in_pipes, particle_motion_in_standing_wave -> C.4.2/full
  - part (b) [3] determine: open_pipe_first_harmonic, wave_speed, speed_of_sound -> C.4.3/full, C.2.2/partial
  - part (c)(i) [1] other: plane_mirror_reflection, image_formation -> C.3.2/full
  - part (c)(ii) [2] outline: two_source_interference, path_difference -> C.3.9/full, C.3.10/full
- Notes: The expression c = sqrt(K/ρ) is given in the question, so no bulk modulus knowledge is required.

### p2-161 - 2019 nov hl
Image: `site/images/p2/161_1.png` | difficulty 2 | **partly** (0.86): only partly covered by the current guide
- Summary: (a) Outline what 'random' and 'spontaneous' mean for radioactive decay. (b) A stationary uranium-238 nucleus alpha-decays to thorium-234 with 4.27 MeV released. (i) Use the binding energies per nucleon of helium and thorium to calculate the binding energy per nucleon of U-238. (ii) Find the ratio of the alpha particle's kinetic energy to the thorium nucleus's kinetic energy.
- Concepts: random_decay, spontaneous_decay, binding_energy_per_nucleon, alpha_decay, energy_released_in_decay, conservation_of_momentum, kinetic_energy_momentum_relation
- Context: alpha decay of uranium-238 | maths: arithmetic, algebra | formulas: E_k = p^2/2m; BE = binding energy per nucleon × A; energy released = BE(products) - BE(parent); p_alpha = p_Th
- guide2025: E.3.6 (full, 0.85), E.3.2 (full, 0.8), E.3.8 (partial, 0.6), A.3.8 (partial, 0.5), A.2.12 (partial, 0.5)
- guide2016: 7.1 (full, 0.75), 2.2 (partial, 0.5), 7.2 (partial, 0.4)
  - part (a) [2] outline: random_decay, spontaneous_decay -> E.3.6/full
  - part (b)(i) [3] calculate: binding_energy_per_nucleon, energy_released_in_decay, alpha_decay -> E.3.2/full, E.3.3/partial
  - part (b)(ii) [2] calculate: conservation_of_momentum, kinetic_energy_momentum_relation -> A.2.12/partial, A.3.8/partial
- Notes: The question is marked HL but only core content is needed.

### p2-306 - 2023 may hl
Image: `site/images/p2/306_1.png` | difficulty 2 | **partly** (0.72): only partly covered by the current guide
- Summary: A thin transparent coating on a car window reflects light so that one wavelength is missing. Students outline why, find the missing wavelength for given refractive indices and coating thickness, and then deal with the Doppler effect for a car moving away from a listener (why the frequencies differ, and the emitted frequency).
- Concepts: thin_film_interference, destructive_interference, phase_change_on_reflection, path_difference, doppler_effect_sound, moving_source_frequency
- Context: coated car window and a moving car with a loudspeaker | maths: arithmetic, algebra | formulas: 2dn = mλ; f' = f·v/(v ± us)
- guide2025: C.3.10 (partial, 0.5), C.5.5 (full, 0.8)
- guide2016: 9.3 (full, 0.8), 9.5 (full, 0.8)
  - part (a) [2] outline: thin_film_interference, destructive_interference -> C.3.10/partial
  - part (b) [3] determine: thin_film_interference, phase_change_on_reflection -> C.3.10/partial
  - part (c)(i) [2] outline: doppler_effect_sound -> C.5.1/full
  - part (c)(ii) [2] calculate: moving_source_frequency -> C.5.5/full
- Notes: Thin film interference is in 2016 topic 9.3 and is not explicitly in the 2025 guide.

### p2-370 - 2024 may sl
Image: `site/images/p2/370_1.png` | difficulty 2 | **current** (0.93): covered by the current guide
- Summary: State the meaning of half-life, calculate the half-life of tritium from the fall in activity to A0/8 over 37.0 years, and identify nuclide X in D-T fusion. Then show from the binding energies per nucleon that about 18 MeV is released, and outline why mass is not conserved.
- Concepts: half_life, radioactive_decay, nuclear_fusion, nuclear_equations, binding_energy_per_nucleon, energy_released_from_binding_energies, mass_energy_equivalence, mass_defect
- Context: deuterium-tritium fusion | maths: arithmetic, logs_exponentials | formulas: A = A0 e^(−λt); T1/2 = ln2/λ; E = Σ(BE/A × A)products − Σ(BE/A × A)reactants; ΔE = Δmc²
- guide2025: E.3.11 (full, 0.8), E.3.2 (full, 0.8), E.3.4 (full, 0.7), E.5.2 (partial, 0.5)
- guide2016: 7.1 (full, 0.7), 7.2 (full, 0.8), 8.1 (partial, 0.4)
  - part (a) [1] state: half_life -> E.3.11/full
  - part (b) [2] calculate: half_life, radioactive_decay -> E.3.12/full
  - part (c) [1] identify: nuclear_equations, nuclear_fusion -> E.3.8/partial
  - part (d)(i) [2] show: binding_energy_per_nucleon, energy_released_from_binding_energies -> E.3.2/full
  - part (d)(ii) [1] outline: mass_energy_equivalence, mass_defect -> E.3.4/full

### p2-434 - 2025 may sl
Image: `site/images/p2/434_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A stationary radium nucleus undergoes alpha decay to radon. The student identifies the proton number of Rn, shows from the given atomic masses that the energy released is about 5 MeV, and shows that about 98% of it is carried by the alpha particle (using momentum conservation). They then describe two observations of the Geiger-Marsden-Rutherford alpha scattering experiment and outline how it was interpreted.
- Concepts: alpha_decay, nuclear_equation_proton_number, mass_defect, mass_energy_equivalence, momentum_conservation_in_decay, kinetic_energy_from_momentum, geiger_marsden_rutherford_experiment, nuclear_model_of_atom, energy_sharing_in_decay
- Context: radioactive decay of radium and alpha scattering by metal foil | maths: arithmetic, algebra | formulas: E = mc²; 1 u = 931.5 MeV/c²; Ek = p²/2m; p_alpha = p_Rn
- guide2025: E.3.7 (full, 0.8), E.3.2 (full, 0.8), E.3.4 (full, 0.7), A.2.12 (partial, 0.6), E.1.1 (full, 0.9)
  - part (a)(i) [1] identify: alpha_decay, nuclear_equation_proton_number -> E.3.7/full
  - part (a)(ii) [2] show: mass_defect, mass_energy_equivalence -> E.3.2/full, E.3.4/full
  - part (a)(iii) [2] show: momentum_conservation_in_decay, kinetic_energy_from_momentum, energy_sharing_in_decay -> A.2.12/full, A.3.8/partial
  - part (b)(i) [2] describe: geiger_marsden_rutherford_experiment -> E.1.1/full
  - part (b)(ii) [2] outline: nuclear_model_of_atom -> E.1.1/full
- Notes: The nuclear-physics content is common to older and current syllabi. The momentum and energy-sharing step ties to the explosions content in mechanics.

### p2-225 - 2021 nov hl
Image: `site/images/p2/225_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Covers nuclear binding energy: define it, sketch the binding energy per nucleon curve, and mark the most stable region. It then covers beta-minus decay of neutron-rich nuclei, the energy released and KE ratio in Pu-238 alpha decay, the power and decayed power of a Pu-238 spacecraft source, and the effect of moving away from the Sun on photoelectric emission.
- Concepts: binding_energy, binding_energy_per_nucleon_curve, nuclear_stability, beta_minus_decay, alpha_decay_energy_release, momentum_conservation_in_decay, kinetic_energy_ratio_decay_products, radioactive_decay_law, activity, decay_constant
- Context: spacecraft powered by plutonium-238 with solar photoelectric emission | maths: arithmetic, algebra, logs_exponentials, graph_gradient_or_area, estimation | formulas: E = Δm c²; BE = sum of (BE/A × A); p²/2m = KE; A = λN; N = mN_A/M; A = A0 e^(-λt); P = A × E; Emax = hf − Φ
- guide2025: E.3.2 (full, 0.8), E.3.3 (full, 0.8), E.3.21 (full, 0.7), E.3.19 (full, 0.6), E.3.15 (partial, 0.6), E.2.3 (partial, 0.6), A.2.12 (partial, 0.5), C.5.3 (partial, 0.4)
- guide2016: 7.6 (full, 0.5), 12.2 (full, 0.7), 12.1 (full, 0.7), 7.1 (full, 0.6), 2.4 (partial, 0.4)
  - part a(i) [1] state: binding_energy -> E.3.2/full
  - part a(ii) [2] draw: binding_energy_per_nucleon_curve -> E.3.3/full
  - part a(iii) [1] identify: nuclear_stability -> E.3.3/full
  - part a(iv) [1] suggest: beta_minus_decay, nuclear_stability -> E.3.15/full
  - part b(i) [3] show: alpha_decay_energy_release, binding_energy -> E.3.2/full
  - part b(ii) [2] calculate: momentum_conservation_in_decay, kinetic_energy_ratio_decay_products -> A.2.12/full, A.3.8/partial
  - part c(i) [3] estimate: activity, decay_constant, radioactive_power_source -> E.3.21/full
  - part c(ii) [2] estimate: radioactive_decay_law -> E.3.19/full
  - part d(i) [2] explain: photoelectric_effect, doppler_effect_light -> E.2.3/full
  - part d(ii) [2] explain: photoelectric_effect, photon_intensity -> E.2.1/full
- Notes: The mass-energy and decay content maps across both syllabi. The Doppler point is only in the mark scheme notes.

## physics-p3 (7 questions)

### p3-593 - 2024 may sl
Image: `site/images/p3/593_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: On a spacetime diagram showing events A-D, the ct' axis of observer Q and a light path L, the student finds Q's speed from the ct' axis gradient, draws the x' axis, lists the events simultaneous for P, identifies the first event for Q using lines of simultaneity, and explains with 45° light lines why light from A and D reaches Q simultaneously.
- Concepts: spacetime_diagram, worldline_gradient_speed, x_prime_axis_construction, relativity_of_simultaneity, lines_of_simultaneity, light_signals_45_degrees, event_ordering_in_moving_frame, reference_frames
- Context: Two observers in relative motion analysing events on a spacetime diagram | maths: graph_gradient_or_area, arithmetic | formulas: tanθ = v/c; x' axis is the mirror of ct' axis about the light line
- guide2025: A.5.13 (full, 0.8), A.5.12 (full, 0.8), A.5.14 (full, 0.7)
- guide2016: A.3 (full, 0.85), A.2 (partial, 0.4)
  - part (a)(i) [2] determine: worldline_gradient_speed -> A.5.14/full
  - part (a)(ii) [1] draw: x_prime_axis_construction -> A.5.13/full
  - part (b) [1] list: relativity_of_simultaneity -> A.5.12/full
  - part (c) [2] identify: lines_of_simultaneity, event_ordering_in_moving_frame -> A.5.12/full
  - part (d) [2] explain: light_signals_45_degrees, spacetime_diagram -> A.5.13/full
- Notes: Option A SL paper 3 from 2024, under the 2016 guide. In the 2025 guide spacetime diagrams are HL-only content.

### p3-49 - 2016 nov hl
Image: `site/images/p3/49_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A vertically driven mass-spring system, damped by a liquid, is forced at resonance. Explain the amplitude changes before t_A and between t_A and t_B in terms of energy, then sketch the displacement-time curve after the driver is switched off if the system is critically damped.
- Concepts: forced_oscillation_resonance, damping_energy_loss, critical_damping, steady_state_amplitude, energy_input_vs_dissipation
- Context: mass-spring system in liquid driven by a vibrator | maths: graph_gradient_or_area | formulas: -
- guide2025: C.4.4 (full, 0.8), C.4.5 (partial, 0.7), C.4.6 (full, 0.8)
- guide2016: B.4 (full, 0.9), 4.4 (partial, 0.3)
  - part (a)(i) [1] explain: energy_input_vs_dissipation -> C.4.4/full
  - part (a)(ii) [1] explain: steady_state_amplitude, damping_energy_loss -> C.4.5/full
  - part (b) [2] draw: critical_damping -> C.4.6/full
- Notes: Option B Engineering physics (2016 guide) - damped oscillations are now in the core Theme C.

### p3-153 - 2017 nov hl
Image: `site/images/p3/153_1.png` | difficulty 1 | **partly** (0.88): parts (b)(i) are not in the current guide
- Summary: Identify the mechanism by which stars produce light and outline why Jupiter and Vega appear similarly bright. Outline what a constellation is and how stellar parallax is measured, and show that a parallax angle of 0.13 arcsec gives about 25 ly.
- Concepts: nuclear_fusion_in_stars, apparent_brightness, luminosity, constellation, stellar_parallax, parsec_light_year_conversion
- Context: naked-eye observation of Jupiter and Vega | maths: arithmetic | formulas: d(pc) = 1/p(arcsec); b = L/(4πd²); 1 pc = 3.26 ly
- guide2025: E.5.6 (full, 0.8), B.1.16 (partial, 0.7), E.5.2 (partial, 0.7)
- guide2016: D.1 (full, 0.85), D.2 (partial, 0.4)
  - part (a)(i) [1] identify: nuclear_fusion_in_stars -> E.5.2/full
  - part (a)(ii) [2] outline: apparent_brightness, luminosity -> B.1.16/full
  - part (b)(i) [1] outline: constellation -> E.5.6/none
  - part (b)(ii) [2] outline: stellar_parallax -> E.5.6/full
  - part (b)(iii) [2] show: stellar_parallax, parsec_light_year_conversion -> E.5.6/full
- Notes: Constellation definition is in the 2016 D.1 content.

### p3-218 - 2018 may sl
Image: `site/images/p3/218_1.png` | difficulty 2 | **partly** (0.75): parts (b)(iii) are not in the current guide
- Summary: Using the observed spectrum of star X and the hydrogen emission spectrum, suggest it is a main sequence star and show its temperature is about 10000 K using Wien's law. Then use the main-sequence HR diagram to find its luminosity, radius and mass (mass-luminosity relation), and outline why a white dwarf has a stable radius.
- Concepts: absorption_spectra_composition, wien_displacement_law, hr_diagram_main_sequence, stefan_boltzmann_law, mass_luminosity_relation, white_dwarf_electron_degeneracy_pressure, stellar_radius_from_luminosity
- Context: stellar spectrum and star classification | maths: arithmetic, algebra, logs_exponentials, graph_gradient_or_area, estimation | formulas: λmax T = 2.9×10⁻³ m K; L = σAT⁴; L ∝ M^3.5
- guide2025: B.1.17 (full, 0.8), B.1.14 (full, 0.7), E.5.5 (full, 0.8), E.5.7 (partial, 0.6), E.5.1 (partial, 0.5), E.1.6 (partial, 0.6)
- guide2016: D.1 (full, 0.7), D.2 (full, 0.8), D.3 (full, 0.7), D.4 (full, 0.7)
  - part (a)(i) [2] suggest: absorption_spectra_composition, hr_diagram_main_sequence -> E.1.6/full
  - part (a)(ii) [2] show: wien_displacement_law -> B.1.17/full
  - part (b)(i) [1] other: hr_diagram_main_sequence -> E.5.5/full
  - part (b)(ii) [3] determine: stefan_boltzmann_law, stellar_radius_from_luminosity -> E.5.7/full, B.1.14/full
  - part (b)(iii) [2] estimate: mass_luminosity_relation -> E.5.4/partial
  - part (c) [2] outline: white_dwarf_electron_degeneracy_pressure -> E.5.1/partial
- Notes: Mass-luminosity relation is in the 2016 guide (Option D); not in the 2025 guide objectives listed. SL Option D question.

### p3-306 - 2019 may hl
Image: `site/images/p3/306_1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: (a) Explain how a type Ia supernova forms (white dwarf accreting mass up to the Chandrasekhar limit) so that it can serve as a standard candle. (b) Describe the r process in type II supernova nucleosynthesis.
- Concepts: type_ia_supernova, standard_candle, chandrasekhar_limit, white_dwarf_accretion, r_process_neutron_capture, supernova_nucleosynthesis, stellar_evolution
- Context: supernovae and stellar nucleosynthesis | maths: - | formulas: -
- guide2025: E.5.4 (partial, 0.4)
- guide2016: D.3 (full, 0.9)
  - part (a) [3] explain: type_ia_supernova, chandrasekhar_limit, standard_candle -> E.5.4/partial
  - part (b) [2] describe: r_process_neutron_capture, supernova_nucleosynthesis -> E.5.4/none
- Notes: Mostly outside the 2025 guide; the r process is not listed there.

### p3-393 - 2020 nov sl
Image: `site/images/p3/393_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A person on a freely rotating turntable holds a spinning bicycle wheel and flips it over. (a) Explain the direction in which the person-turntable system starts to rotate. (b) Explain the changes to the rotational kinetic energy of the system.
- Concepts: conservation_of_angular_momentum, angular_momentum_vector, rotational_kinetic_energy, work_done_by_person, turntable_gyroscope_demonstration
- Context: person on a turntable holding a spinning bicycle wheel | maths: - | formulas: L = Iω; Ek = Iω²/2
- guide2025: A.4.10 (full, 0.85), A.4.12 (partial, 0.7)
- guide2016: B.1 (full, 0.9)
  - part (a) [3] explain: conservation_of_angular_momentum, angular_momentum_vector -> A.4.10/full
  - part (b) [2] explain: rotational_kinetic_energy, work_done_by_person -> A.4.12/full
- Notes: Set as an SL Option B question in 2016 guide.

### p3-480 - 2023 nov hl
Image: `site/images/p3/480_1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: (a) Construct a ray diagram for an object in front of a concave mirror inside the focal length region [object beyond F, drawn to the left] to show the image. (b) Outline the effect on the magnification when the mirror is moved a large distance away.
- Concepts: concave_mirror_ray_diagram, real_image_formation, magnification, mirror_equation, object_at_large_distance
- Context: spherical converging mirror | maths: algebra | formulas: 1/f = 1/u + 1/v; m = -v/u
- guide2025: C.3.2 (partial, 0.3)
- guide2016: C.1 (full, 0.85)
  - part (a) [2] construct: concave_mirror_ray_diagram, real_image_formation -> C.3.2/none
  - part (b) [2] outline: magnification, object_at_large_distance -> C.3.2/none
- Notes: Curved mirror imaging is not in the 2025 guide.
