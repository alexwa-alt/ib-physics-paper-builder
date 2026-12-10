# Pilot review: raw tags

Read each tag next to its question (images are in `site/`). Things to judge: are the concepts the right
size, are the links to the current guide sensible, would the currency rating (see `derive_tags.py`) be
right, and are the part marks correct?

## physics-p1a (5 questions)

### q132 - 2025 may hl
Image: `site/images/p1a/132.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A transverse wave of period 20 ms has a displacement-distance graph showing one wavelength (20 cm) and amplitude 4 cm. The question asks for the average speed of a particle over one cycle and the direction of particle motion relative to wave travel. The answer is 8 m/s, perpendicular.
- Concepts: transverse_wave, wavelength_from_graph, particle_average_speed_over_cycle, particle_motion_perpendicular_to_wave_travel
- Context: - | maths: arithmetic | formulas: v = fλ; distance per cycle = 4A; average speed = 4A/T
- guide2025: C.2.1 (full, 0.8), C.2.2 (partial, 0.6)
- guide2016: 4.1 (full, 0.8)
- Notes: The particle's average speed over a cycle is 4A/T, not the wave speed (which here would be 1 m/s... see wavelength 0.20 m, f = 50 Hz, v = 10 m/s). The distractor 10 m/s is the wave speed.

### q197 - 2025 may sl
Image: `site/images/p1a/197.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: The acceleration of an object is given as a function of time, a graph of a straight line through the origin reaching 10 m s^-2 at t = 10 s. Starting from rest, the question asks for the speed at t = 8.0 s. The answer is 32 m/s.
- Concepts: acceleration_time_graph, velocity_as_area_under_acceleration_graph, non_uniform_acceleration, kinematics_from_rest
- Context: - | maths: graph_gradient_or_area, calculus, algebra | formulas: a = t (from graph gradient 1 m s^-3); v = ∫a dt; v = t²/2 from rest
- guide2025: A.1.7 (full, 0.8), A.1.2 (full, 0.7)
- guide2016: 2.1 (full, 0.7)
- Notes: The acceleration is a = t (gradient 1.0 m s^-3), so v = t²/2 = 32 m/s at 8 s. The area under the a-t graph between 0 and 8 s is a triangle of (8 × 8)/2 = 32 m/s.

### q262 - 2025 may sl
Image: `site/images/p1a/262.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: A planet's orbital period T and orbital radius R follow T^n ∝ R^m. The question asks which pair of exponents (n, m) from the options is possible. The answer is n = 1.0, m = 1.5, which corresponds to Kepler's third law T² ∝ R³.
- Concepts: keplers_third_law, orbital_period_radius_relation, proportionality_exponents
- Context: planetary orbit around the Sun | maths: algebra | formulas: T² ∝ R³; T^n ∝ R^m with n = 1, m = 3/2
- guide2025: D.1.1 (full, 0.9)
- guide2016: 6.2 (partial, 0.5)
- Notes: Kepler's third law gives T² ∝ R³, so T ∝ R^1.5. Only option B matches (n = 1.0, m = 1.5). The exponents should be read as T^n with n = 1 and R^m with m = 1.5, not the squared and cubed form.

### q327 - 2025 nov hl
Image: `site/images/p1a/327.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A cell with negligible internal resistance drives current I1 into a node that splits into two parallel branches: a resistor R carrying I3 and a resistor 3R carrying I2. Students must choose the correct relationship between the currents. The answer is I1 = 4I2.
- Concepts: parallel_resistors, kirchhoff_current_law, ohms_law, current_division
- Context: - | maths: algebra | formulas: I1 = I2 + I3; V = IR; I3R = I2(3R)
- guide2025: B.5.13 (full, 0.9), B.5.10 (partial, 0.6), B.5.3 (partial, 0.4)
- guide2016: 5.2 (partial, 0.5)
- Notes: Higher-level question in an SL-style paper context; the content is core circuit analysis.

### q392 - 2025 nov sl
Image: `site/images/p1a/392.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Students must identify which of four statements correctly describes one of Kepler's laws of orbital motion. The correct statement is that the square of the orbital period is proportional to the cube of the semi-major axis (Kepler's third law).
- Concepts: keplers_third_law, keplers_second_law, keplers_first_law, orbital_period, semi_major_axis
- Context: planetary orbits | maths: algebra | formulas: T^2 is proportional to a^3
- guide2025: D.1.1 (full, 0.95)
- guide2016: 6.3 (partial, 0.4)
- Notes: Option A is Kepler's third law. Option B misstates the second law (equal areas, not equal arc lengths). Option C omits the square on the period. Option D places the Sun at a focus, not the centre.

## physics-p1 (8 questions)

### p1-7 - 2016 may hl
Image: `site/images/p1/7.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A 0.60 kg liquid is heated at constant power. A temperature–time graph shows a flat plateau from 10 s to 50 s, where the substance is at constant temperature while it changes phase. Using the specific latent heat of vaporization (200 kJ/kg), find the power of the heater.
- Concepts: specific_latent_heat, phase_change_at_constant_temperature, power_as_energy_per_time, reading_temperature_time_graph
- Context: heating a liquid on a heater until it boils | maths: arithmetic, graph_gradient_or_area | formulas: Q = mL; P = E/t
- guide2025: B.1.8 (full, 0.85), B.1.9 (full, 0.9), A.3.9 (partial, 0.6)
- guide2016: 3.1 (full, 0.8), 2.4 (partial, 0.5)
- Notes: Question is marked HL in the metadata, but the content (latent heat, power) is core thermal physics in the 2016 guide and the 2025 SL content (B.1.8, B.1.9).

### p1-323 - 2017 nov sl
Image: `site/images/p1/323.png` | difficulty 1 | **partly** (0.5): only partly covered by the current guide
- Summary: Asks what physical quantity the area under a displacement–time graph represents. The correct answer is that it has no physical meaning, since displacement multiplied by time does not correspond to a standard quantity.
- Concepts: graph_area_interpretation, displacement_time_graph, dimensional_analysis_of_graphs
- Context: - | maths: graph_gradient_or_area | formulas: -
- guide2025: A.1.2 (partial, 0.6), A.1.1 (partial, 0.5)
- guide2016: 2.1 (full, 0.7)

### p1-538 - 2018 nov sl
Image: `site/images/p1/538.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A spring compressed by distance x launches a frictionless block at speed v. Find the compression needed for the block to leave at speed v/2. The answer is x/2, from energy conservation: elastic potential energy ½kx² = ½mv², so halving the speed quarters the energy and halves the compression.
- Concepts: elastic_potential_energy, conservation_of_mechanical_energy, spring_compression_proportionality, kinetic_energy
- Context: spring launcher pushing an object along a frictionless surface | maths: algebra | formulas: E_H = ½kx²; E_k = ½mv²; conservation of energy
- guide2025: A.3.8 (full, 0.9), A.3.7 (full, 0.7)
- guide2016: 2.4 (full, 0.8)

### p1-753 - 2019 nov sl
Image: `site/images/p1/753.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A transverse wave snapshot shows displacement against distance, with points X (crest), Y (trough) and Z (zero crossing) marked. Given f = 25 Hz and v = 100 m/s, the student must identify which statement about the wave is correct (phase relations, particle velocities, or the X–Z distance). The answer is C: X–Z is 3.0 m.
- Concepts: transverse_wave_displacement_graph, wavelength_from_graph, wave_speed_v_f_lambda, phase_difference, particle_velocity_in_wave
- Context: - | maths: arithmetic, algebra | formulas: v = fλ; T = 1/f
- guide2025: C.2.2 (full, 0.9), C.2.1 (partial, 0.6), C.1.3 (partial, 0.4)
- guide2016: 4.2 (full, 0.85), 4.1 (partial, 0.4)
- Notes: Option B (velocity at Y) is tempting but the particle velocity at a trough is zero, not the wave speed. Option A is wrong because X and Y are half a wavelength apart (180° out of phase).

### p1-917 - 2021 may hl
Image: `site/images/p1/917.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: A particle of fixed energy E meets a barrier and may tunnel through it. The question asks which combination of changes in particle mass and barrier length increases the tunnelling probability. The answer is A: decrease the mass and decrease the barrier length.
- Concepts: quantum_tunnelling, transmission_probability, barrier_width_dependence, particle_mass_dependence_of_tunnelling, wave_particle_duality
- Context: - | maths: algebra | formulas: T ≈ exp(−2κL); κ = √(2m(U − E))/ħ
- guide2025: E.2.5 (partial, 0.35), E.2.4 (none, 0.25)
- guide2016: 12.1 (none, 0.3)
- Notes: Quantum tunnelling is not an explicit objective in either guide, so links are the nearest available topics with low confidence.

### p1-1183 - 2022 may sl
Image: `site/images/p1/1183.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: A satellite moves in a circular orbit at constant speed. The question asks which of three statements about the resultant force are correct: it equals the gravitational force, it equals ma, and it equals the centripetal force. All three are true, so the answer is D.
- Concepts: centripetal_force, gravitational_force_as_centripetal, newtons_second_law, uniform_circular_motion, resultant_force
- Context: satellite orbit | maths: - | formulas: F = ma; F = mv²/r; F = GMm/r²
- guide2025: A.2.14 (full, 0.9), A.2.15 (full, 0.85), A.2.6 (partial, 0.6), A.2.1 (partial, 0.5)
- guide2016: 6.1 (full, 0.9), 6.2 (partial, 0.6)
- Notes: The statements are all true because the net force equals the gravitational force, which equals the centripetal force, and by Newton's second law equals ma.

### p1-1398 - 2023 may sl
Image: `site/images/p1/1398.png` | difficulty 1 | **legacy** (0.0): not covered by the current guide
- Summary: A proposed reaction p + n → p + π⁰ is given, and the student must identify which conservation law it violates, choosing from baryon number, charge, lepton number and strangeness. The neutral pion is described as an up quark paired with an anti-up quark.
- Concepts: conservation_laws, baryon_number, quark_composition, charge_conservation, particle_reactions
- Context: - | maths: - | formulas: -
- guide2025: E.3.8 (none, 0.3)
- guide2016: 12.3 (partial, 0.4)
- Notes: Pion is a meson with baryon number 0, so the left side has baryon number 2 and the right side has 1. Charge (+1 each side), lepton number (0) and strangeness (0) are all conserved. Answer A is correct.

### p1-1613 - 2024 may hl
Image: `site/images/p1/1613.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A square loop of side w is pulled at constant velocity v through a region of uniform into-page magnetic field whose width is 2w. The student must choose the graph of induced current against time, which should show a current pulse, then zero current, then a current pulse of opposite direction.
- Concepts: electromagnetic_induction, faradays_law, lenz_law, motional_emf, flux_change_phases, induced_current_direction
- Context: - | maths: graph_gradient_or_area | formulas: ε = BvL; ε = -NΔΦ/Δt; I = ε/R
- guide2025: D.4.2 (full, 0.9), D.4.3 (full, 0.9), D.4.4 (full, 0.8)
- guide2016: 11.1 (full, 0.85)
- Notes: The loop of width w enters over distance w (time w/v), is fully inside for distance w (no flux change, I = 0), and exits over distance w (time w/v). The entry and exit currents are equal in magnitude with opposite directions, which matches option C.

## physics-p2 (7 questions)

### p2-5 - 2016 may hl
Image: `site/images/p2/5_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Outlines escape speed, then finds the maximum height reached by a probe launched vertically at 3/4 of escape speed from a planet with no atmosphere, in terms of the planet's radius R. Finally, suggests how a small frictional force affects the speed of a probe in low orbit.
- Concepts: escape_speed, gravitational_potential_energy_two_body, conservation_of_mechanical_energy, bound_orbit_total_energy, orbital_drag_energy_loss, orbital_speed_and_radius
- Context: planetary probe launch and orbit | maths: algebra, arithmetic | formulas: v_esc = sqrt(2GM/R); E_p = -GMm/r; E_k = mv^2/2; E = -GMm/2r; v = sqrt(GM/r)
- guide2025: D.1.13 (full, 0.9), D.1.6 (partial, 0.6), D.1.15 (full, 0.7), A.3.7 (partial, 0.6)
- guide2016: 6.2 (partial, 0.5), 10.2 (partial, 0.4)
  - part (a) [1] outline: escape_speed -> D.1.13/full
  - part (b) [3] determine: escape_speed, conservation_of_mechanical_energy, gravitational_potential_energy_two_body, bound_orbit_total_energy -> D.1.13/full, A.3.7/full, D.1.7/full
  - part (c) [3] suggest: orbital_drag_energy_loss, bound_orbit_total_energy, orbital_speed_and_radius -> D.1.15/full, D.1.14/partial
- Notes: Part (c) asks for a counterintuitive result: drag lowers the orbit and increases speed, because total energy becomes more negative. The older guide's topic codes are approximate.

### p2-119 - 2018 nov sl
Image: `site/images/p2/119_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Describes the motion of an air molecule at point X in a first-harmonic standing wave in an open-open pipe over one cycle. Then uses the speed of sound formula with the pipe length and measured frequency to find the constant K. Finally, explains with a second reflected ray why the image appears at the given position, and why the received signal intensity varies as the boat moves along XY.
- Concepts: standing_wave_first_harmonic, air_column_resonance, longitudinal_wave_particle_motion, wave_speed_v_f_lambda, bulk_modulus_speed_of_sound, plane_mirror_reflection, two_source_interference
- Context: organ pipe / air column and radio reflection from a wall | maths: algebra, arithmetic | formulas: v = f·λ; λ = 2L (first harmonic, open pipe); c = sqrt(K/ρ); path difference = nλ (constructive), (n+½)λ (destructive)
- guide2025: C.4.3 (full, 0.8), C.2.2 (full, 0.8), C.3.9 (full, 0.6)
- guide2016: 4.3 (partial, 0.5), 9.1 (partial, 0.3)
  - part (a) [2] describe: standing_wave_first_harmonic, longitudinal_wave_particle_motion -> C.4.1/full, C.2.1/partial
  - part (b) [3] determine: standing_wave_first_harmonic, wave_speed_v_f_lambda, bulk_modulus_speed_of_sound -> C.4.3/full, C.2.2/full, B.3.6/none
  - part (c)(i) [1] other: plane_mirror_reflection -> C.3.2/full
  - part (c)(ii) [2] outline: two_source_interference, plane_mirror_reflection -> C.3.8/full, C.3.9/full
- Notes: The formula c = sqrt(K/ρ) for sound speed is not explicitly in the current guide, though the bulk modulus idea is adjacent. Part (c)(ii) uses interference between direct and reflected waves, so the image source is treated as a second coherent source.

### p2-161 - 2019 nov hl
Image: `site/images/p2/161_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Defines 'random' and 'spontaneous' as applied to radioactive decay. Then uses the given energies and binding energies per nucleon to find the binding energy per nucleon of uranium-238. Finally, uses momentum conservation in alpha decay of a stationary nucleus to find the ratio of alpha kinetic energy to thorium kinetic energy.
- Concepts: radioactive_decay_randomness, spontaneous_decay, binding_energy_per_nucleon, alpha_decay, conservation_of_momentum_in_decay, kinetic_energy_momentum_relation
- Context: alpha decay of uranium-238 | maths: algebra, arithmetic | formulas: E_released = B_products - B_parent; B = (binding energy per nucleon) × A; p = mv; E_k = p²/2m; m ≈ nucleon number × u
- guide2025: E.3.6 (full, 0.9), E.3.2 (full, 0.8), A.2.12 (partial, 0.6)
- guide2016: 7.2 (partial, 0.4), 12.1 (partial, 0.3)
  - part (a) [2] outline: radioactive_decay_randomness, spontaneous_decay -> E.3.6/full
  - part (b)(i) [3] calculate: binding_energy_per_nucleon, alpha_decay -> E.3.2/full, E.3.3/partial, E.3.8/full
  - part (b)(ii) [2] calculate: conservation_of_momentum_in_decay, kinetic_energy_momentum_relation -> A.2.12/full, A.3.8/full
- Notes: Part (b)(ii) uses the approximation that the mass ratio is the nucleon-number ratio (234/4 ≈ 58.5). The older guide's topic codes are approximate.

### p2-225 - 2021 nov hl
Image: `site/images/p2/225_1.png` | difficulty 3 | **partly** (0.84): parts (d)(ii) are not in the current guide
- Summary: Defines nuclear binding energy and sketches binding energy per nucleon against nucleon number, marking the region of greatest stability. It then uses given binding energies per nucleon to show that Pu-238 alpha decay releases about 6 MeV, and finds the ratio of alpha to uranium kinetic energies. Next it estimates the initial power from 33 kg of Pu-238 and the power after 7.2 years, and explains how the Doppler-shifted and decayed photoelectron behaviour changes for a spacecraft moving away from the Sun.
- Concepts: binding_energy, binding_energy_per_nucleon_curve, nuclear_stability, alpha_decay, mass_energy_equivalence_nuclear, conservation_of_momentum_decay, decay_constant_activity, radioactive_power_output, photoelectric_effect, doppler_effect_light
- Context: radioisotope power source for a spacecraft | maths: arithmetic, algebra, estimation, graph_gradient_or_area | formulas: E = mc^2; A = λN; P = A × E_decay; E_k = p^2/2m; E_max = hf − Φ; f' = f(1 − v/c) (approx. for receding source)
- guide2025: E.3.2 (full, 0.9), E.3.3 (full, 0.9), E.3.4 (full, 0.8), E.3.8 (partial, 0.6), E.3.11 (partial, 0.6), E.2.3 (full, 0.7), E.2.2 (partial, 0.4), C.5.3 (partial, 0.4)
- guide2016: 7.2 (full, 0.5), 12.2 (full, 0.5), 7.1 (partial, 0.4), 12.1 (partial, 0.5)
  - part (a)(i) [1] define: binding_energy -> E.3.2/full
  - part (a)(ii) [2] draw: binding_energy_per_nucleon_curve -> E.3.3/full
  - part (a)(iii) [1] identify: nuclear_stability -> E.3.3/full
  - part (a)(iv) [1] suggest: beta_minus_decay -> E.3.15/full
  - part (b)(i) [3] show: mass_energy_equivalence_nuclear, binding_energy -> E.3.4/full
  - part (b)(ii) [2] calculate: conservation_of_momentum_decay, alpha_decay -> A.2.7/partial, E.3.8/partial
  - part (c)(i) [3] estimate: decay_constant_activity, radioactive_power_output -> E.3.11/full
  - part (c)(ii) [2] estimate: decay_constant_activity, radioactive_power_output -> E.3.19/full
  - part (d)(i) [2] explain: photoelectric_effect, doppler_effect_light -> E.2.3/full, C.5.3/partial
  - part (d)(ii) [2] explain: photoelectric_effect -> E.2.2/partial
- Notes: Part (c) requires the decay constant in SI units. Part (d)(ii) charge rate is the photoelectric current, which depends on photon flux rather than on the kinetic energy of photoelectrons.

### p2-306 - 2023 may hl
Image: `site/images/p2/306_1.png` | difficulty 2 | **partly** (0.89): only partly covered by the current guide
- Summary: Explains why one wavelength is missing from white light reflected from a thin transparent coating on glass, using thin-film interference. It then determines the missing wavelength for normal incidence, given coating thickness and refractive indices. Finally, for a car moving directly away from a girl, it outlines why driver and observer hear different frequencies and calculates the emitted frequency of the loudspeaker.
- Concepts: thin_film_interference, phase_change_on_reflection, path_difference, destructive_interference, refractive_index, doppler_effect_sound, source_moving_away
- Context: anti-reflective or tinted coating on an automobile window; moving car emitting sound | maths: arithmetic, algebra | formulas: 2nt = mλ (destructive interference with one phase change); f' = f v/(v + u_s)
- guide2025: C.3.7 (partial, 0.5), C.3.10 (partial, 0.5), C.3.2 (partial, 0.5), C.5.1 (full, 0.7), C.5.5 (full, 0.5)
- guide2016: 4.4 (partial, 0.3), 9.1 (full, 0.3)
  - part (a) [2] outline: thin_film_interference, phase_change_on_reflection, destructive_interference -> C.3.10/partial, C.3.7/partial
  - part (b) [3] determine: thin_film_interference, path_difference, refractive_index -> C.3.10/full
  - part (c)(i) [2] outline: doppler_effect_sound, source_moving_away -> C.5.1/full
  - part (c)(ii) [2] calculate: doppler_effect_sound -> C.5.5/full
- Notes: Thin-film interference is not explicitly named in the current guide; it is covered through superposition and path difference. The Doppler formula for a moving source is HL only.

### p2-370 - 2024 may sl
Image: `site/images/p2/370_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: States the meaning of half-life and calculates the half-life of tritium given that its activity falls to A0/8 after 37.0 years. It identifies the product nuclide X of deuterium–tritium fusion, then shows from binding energies per nucleon that about 18 MeV is released. Finally, it outlines why mass is not conserved in the reaction.
- Concepts: half_life, radioactive_decay_law, nuclear_fusion, conservation_of_nucleon_number, binding_energy, mass_energy_equivalence_nuclear, mass_defect
- Context: deuterium-tritium fusion reaction | maths: arithmetic, logs_exponentials, algebra | formulas: A = A0 (1/2)^(t/T½); E = Δm c^2; E_released = Σ(BE per nucleon × A)_products − Σ(BE per nucleon × A)_reactants
- guide2025: E.3.11 (full, 0.7), E.3.6 (partial, 0.4), E.3.8 (partial, 0.4), E.5.2 (partial, 0.5), E.3.4 (full, 0.7), E.3.2 (full, 0.6)
- guide2016: 7.1 (full, 0.4), 7.4 (partial, 0.3)
  - part (a) [1] state: half_life -> E.3.11/full
  - part (b) [2] calculate: half_life, radioactive_decay_law -> E.3.12/full
  - part (c) [1] identify: conservation_of_nucleon_number, nuclear_fusion -> E.3.8/full
  - part (d)(i) [2] show: binding_energy, mass_energy_equivalence_nuclear -> E.3.4/full, E.3.3/partial
  - part (d)(ii) [1] outline: mass_defect, mass_energy_equivalence_nuclear -> E.3.4/full
- Notes: Half-life is measured from activity ratios over an integer number of half-lives. The fusion energy is obtained from the binding energy data.

### p2-434 - 2025 may sl
Image: `site/images/p2/434_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A stationary radium-226 nucleus alpha-decays to radon. Students identify the proton number of radon, show from the mass defect that about 5 MeV is released, and show that about 98% of that energy is carried by the alpha particle using momentum conservation. In part (b), students describe two Geiger-Marsden-Rutherford foil-scattering observations and outline how they were interpreted to give the nuclear model of the atom.
- Concepts: alpha_decay, nuclear_notation, mass_defect, mass_energy_equivalence, conservation_of_momentum, kinetic_energy_sharing_in_decay, rutherford_scattering, nuclear_atom
- Context: alpha decay of radium-226 and the Geiger-Marsden-Rutherford gold foil experiment | maths: arithmetic, algebra, estimation | formulas: E = mc^2; E = Δm × 931.5 MeV per u; p_alpha = p_Rn (momentum conservation); E_k = p^2/(2m); ^A_ZX notation
- guide2025: E.3.4 (full, 0.9), E.3.2 (full, 0.85), E.3.7 (full, 0.85), E.3.8 (partial, 0.6), E.1.2 (partial, 0.6), E.1.1 (full, 0.9), A.2.12 (partial, 0.6), A.2.13 (partial, 0.55)
- guide2016: 7.2 (full, 0.75), 7.1 (full, 0.7), 2.4 (partial, 0.5), 2.3 (partial, 0.4)
  - part (a)(i) [1] identify: nuclear_notation -> E.1.2/full
  - part (a)(ii) [2] show: alpha_decay, mass_defect, mass_energy_equivalence -> E.3.2/full, E.3.4/full
  - part (a)(iii) [2] show: conservation_of_momentum, kinetic_energy_sharing_in_decay -> A.2.12/partial, A.2.13/full
  - part (b)(i) [2] describe: rutherford_scattering -> E.1.1/full
  - part (b)(ii) [2] outline: nuclear_atom, rutherford_scattering -> E.1.1/full
- Notes: Part (a)(iii) requires using momentum conservation (p equal for both fragments) so E_k is inversely proportional to mass, giving about 222/226 of the energy to the alpha particle. The data booklet conversion 1 u = 931.5 MeV is needed. Part (b) is recall of the Rutherford scattering observations and their interpretation.

## physics-p3 (4 questions)

### p3-306 - 2019 may hl
Image: `site/images/p3/306_1.png` | difficulty 1 | **legacy** (0.0): not covered by the current guide
- Summary: Explain how a type Ia supernova forms from a white dwarf accreting mass from a companion until it reaches the Chandrasekhar limit, so that all Ia events have similar peak luminosity and act as standard candles. Then describe the r-process (rapid neutron capture) in type II supernova nucleosynthesis that builds heavy elements.
- Concepts: type_ia_supernova, white_dwarf_accretion, chandrasekhar_limit, standard_candle, apparent_brightness, r_process_nucleosynthesis, neutron_capture, type_ii_supernova
- Context: supernova cosmology and heavy element production | maths: - | formulas: -
- guide2025: E.5.4 (partial, 0.5), E.3.9 (none, 0.2)
- guide2016: D.4 (full, 0.85)
  - part (a) [3] explain: type_ia_supernova, white_dwarf_accretion, chandrasekhar_limit, standard_candle -> E.5.4/partial
  - part (b) [2] describe: r_process_nucleosynthesis, neutron_capture, type_ii_supernova -> E.5.4/none
- Notes: Part (a) is a 3-mark explanation; part (b) asks to describe the r-process, which is beyond the core ideas of the current guide. Question appears to be from Option D (Astrophysics) of the older guide.

### p3-393 - 2020 nov sl
Image: `site/images/p3/393_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A person on a freely rotating turntable flips a spinning bicycle wheel over, reversing its angular momentum. Explain the direction the person-turntable system starts to rotate (conservation of angular momentum), and explain how the rotational kinetic energy of the system changes.
- Concepts: conservation_of_angular_momentum, angular_momentum_vector, rotational_kinetic_energy, internal_work_by_person
- Context: person on rotating turntable holding a bicycle wheel | maths: - | formulas: L = Iω; Ek = L²/2I
- guide2025: A.4.9 (none, 0.3), A.4.10 (none, 0.4)
- guide2016: B.1 (none, 0.2), 2.4 (partial, 0.4)
  - part (a) [3] explain: conservation_of_angular_momentum, angular_momentum_vector -> A.4.10/full
  - part (b) [2] explain: rotational_kinetic_energy, internal_work_by_person -> A.4.12/full
- Notes: Appears under Option B (Engineering physics) in the older guide, but rotational dynamics concepts are not in that option's content; treated as a rotational mechanics question. Part (a) is 3 marks, part (b) 2 marks.

### p3-480 - 2023 nov hl
Image: `site/images/p3/480_1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: For a converging mirror with an object in front and focal point F shown, construct a ray diagram to locate the image. Then outline how the magnification changes when the mirror is moved a large distance to the right, so the object is far from the mirror and the image forms near the focal point.
- Concepts: spherical_mirror_ray_diagram, converging_mirror, focal_point, magnification, image_formation_by_mirror
- Context: - | maths: - | formulas: m = v/u; 1/f = 1/u + 1/v
- guide2025: C.3.1 (partial, 0.4), C.3.2 (partial, 0.4)
- guide2016: C.1 (full, 0.8)
  - part (a) [2] construct: spherical_mirror_ray_diagram, focal_point -> C.3.1/partial
  - part (b) [2] outline: magnification, image_formation_by_mirror -> C.3.1/none
- Notes: Option C (Imaging) question in the older guide. Part (a) 2 marks, part (b) 2 marks.

### p3-593 - 2024 may sl
Image: `site/images/p3/593_1.png` | difficulty 3 | **current** (1.0): covered by the current guide
- Summary: A spacetime diagram in observer P's frame shows events A, B, C and D, a light path L, and observer Q's ct' axis. The question asks for Q's speed, the x' axis, the events simultaneous for P, the event first for Q, and why light from A and D is received simultaneously by Q.
- Concepts: spacetime_diagram, world_line, speed_from_ct_axis_slope, lorentz_frame_transformation, relativity_of_simultaneity, invariant_speed_of_light, reflection_of_axes_about_light_line
- Context: - | maths: graph_gradient_or_area, algebra | formulas: tan θ = v/c; ct' axis: ct = (c/v) x; x' axis: ct = (v/c) x
- guide2025: A.5.5 (full, 0.7), A.5.12 (full, 0.85), A.5.13 (full, 0.85), A.5.14 (full, 0.8)
- guide2016: A.3 (partial, 0.3)
  - part (a)(i) [2] determine: speed_from_ct_axis_slope, spacetime_diagram -> A.5.14/full
  - part (a)(ii) [1] draw: reflection_of_axes_about_light_line, spacetime_diagram -> A.5.13/full
  - part (b) [1] list: relativity_of_simultaneity, spacetime_diagram -> A.5.12/full
  - part (c) [2] identify: relativity_of_simultaneity, lines_of_simultaneity_parallel_to_x_prime -> A.5.12/full, A.5.13/partial
  - part (d) [2] explain: invariant_speed_of_light, relativity_of_simultaneity, world_line -> A.5.5/full, A.5.12/partial
- Notes: The diagram has no numerical axis labels, so speed in (a)(i) is read from the grid as about 0.57c, roughly 0.6c. The answer for (d) relies on symmetry about the ct' axis and the 45 degree light paths; a full Q-frame check gives only approximate simultaneity, so the explanation should be stated qualitatively. Question is Option A (Relativity), which is HL-only in the current guide.
