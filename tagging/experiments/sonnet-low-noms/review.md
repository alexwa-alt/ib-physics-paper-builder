# Pilot review: raw tags

Read each tag next to its question (images are in `site/`). Things to judge: are the concepts the right
size, are the links to the current guide sensible, would the currency rating (see `derive_tags.py`) be
right, and are the part marks correct?

## physics-p1a (5 questions)

### q132 - 2025 may hl
Image: `site/images/p1a/132.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A transverse wave of period 20 ms has a displacement-distance graph with amplitude 4.0 cm. Find the average speed of a particle over one cycle and the direction of particle motion relative to the wave travel.
- Concepts: transverse_wave, particle_oscillation_speed, amplitude, wave_period, average_speed
- Context: - | maths: arithmetic, graph_gradient_or_area | formulas: average speed = distance/time; distance per cycle = 4A
- guide2025: C.2.1 (full, 0.8), C.2.2 (partial, 0.5)
- guide2016: 4.2 (full, 0.8)
- Notes: The particle travels 4 × 4 cm = 16 cm in 20 ms, which is 8 m/s. The wave speed, by contrast, is 20 cm per 20 ms = 10 m/s.

### q197 - 2025 may sl
Image: `site/images/p1a/197.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: A graph shows acceleration increasing linearly with time (a = t) for an object starting at rest. Find its speed at t = 8.0 s.
- Concepts: acceleration_time_graph, area_under_graph, non_uniform_acceleration, change_in_velocity
- Context: - | maths: graph_gradient_or_area, arithmetic | formulas: Δv = area under a-t graph
- guide2025: A.1.7 (full, 0.8), A.1.2 (partial, 0.5)
- guide2016: 2.1 (full, 0.8)

### q262 - 2025 may sl
Image: `site/images/p1a/262.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Given T^n ∝ R^m for planetary orbits, choose a possible pair of values for n and m. This is Kepler's third law, T² ∝ R³, so the possible pair is n = 2.0, m = 3.0, equivalent to n = 1.0, m = 1.5.
- Concepts: keplers_third_law, orbital_period, proportionality, power_laws
- Context: planetary orbits around the Sun | maths: algebra | formulas: T² ∝ R³; T² = 4π²R³/(GM)
- guide2025: D.1.1 (full, 0.9)
- guide2016: 6.2 (partial, 0.6)
- Notes: The correct answer is B, since T ∝ R^1.5 is the same as T² ∝ R³.

### q327 - 2025 nov hl
Image: `site/images/p1a/327.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A cell with negligible internal resistance drives current I1 through resistor R in series with the node; at the node the current splits into I2 through 3R and I3 through a plain wire (short circuit). Choose the correct current relationship. [Circuit diagram: R in the top branch, 3R in the middle vertical branch, a wire on the left carrying I3, and a cell on the right.]
- Concepts: kirchhoff_current_law, short_circuit, parallel_circuit, ohms_law, resistors_in_series_parallel
- Context: - | maths: algebra | formulas: V = IR; sum of currents at a junction = 0
- guide2025: B.5.13 (full, 0.7), B.5.8 (partial, 0.5)
- guide2016: 5.2 (full, 0.7)
- Notes: The question reads oddly: the left wire is a short circuit, so I1 = I2 + I3. The given key B (I1 = 4I2) is consistent if the potential difference across 3R is the cell emf and the potential difference across R is 3 times that across 3R. This depends on how the diagram is interpreted.

### q392 - 2025 nov sl
Image: `site/images/p1a/392.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Identify which statement correctly states one of Kepler's laws of orbital motion.
- Concepts: kepler_third_law, kepler_laws, orbital_period, semi_major_axis
- Context: planetary orbits | maths: - | formulas: T^2 ∝ r^3
- guide2025: D.1.1 (full, 0.95)
- guide2016: 6.2 (partial, 0.5)
- Notes: Kepler's laws are stated explicitly in the 2025 guide; in the 2016 guide they are less prominent.

## physics-p1 (8 questions)

### p1-7 - 2016 may hl
Image: `site/images/p1/7.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A 0.60 kg liquid is heated; the temperature-time graph shows a plateau from 10 s to 50 s during vaporization. With L = 200 kJ/kg, find the heater power.
- Concepts: specific_latent_heat, heating_curve, power_from_energy_transfer, phase_change_plateau
- Context: heating a liquid to boiling | maths: arithmetic, graph_gradient_or_area | formulas: Q = mL; P = Q/t
- guide2025: B.1.9 (full, 0.9), A.3.9 (partial, 0.4)
- guide2016: 3.2 (full, 0.9)

### p1-323 - 2017 nov sl
Image: `site/images/p1/323.png` | difficulty 1 | **partly** (0.5): only partly covered by the current guide
- Summary: A displacement-time graph is given; what physical quantity does the area under it represent?
- Concepts: displacement_time_graph, area_under_graph, kinematic_graphs
- Context: - | maths: graph_gradient_or_area | formulas: v = Δs/Δt
- guide2025: A.1.5 (partial, 0.6)
- guide2016: 2.1 (full, 0.85)

### p1-538 - 2018 nov sl
Image: `site/images/p1/538.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A compressed spring launches an object on a frictionless surface, giving speed v for compression x. What compression gives speed v/2?
- Concepts: elastic_potential_energy, energy_conservation, spring_launch, proportionality_reasoning
- Context: spring launcher | maths: algebra | formulas: E = kx²/2; Ek = mv²/2
- guide2025: A.3.8 (full, 0.9), A.3.7 (partial, 0.6)
- guide2016: 2.3 (full, 0.9)

### p1-753 - 2019 nov sl
Image: `site/images/p1/753.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A displacement-distance graph of a transverse wave (f = 25 Hz, v = 100 m/s) is given, with points X (crest), Y (trough) and Z (zero crossing). The student chooses the correct statement about phase, particle velocity and the horizontal separation of X and Z.
- Concepts: transverse_wave, wave_equation, wavelength_from_graph, phase_difference, particle_velocity_in_wave
- Context: - | maths: arithmetic, graph_gradient_or_area | formulas: v = f λ
- guide2025: C.2.2 (full, 0.85), C.2.1 (partial, 0.5)
- guide2016: 4.3 (full, 0.85), 4.2 (partial, 0.4)

### p1-917 - 2021 may hl
Image: `site/images/p1/917.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: Which change in particle mass and barrier length increases the probability of a particle of fixed energy tunnelling through a barrier? A lower mass and shorter barrier increase the probability.
- Concepts: quantum_tunnelling, tunnelling_probability, barrier_width, particle_mass_dependence
- Context: quantum tunnelling | maths: - | formulas: T ∝ e^(−2κL), κ = √(2m(U−E))/ħ
- guide2025: E.2.5 (partial, 0.4)
- guide2016: 12.1 (full, 0.8)
- Notes: Tunnelling is not explicit in the 2025 guide.

### p1-1183 - 2022 may sl
Image: `site/images/p1/1183.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: For a satellite in a circular orbit at constant speed, decide which of three statements about the resultant force are correct: it equals the gravitational force, equals ma, and equals the centripetal force.
- Concepts: centripetal_force, circular_orbit, resultant_force, newton_second_law, gravitational_force
- Context: satellite orbiting Earth | maths: - | formulas: F = ma, F = mv²/r, F = GMm/r²
- guide2025: A.2.15 (full, 0.8), D.1.2 (partial, 0.5)
- guide2016: 6.1 (full, 0.8), 6.2 (partial, 0.5)

### p1-1398 - 2023 may sl
Image: `site/images/p1/1398.png` | difficulty 1 | **legacy** (0.0): not covered by the current guide
- Summary: A proposed reaction p + n → p + π0 is given, with the π0 made of an up quark and an anti-up quark. The student must decide which conservation law is violated.
- Concepts: baryon_number_conservation, conservation_laws_particle_reactions, quark_composition, hadrons_mesons_baryons
- Context: particle collision | maths: arithmetic | formulas: -
- guide2025: E.3.5 (none, 0.4)
- guide2016: 7.3 (full, 0.9)
- Notes: Particle physics and the standard model were removed from the 2025 guide.

### p1-1613 - 2024 may hl
Image: `site/images/p1/1613.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A square loop of width w is pulled at constant velocity through a magnetic field region of width 2w. The student chooses the graph of induced current against time.
- Concepts: faraday_law, lenz_law, motional_emf, induced_current_graph, magnetic_flux_change
- Context: wire loop moving through a magnetic field region | maths: graph_gradient_or_area | formulas: emf = -NΔΦ/Δt; emf = BvL
- guide2025: D.4.2 (full, 0.85), D.4.4 (partial, 0.7)
- guide2016: 11.1 (full, 0.9)

## physics-p2 (6 questions)

### p2-5 - 2016 may hl
Image: `site/images/p2/5_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Outline escape speed; find the maximum height reached by a probe launched at 3/4 of escape speed from a planet's surface; suggest how a small frictional force affects the speed of a probe in low orbit, using E = -GMm/2r.
- Concepts: escape_speed, gravitational_potential_energy, energy_conservation_in_gravity, orbital_energy, atmospheric_drag_on_satellite, orbital_speed
- Context: probe launched from a planet; satellite in low orbit | maths: algebra, arithmetic | formulas: v_esc = sqrt(2GM/R); Ep = -GMm/r; E = -GMm/2r; v_orbital = sqrt(GM/r)
- guide2025: D.1.13 (full, 0.8), D.1.7 (partial, 0.6), D.1.15 (full, 0.8)
- guide2016: 10.2 (full, 0.85)
  - part (a) [1] outline: escape_speed -> D.1.13/full
  - part (b) [3] determine: energy_conservation_in_gravity, escape_speed -> D.1.7/full
  - part (c) [3] suggest: atmospheric_drag_on_satellite, orbital_energy -> D.1.15/full

### p2-119 - 2018 nov sl
Image: `site/images/p2/119_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: For a first-harmonic standing wave in a pipe open at both ends: describe the motion of an air molecule at X over one cycle; find the constant K in c = sqrt(K/rho) from f = 120 Hz, L = 1.4 m and rho = 1.3 kg/m^3; and (c) use a second ray to show the image position of a plane mirror, then explain intensity fluctuations as a boat moves (interference between direct and reflected waves).
- Concepts: standing_waves_in_pipes, open_pipe_fundamental, speed_of_sound, plane_mirror_image, two_source_interference, displacement_node_antinode
- Context: open pipe; boat detecting radio waves reflected from a wall | maths: algebra, arithmetic | formulas: c = f*lambda; lambda = 2L; c = sqrt(K/rho)
- guide2025: C.4.3 (full, 0.8), C.3.8 (partial, 0.6), C.3.2 (partial, 0.5)
- guide2016: 4.5 (full, 0.8), 4.4 (partial, 0.6)
  - part (a) [2] describe: displacement_node_antinode, standing_waves_in_pipes -> C.4.2/full
  - part (b) [3] determine: open_pipe_fundamental, speed_of_sound -> C.4.3/full
  - part (c)(i) [1] other: plane_mirror_image -> C.3.2/full
  - part (c)(ii) [2] outline: two_source_interference -> C.3.9/full

### p2-161 - 2019 nov hl
Image: `site/images/p2/161_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Outline the terms random and spontaneous for radioactive decay; for U-238 alpha decay to Th-234 with the given energy release and binding energies per nucleon, calculate the binding energy per nucleon of U-238 and the ratio of alpha to thorium kinetic energy.
- Concepts: random_spontaneous_decay, binding_energy_per_nucleon, alpha_decay_energy, momentum_conservation_in_decay, kinetic_energy_ratio
- Context: alpha decay of uranium-238 | maths: arithmetic, algebra | formulas: BE = Σ(binding energies of products) - Q; Ek = p^2/2m; p_alpha = p_Th
- guide2025: E.3.6 (full, 0.85), E.3.2 (full, 0.7), A.2.12 (partial, 0.5)
- guide2016: 7.1 (full, 0.7), 2.4 (partial, 0.5)
  - part (a) [2] outline: random_spontaneous_decay -> E.3.6/full
  - part (b)(i) [3] calculate: binding_energy_per_nucleon, alpha_decay_energy -> E.3.2/full
  - part (b)(ii) [2] calculate: momentum_conservation_in_decay, kinetic_energy_ratio -> A.2.12/full

### p2-225 - 2021 nov hl
Image: `site/images/p2/225_1.png` | difficulty 3 | **current** (1.0): covered by the current guide
- Summary: Multi-part nuclear and quantum question. It covers binding energy and the BE/A curve, the likely decay of neutron-rich nuclei, energy release and kinetic energy ratio in Pu-238 alpha decay, power and decay of a Pu-238 source on a spacecraft, and photoelectric effect for a receding spacecraft.
- Concepts: binding_energy, binding_energy_per_nucleon_curve, nuclear_stability, beta_minus_decay, alpha_decay_energy_release, momentum_conservation_decay, decay_constant, activity_decay_law, radioisotope_power, photoelectric_effect
- Context: radioisotope power source on a spacecraft | maths: arithmetic, algebra, logs_exponentials, graph_gradient_or_area, estimation | formulas: E = BE_products - BE_reactants; p_alpha = p_U; Ek = p²/2m; A = λN; N = N0 e^(-λt); P = A × E; Emax = hf - Φ
- guide2025: E.3.3 (full, 0.8), E.3.21 (full, 0.7), E.2.3 (partial, 0.6), E.3.15 (partial, 0.5), A.2.12 (partial, 0.4)
- guide2016: 7.1 (partial, 0.5), 12.2 (full, 0.8), 12.1 (full, 0.7), 2.4 (partial, 0.4)
  - part (a)(i) [1] state: binding_energy -> E.3.2/full
  - part (a)(ii) [2] draw: binding_energy_per_nucleon_curve -> E.3.3/full
  - part (a)(iii) [1] identify: nuclear_stability -> E.3.3/full
  - part (a)(iv) [1] suggest: beta_minus_decay -> E.3.15/full
  - part (b)(i) [3] show: alpha_decay_energy_release, binding_energy -> E.3.2/full
  - part (b)(ii) [2] calculate: momentum_conservation_decay -> A.2.12/full
  - part (c)(i) [3] estimate: decay_constant, radioisotope_power -> E.3.21/full
  - part (c)(ii) [2] estimate: activity_decay_law -> E.3.19/full
  - part (d)(i) [2] explain: photoelectric_effect, doppler_redshift -> E.2.3/full
  - part (d)(ii) [2] explain: photon_intensity, photoelectric_effect -> E.2.3/full
- Notes: Part (d) requires linking Doppler redshift to photon energy; the asked effect is on photoelectron energy and the rate of charge emission.

### p2-306 - 2023 may hl
Image: `site/images/p2/306_1.png` | difficulty 3 | **partly** (0.72): only partly covered by the current guide
- Summary: A thin coating on a window reflects white light with one wavelength missing. Students outline why (destructive thin-film interference), determine the missing wavelength given n values and thickness, then explain and calculate the Doppler shift for a car moving away emitting a note heard at 410 Hz.
- Concepts: thin_film_interference, phase_change_on_reflection, path_difference, destructive_interference, doppler_effect_sound, moving_source
- Context: coated car window and moving car with loudspeaker | maths: arithmetic, algebra | formulas: 2nt = (m+1/2)λ or 2nt = mλ; f' = f v/(v+us)
- guide2025: C.3.10 (partial, 0.5), C.5.5 (full, 0.9)
- guide2016: 9.3 (full, 0.5), 4.5 (partial, 0.4), 9.5 (full, 0.9)
  - part (a) [2] outline: thin_film_interference, destructive_interference -> C.3.10/partial
  - part (b) [3] determine: thin_film_interference, phase_change_on_reflection, path_difference -> C.3.10/partial
  - part (c)(i) [2] outline: doppler_effect_sound -> C.5.1/full
  - part (c)(ii) [2] calculate: doppler_effect_sound, moving_source -> C.5.5/full
- Notes: Thin film interference was in the 2016 guide's AHL wave phenomena but is not explicit in the 2025 guide.

### p2-370 - 2024 may sl
Image: `site/images/p2/370_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Define half-life, calculate the half-life of tritium from activity falling to 1/8 in 37.0 years, identify nuclide X in D-T fusion, show the energy released is about 18 MeV from binding energies per nucleon, and outline why mass is not conserved.
- Concepts: half_life, radioactive_decay, nuclear_fusion, nuclear_equations, binding_energy_per_nucleon, mass_energy_equivalence, mass_defect
- Context: deuterium-tritium fusion | maths: arithmetic | formulas: E = Σ BE(products) - Σ BE(reactants); A = A0 (1/2)^(t/T½); E = mc²
- guide2025: E.3.11 (full, 0.8), E.3.12 (full, 0.8), E.3.2 (full, 0.8), E.3.4 (full, 0.7), E.5.2 (partial, 0.5)
- guide2016: 7.1 (full, 0.7), 7.2 (full, 0.8), 8.1 (partial, 0.3)
  - part (a) [1] state: half_life -> E.3.11/full
  - part (b) [2] calculate: half_life -> E.3.12/full
  - part (c) [1] identify: nuclear_equations -> E.1.2/full
  - part (d)(i) [2] show: binding_energy_per_nucleon, nuclear_fusion -> E.3.2/full
  - part (d)(ii) [1] outline: mass_defect, mass_energy_equivalence -> E.3.4/full

## physics-p3 (7 questions)

### p3-49 - 2016 nov hl
Image: `site/images/p3/49_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A mass-spring system in a liquid is driven vertically at resonance, and a displacement-time graph shows the amplitude growing until t_A and then staying constant until t_B. Explain the amplitude in each interval in terms of energy, then sketch the critically damped motion after the vibrator is switched off.
- Concepts: forced_oscillations, resonance, damping, critical_damping, energy_input_vs_dissipation, amplitude_growth
- Context: mass-spring system damped by a liquid, driven by a vibrator | maths: graph_gradient_or_area | formulas: -
- guide2025: C.4.4 (full, 0.8), C.4.6 (full, 0.8), C.4.5 (partial, 0.5)
- guide2016: B.4 (full, 0.9), 4.4 (none, 0.3)
  - part (a)(i) [1] explain: energy_input_vs_dissipation, amplitude_growth -> C.4.4/full
  - part (a)(ii) [1] explain: energy_input_vs_dissipation, damping -> C.4.5/full
  - part (b) [2] draw: critical_damping -> C.4.6/full
- Notes: Option B Engineering physics (2016 guide); content now sits in Theme C.4.

### p3-153 - 2017 nov hl
Image: `site/images/p3/153_1.png` | difficulty 1 | **partly** (0.75): parts (b)(i) are not in the current guide
- Summary: Jupiter and Vega appear similarly bright. Identify how stars produce light, outline why the apparent brightnesses are similar, outline what a constellation is and how parallax is measured, and show a parallax of 0.13 arcsec gives about 25 ly.
- Concepts: nuclear_fusion_in_stars, apparent_brightness, reflected_light_from_planet, constellation, stellar_parallax, parsec_light_year_conversion
- Context: naked-eye observation of Jupiter and Vega | maths: arithmetic | formulas: d(pc) = 1/p(arcsec); 1 pc = 3.26 ly
- guide2025: E.5.6 (full, 0.8), E.5.2 (full, 0.7), B.1.16 (partial, 0.5)
- guide2016: D.1 (full, 0.8), D.2 (partial, 0.6)
  - part (a)(i) [1] identify: nuclear_fusion_in_stars -> E.5.2/full
  - part (a)(ii) [2] outline: apparent_brightness, reflected_light_from_planet -> B.1.16/partial
  - part (b)(i) [1] outline: constellation -> E.5.6/none
  - part (b)(ii) [2] outline: stellar_parallax -> E.5.6/full
  - part (b)(iii) [2] show: parsec_light_year_conversion, stellar_parallax -> E.5.6/full
- Notes: Constellation definition is Option D.1 only.

### p3-218 - 2018 may sl
Image: `site/images/p3/218_1.png` | difficulty 2 | **partly** (0.67): parts (b)(iii) are not in the current guide
- Summary: Using the observed spectrum of star X and the hydrogen emission spectrum, suggest why X is a main sequence star, then show its temperature is about 10 000 K using Wien's law. Read its luminosity from a main-sequence HR diagram, find its radius with the Stefan-Boltzmann law, estimate its mass from the mass-luminosity relation, and outline why a white dwarf's radius is stable.
- Concepts: wien_displacement_law, stellar_spectra_absorption_lines, main_sequence, hr_diagram, stefan_boltzmann_law, mass_luminosity_relation, electron_degeneracy_pressure, white_dwarf
- Context: classifying a star from its spectrum | maths: algebra, logs_exponentials, graph_gradient_or_area, estimation | formulas: λmax T = 2.9e-3 m K; L = σAT^4; L ∝ M^3.5
- guide2025: B.1.17 (full, 0.8), B.1.14 (full, 0.7), E.5.5 (full, 0.8), E.5.7 (full, 0.6), E.5.4 (partial, 0.5), E.1.6 (partial, 0.5)
- guide2016: D.2 (full, 0.8), D.3 (full, 0.7), D.4 (full, 0.7)
  - part (a)(i) [2] suggest: stellar_spectra_absorption_lines, main_sequence -> E.5.5/partial
  - part (a)(ii) [2] show: wien_displacement_law -> B.1.17/full
  - part (b)(i) [1] state: hr_diagram -> E.5.5/full
  - part (b)(ii) [3] determine: stefan_boltzmann_law -> E.5.7/full
  - part (b)(iii) [2] estimate: mass_luminosity_relation -> E.5.4/none
  - part (c) [2] outline: electron_degeneracy_pressure, white_dwarf -> E.5.4/partial
- Notes: The mass-luminosity relation is not explicit in the 2025 guide. The HR diagram has a reversed temperature axis.

### p3-306 - 2019 may hl
Image: `site/images/p3/306_1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: (a) Explain how a type Ia supernova forms (white dwarf in a binary accreting mass until it reaches the Chandrasekhar limit) so that it can serve as a standard candle. (b) Describe the r process (rapid neutron capture) in type II supernova nucleosynthesis.
- Concepts: type_ia_supernova, standard_candle, chandrasekhar_limit, white_dwarf_accretion, r_process_nucleosynthesis, neutron_capture, type_ii_supernova
- Context: stellar evolution and supernovae | maths: - | formulas: -
- guide2025: E.5.4 (partial, 0.4)
- guide2016: D.3 (full, 0.85)
  - part (a) [3] explain: type_ia_supernova, standard_candle, chandrasekhar_limit, white_dwarf_accretion -> E.5.4/partial
  - part (b) [2] describe: r_process_nucleosynthesis, neutron_capture, type_ii_supernova -> E.5.4/none
- Notes: Content is Option D (2016 guide) only; it is largely absent from the 2025 guide.

### p3-393 - 2020 nov sl
Image: `site/images/p3/393_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A person on a freely rotating turntable holds a bicycle wheel spinning anticlockwise seen from above, then flips it so it spins clockwise. (a) Explain the direction in which the person-turntable system starts to rotate. (b) Explain the changes in rotational kinetic energy of the system.
- Concepts: conservation_of_angular_momentum, angular_momentum_vector, rotational_kinetic_energy, moment_of_inertia, internal_work
- Context: person on a turntable holding a spinning bicycle wheel | maths: - | formulas: L = Iω; E_k = Iω²/2 = L²/(2I)
- guide2025: A.4.10 (full, 0.8), A.4.12 (partial, 0.6)
- guide2016: B.2 (full, 0.9)
  - part (a) [3] explain: conservation_of_angular_momentum, angular_momentum_vector -> A.4.10/full
  - part (b) [2] explain: rotational_kinetic_energy, internal_work -> A.4.12/full
- Notes: Option B was an SL option in 2016-2024; the corresponding content is HL in the 2025 guide.

### p3-480 - 2023 nov hl
Image: `site/images/p3/480_1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: An object is placed beyond the focal point of a concave (converging) mirror. (a) Construct a ray diagram to locate the image. (b) The mirror is moved a large distance away; outline the effect on the magnification of the image.
- Concepts: concave_mirror, ray_diagram, real_image, linear_magnification, mirror_equation
- Context: spherical converging mirror | maths: algebra | formulas: 1/f = 1/u + 1/v; m = v/u
- guide2025: C.3.2 (partial, 0.4)
- guide2016: C.1 (full, 0.85)
  - part (a) [2] construct: ray_diagram, concave_mirror, real_image -> C.3.2/none
  - part (b) [2] outline: linear_magnification, mirror_equation -> C.3.2/none
- Notes: Mirror imaging is in the 2016 Option C and is not in the 2025 guide.

### p3-593 - 2024 may sl
Image: `site/images/p3/593_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Using a spacetime diagram with the ct' axis of observer Q and a light path L, find Q's speed relative to P, draw the x' axis, list events simultaneous for P, identify which event occurs first for Q, and explain why light from A and D reaches Q simultaneously.
- Concepts: spacetime_diagram, ct_prime_axis_gradient, x_prime_axis_construction, relativity_of_simultaneity, light_cone_worldline, simultaneity_lines, event_ordering_in_different_frames, light_signal_reception
- Context: Spacetime diagram with two observers | maths: graph_gradient_or_area, arithmetic | formulas: tanθ = v/c; x' axis is the mirror of the ct' axis about the light line
- guide2025: A.5.13 (full, 0.9), A.5.14 (full, 0.85), A.5.12 (full, 0.9)
- guide2016: A.2 (full, 0.9)
  - part (a)(i) [2] determine: ct_prime_axis_gradient -> A.5.14/full
  - part (a)(ii) [1] draw: x_prime_axis_construction -> A.5.13/full
  - part (b) [1] list: simultaneity_lines -> A.5.12/full
  - part (c) [2] identify: event_ordering_in_different_frames, relativity_of_simultaneity -> A.5.12/full
  - part (d) [2] explain: light_signal_reception, light_cone_worldline -> A.5.13/full
- Notes: Option A SL paper 3 from the 2016 guide; in the 2025 guide this is HL content in A.5.
