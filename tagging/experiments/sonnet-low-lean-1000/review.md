# Pilot review: raw tags

Read each tag next to its question (images are in `site/`). Things to judge: are the concepts the right
size, are the links to the current guide sensible, would the currency rating (see `derive_tags.py`) be
right, and are the part marks correct?

## physics-p1b (3 questions)

### p1b-14 - 2025 may hl
Image: `site/images/p1b/14_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Double-slit experiment with variable slit separation d. Asks how to reduce the absolute uncertainty in fringe separation s, the effect of smaller d on the fractional uncertainty, which variable to plot against s, and how to record λ to the right number of significant figures.
- Concepts: double_slit_interference, fringe_separation, absolute_uncertainty, fractional_uncertainty, linearising_graph, significant_figures
- Context: double-slit experiment | maths: uncertainty_propagation, graph_gradient_or_area, arithmetic | formulas: s = λD/d
  - part (a) [2] describe: absolute_uncertainty, fringe_separation -> C.3.11/partial
  - part (b) [2] discuss: fractional_uncertainty, double_slit_interference -> C.3.11/partial
  - part (c)(i) [1] state: linearising_graph -> C.3.11/full
  - part (c)(ii) [2] deduce: significant_figures, absolute_uncertainty -> no current link

### p1b-22 - 2025 nov hl
Image: `site/images/p1b/22_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Sphere diameter is measured with a digital caliper that has a zero error. Asks for the corrected D, percentage uncertainty, an improvement to the procedure, and the uncertainty in the density ρ = 6M/(πD³).
- Concepts: zero_error, percentage_uncertainty, uncertainty_propagation_powers, density_measurement, digital_caliper
- Context: density of a metal sphere | maths: uncertainty_propagation, arithmetic | formulas: ρ = 6M/(πD³)
  - part (a)(i) [1] calculate: zero_error -> no current link
  - part (a)(ii) [1] calculate: percentage_uncertainty -> no current link
  - part (b) [1] state: repeat_measurements -> no current link
  - part (c)(i) [2] calculate: uncertainty_propagation_powers -> no current link
  - part (c)(ii) [1] state: absolute_uncertainty -> no current link

### p1b-30 - 2025 nov sl
Image: `site/images/p1b/30_1.png` | difficulty 2 | **partly** (0.83): parts (g) are not in the current guide
- Summary: Students find the density of a liquid from buoyancy using balance readings of a sphere in air and immersed. They then measure the viscosity from the sphere's terminal velocity, including graph drawing and uncertainty propagation.
- Concepts: buoyancy, terminal_velocity, viscosity_stokes_drag, uncertainty_propagation, line_of_best_fit, precision_of_instrument
- Context: sphere falling in liquid | maths: arithmetic, uncertainty_propagation, graph_gradient_or_area | formulas: F_b = ρVg; η = (m g − ρVg)/(6πrv_t)
  - part (a) [1] state: precision_of_instrument -> no current link
  - part (b) [1] show: buoyancy -> A.2.5/full
  - part (c) [2] calculate: buoyancy, density_measurement -> A.2.5/full
  - part (d) [2] draw: line_of_best_fit -> A.1.7/partial
  - part (e) [1] outline: terminal_velocity -> A.1.9/full
  - part (f) [4] calculate: viscosity_stokes_drag, uncertainty_propagation -> A.2.5/partial
  - part (g) [1] suggest: comparison_with_literature_value -> no current link

## physics-p2 (7 questions)

### p2-5 - 2016 may hl
Image: `site/images/p2/5_1.png` | difficulty 2 | **partly** (0.79): only partly covered by the current guide
- Summary: Outline escape speed; find the maximum height reached by a probe launched at 3/4 of escape speed from an airless planet; suggest the effect of a small frictional force on the speed of an orbiting probe.
- Concepts: escape_speed, gravitational_potential_energy, energy_conservation_in_gravity, orbital_energy, atmospheric_drag_on_satellite
- Context: probe launched from planet | maths: algebra | formulas: v_esc = sqrt(2GM/R); E = -GMm/2r; Ep = -GMm/r
  - part (a) [1] outline: escape_speed -> D.1.13/full
  - part (b) [3] determine: escape_speed, energy_conservation_in_gravity -> D.1.13/partial, D.1.7/partial
  - part (c) [3] suggest: atmospheric_drag_on_satellite, orbital_energy -> D.1.15/full, D.1.14/partial

### p2-119 - 2018 nov sl
Image: `site/images/p2/119_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: For a first-harmonic standing wave in a pipe open at both ends, describe the motion of an air molecule, find the constant K from the frequency and pipe length, and explain reflection images and intensity variations from a wall mirror with a boat moving.
- Concepts: standing_waves_in_pipes, open_pipe_harmonics, wave_speed, plane_mirror_image, two_source_interference, displacement_antinodes_nodes
- Context: pipe and boat receiving radio waves reflected from wall | maths: algebra | formulas: v = fλ; λ = 2L; c = sqrt(K/ρ)
  - part (a) [2] describe: standing_waves_in_pipes, displacement_antinodes_nodes -> C.4.2/full, C.4.3/partial
  - part (b) [3] determine: open_pipe_harmonics, wave_speed -> C.4.3/full, C.2.2/partial
  - part (c)(i) [1] other: plane_mirror_image -> C.3.2/full
  - part (c)(ii) [2] outline: two_source_interference -> C.3.7/partial, C.3.8/full

### p2-161 - 2019 nov hl
Image: `site/images/p2/161_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Outline random and spontaneous decay; use binding energies and the energy released in uranium-238 alpha decay to find the binding energy per nucleon of U-238; find the ratio of alpha KE to thorium KE.
- Concepts: random_spontaneous_decay, binding_energy_per_nucleon, alpha_decay_energy, momentum_conservation_in_decay, kinetic_energy_momentum_relation
- Context: alpha decay of uranium-238 | maths: arithmetic, algebra | formulas: Ek = p²/2m; Q = BE_products - BE_parent
  - part (a) [2] outline: random_spontaneous_decay -> E.3.6/full
  - part (b)(i) [3] calculate: binding_energy_per_nucleon, alpha_decay_energy -> E.3.2/full
  - part (b)(ii) [2] calculate: momentum_conservation_in_decay, kinetic_energy_momentum_relation -> A.2.12/full, A.3.8/partial

### p2-225 - 2021 nov hl
Image: `site/images/p2/225_1.png` | difficulty 3 | **current** (1.0): covered by the current guide
- Summary: Binding energy and the BE/A curve, energy released and kinetic energy ratio in Pu-238 alpha decay, power from a plutonium source before and after 7.2 years, and the effect of moving away from the Sun on photoelectric emission.
- Concepts: binding_energy, binding_energy_per_nucleon_curve, alpha_decay, momentum_conservation_decay, activity_decay_constant, photoelectric_effect
- Context: spacecraft powered by plutonium | maths: arithmetic, logs_exponentials, graph_gradient_or_area | formulas: A = λN; N = N0e^(-λt); p = √(2mE_k); E_k = p²/2m; E = hf; E = ΔBE
  - part (a)(i) [1] state: binding_energy -> E.3.2/full
  - part (a)(ii) [2] draw: binding_energy_per_nucleon_curve -> E.3.3/full
  - part (a)(iii) [1] identify: binding_energy_per_nucleon_curve -> E.3.3/full
  - part (a)(iv) [1] suggest: beta_decay, neutron_proton_ratio -> E.3.15/full
  - part (b)(i) [3] show: binding_energy, alpha_decay -> E.3.2/full
  - part (b)(ii) [2] calculate: momentum_conservation_decay -> A.2.12/full, A.3.8/partial
  - part (c)(i) [3] estimate: activity_decay_constant -> E.3.21/full
  - part (c)(ii) [2] estimate: radioactive_decay_law -> E.3.19/full
  - part (d)(i) [2] state: photoelectric_effect -> E.2.3/full
  - part (d)(ii) [2] state: photoelectric_effect -> E.2.1/full

### p2-306 - 2023 may hl
Image: `site/images/p2/306_1.png` | difficulty 3 | **partly** (0.72): only partly covered by the current guide
- Summary: Thin film interference on a window coating giving a missing wavelength, then Doppler effect for a sound source moving away from an observer.
- Concepts: thin_film_interference, phase_change_on_reflection, doppler_effect_sound, refractive_index
- Context: car window with anti-reflective coating and moving loudspeaker | maths: algebra, arithmetic | formulas: 2nt = (m+½)λ; f' = f v/(v+us)
  - part (a) [2] outline: thin_film_interference -> C.3.10/partial
  - part (b) [3] determine: thin_film_interference, refractive_index -> C.3.10/partial
  - part (c)(i) [2] outline: doppler_effect_sound -> C.5.1/full
  - part (c)(ii) [2] calculate: doppler_effect_sound -> C.5.5/full

### p2-370 - 2024 may sl
Image: `site/images/p2/370_1.png` | difficulty 2 | **current** (0.93): covered by the current guide
- Summary: Half-life definition and calculation for tritium, identifying the product of D-T fusion, and showing the energy released from binding energies per nucleon.
- Concepts: half_life, fusion_reaction, nuclear_equations, binding_energy, mass_energy_equivalence
- Context: deuterium-tritium fusion | maths: arithmetic | formulas: A = A0(1/2)^(t/T½); E = ΔBE
  - part (a) [1] state: half_life -> E.3.11/full
  - part (b) [2] calculate: half_life -> E.3.12/full
  - part (c) [1] identify: nuclear_equations -> E.3.8/partial
  - part (d)(i) [2] show: binding_energy, fusion_reaction -> E.3.2/full
  - part (d)(ii) [1] outline: mass_energy_equivalence -> E.3.4/full

### p2-434 - 2025 may sl
Image: `site/images/p2/434_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A stationary radium nucleus undergoes alpha decay. Students find the Rn proton number, show that the energy released is about 5 MeV, and show that the alpha particle carries about 98% of it. They then describe and interpret the Geiger–Marsden–Rutherford alpha scattering experiment.
- Concepts: alpha_decay, mass_defect_energy_release, momentum_conservation_decay, rutherford_scattering, nuclear_model_of_atom, nuclear_notation
- Context: radioactive decay of radium; alpha scattering experiment | maths: arithmetic, algebra | formulas: E = mc^2; p = mv; Ek = p^2/2m; 1 u = 931.5 MeV/c^2
  - part (a)(i) [1] identify: alpha_decay, nuclear_notation -> E.3.8/full
  - part (a)(ii) [2] show: mass_defect_energy_release, alpha_decay -> E.3.4/full, E.3.2/partial
  - part (a)(iii) [2] show: momentum_conservation_decay, alpha_decay -> A.2.12/full, A.3.8/partial
  - part (b)(i) [2] describe: rutherford_scattering -> E.1.1/full
  - part (b)(ii) [2] outline: nuclear_model_of_atom, rutherford_scattering -> E.1.1/full

## physics-p3 (7 questions)

### p3-49 - 2016 nov hl
Image: `site/images/p3/49_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A mass-spring system in liquid is driven at resonance, and a displacement-time graph is given. Explain the amplitude in terms of energy before and after t_A, and sketch the critically damped motion after the vibrator is switched off.
- Concepts: forced_oscillation, resonance, damping, critical_damping, energy_transfer_oscillator
- Context: mass-spring system damped in liquid | maths: - | formulas: -
  - part (a)(i) [1] explain: energy_input_exceeds_dissipation, amplitude_growth -> C.4.4/full
  - part (a)(ii) [1] explain: steady_amplitude, energy_input_equals_dissipation -> C.4.5/full
  - part (b) [2] draw: critical_damping, no_oscillation_return_to_equilibrium -> C.4.6/full
- Notes: Damping and resonance are in 2016 option B and 2025 C.4.

### p3-153 - 2017 nov hl
Image: `site/images/p3/153_1.png` | difficulty 2 | **partly** (0.62): parts (a)(ii), (b)(i) are not in the current guide
- Summary: Jupiter and Vega look similarly bright. Questions cover how stars produce light, why the brightness is similar, constellations, how parallax is measured, and showing Vega is about 25 ly away.
- Concepts: nuclear_fusion_in_stars, apparent_brightness, stellar_parallax, constellation, parsec_light_year
- Context: Vega and Jupiter in the night sky | maths: arithmetic | formulas: d(pc) = 1/p(arcsec)
  - part (a)(i) [1] identify: nuclear_fusion_in_stars -> E.5.2/full
  - part (a)(ii) [2] outline: apparent_brightness, reflected_light_vs_emitted -> B.1.16/partial
  - part (b)(i) [1] outline: constellation -> E.5.6/none
  - part (b)(ii) [2] outline: stellar_parallax -> E.5.6/full
  - part (b)(iii) [2] show: stellar_parallax, parsec_light_year -> E.5.6/full

### p3-218 - 2018 may sl
Image: `site/images/p3/218_1.png` | difficulty 3 | **partly** (0.67): parts (b)(iii) are not in the current guide
- Summary: Using a star's observed spectrum and hydrogen emission lines, argue it is a main sequence star, find its temperature by Wien's law, then read luminosity from a main sequence graph. Determine radius via Stefan-Boltzmann and mass via mass-luminosity, and outline white dwarf stability.
- Concepts: wien_displacement_law, stefan_boltzmann_law, main_sequence, mass_luminosity_relation, electron_degeneracy_pressure, absorption_spectra
- Context: star X spectrum and HR diagram | maths: algebra, graph_gradient_or_area, logs_exponentials | formulas: λmax T = 2.9e-3; L = σAT^4; L ∝ M^3.5
  - part (a)(i) [2] suggest: absorption_spectra, main_sequence -> E.5.5/partial
  - part (a)(ii) [2] show: wien_displacement_law -> B.1.17/full
  - part (b)(i) [1] state: main_sequence -> E.5.5/full
  - part (b)(ii) [3] determine: stefan_boltzmann_law -> E.5.7/full
  - part (b)(iii) [2] estimate: mass_luminosity_relation -> E.5.4/partial
  - part (c) [2] outline: electron_degeneracy_pressure -> E.5.4/partial
- Notes: Mass-luminosity relation is in 2016 option D; not named in 2025.

### p3-306 - 2019 may hl
Image: `site/images/p3/306_1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: Explain how a type Ia supernova forms so it can act as a standard candle. Describe the r process in type II supernova nucleosynthesis.
- Concepts: type_ia_supernova, standard_candle, chandrasekhar_limit, white_dwarf_accretion, r_process_nucleosynthesis, neutron_capture
- Context: stellar evolution | maths: - | formulas: -
  - part (a) [3] explain: type_ia_supernova, standard_candle, chandrasekhar_limit -> E.5.4/partial
  - part (b) [2] describe: r_process_nucleosynthesis, neutron_capture -> E.5.4/none
- Notes: r process and Type Ia details not in the 2025 guide

### p3-393 - 2020 nov sl
Image: `site/images/p3/393_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A person on a freely rotating turntable holds a spinning bicycle wheel which is then flipped over. Explain the direction the system rotates and the changes in rotational kinetic energy.
- Concepts: angular_momentum_conservation, moment_of_inertia, rotational_kinetic_energy, turntable_gyroscope
- Context: person on turntable with bicycle wheel | maths: - | formulas: L = Iω; Ek = Iω²/2
  - part (a) [3] explain: angular_momentum_conservation -> A.4.10/full
  - part (b) [2] explain: rotational_kinetic_energy -> A.4.12/full
- Notes: Rotational dynamics was SL option B in 2016 guide; HL-only in 2025

### p3-480 - 2023 nov hl
Image: `site/images/p3/480_1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: Construct a ray diagram for an object in front of a concave mirror inside the focal length. Outline the effect on magnification of moving the mirror far away.
- Concepts: concave_mirror, ray_diagram, magnification, virtual_image
- Context: - | maths: - | formulas: m = v/u; 1/f = 1/u + 1/v
  - part (a) [2] construct: ray_diagram, concave_mirror -> C.3.2/partial
  - part (b) [2] outline: magnification, concave_mirror -> C.3.2/none
- Notes: Mirrors/imaging not in 2025 guide

### p3-593 - 2024 may sl
Image: `site/images/p3/593_1.png` | difficulty 2 | **partly** (0.88): only partly covered by the current guide
- Summary: On a spacetime diagram with events A-D, a light path L and observer Q's ct' axis, find Q's speed relative to P and draw the x' axis. Then identify simultaneous events for P, which event is first for Q, and explain why Q receives light from A and D simultaneously.
- Concepts: spacetime_diagrams, relative_velocity_from_worldline, x_prime_axis_construction, relativity_of_simultaneity, light_worldlines, order_of_events
- Context: - | maths: graph_gradient_or_area, trigonometry | formulas: tanθ = v/c
  - part (a)(i) [2] determine: worldline_gradient, speed_from_spacetime_diagram -> A.5.14/full
  - part (a)(ii) [1] draw: x_prime_axis_construction -> A.5.13/full
  - part (b) [1] list: relativity_of_simultaneity -> A.5.12/full
  - part (c) [2] identify: order_of_events, relativity_of_simultaneity -> A.5.12/full
  - part (d) [2] explain: light_worldlines, signal_reception -> A.5.13/partial
- Notes: The 2016 guide covers this in Option A (A.2, spacetime diagrams); the current guide covers it in A.5 (HL only), so it is not SL core there.
