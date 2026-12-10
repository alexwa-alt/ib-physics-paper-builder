# Pilot review: raw tags

Read each tag next to its question (images are in `site/`). Things to judge: are the concepts the right
size, are the links to the current guide sensible, would the currency rating (see `derive_tags.py`) be
right, and are the part marks correct?

## physics-p1b (3 questions)

### p1b-14 - 2025 may hl
Image: `site/images/p1b/14_1.png` | difficulty 2 | **current** (0.93): covered by the current guide
- Summary: Double-slit experiment with variable slit separation d. Asks how to reduce the absolute uncertainty in the fringe separation s, how a smaller d affects the fractional uncertainty in s, which variable to plot against s for a straight line, and how to record λ with its uncertainty to appropriate significant digits.
- Concepts: double_slit_fringe_separation, absolute_uncertainty_reduction, fractional_uncertainty, linearising_graph, significant_figures_uncertainty
- Context: Young's double slit experiment | maths: uncertainty_propagation, graph_gradient_or_area, arithmetic | formulas: s = λD/d
  - part (a) [2] describe: absolute_uncertainty_reduction -> C.3.11/partial
  - part (b) [2] discuss: fractional_uncertainty, double_slit_fringe_separation -> C.3.11/partial
  - part (c)(i) [1] state: linearising_graph -> C.3.11/partial
  - part (c)(ii) [2] deduce: significant_figures_uncertainty -> no current link
- Notes: Uncertainties and inquiry skills are in the tools section of the 2025 guide, not in Themes A-E.

### p1b-22 - 2025 nov hl
Image: `site/images/p1b/22_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Density of a metal sphere is found from a digital caliper reading with zero error and a mass balance. Asks for the corrected diameter, the percentage uncertainty, a procedural improvement, and the density with its propagated uncertainty.
- Concepts: zero_error, percentage_uncertainty, uncertainty_propagation_powers, density_measurement, caliper_measurement
- Context: measuring the density of a metal sphere | maths: uncertainty_propagation, arithmetic | formulas: ρ = 6M/(πD³)
  - part (a)(i) [1] calculate: zero_error -> B.1.2/partial
  - part (a)(ii) [1] calculate: percentage_uncertainty -> no current link
  - part (b) [1] state: caliper_measurement -> no current link
  - part (c)(i) [2] calculate: uncertainty_propagation_powers -> B.1.2/partial
  - part (c)(ii) [1] state: density_measurement -> no current link
- Notes: Uncertainty content is in the tools section of the 2025 guide.

### p1b-30 - 2025 nov sl
Image: `site/images/p1b/30_1.png` | difficulty 3 | **partly** (0.71): parts (d), (g) are not in the current guide
- Summary: A sphere is weighed in air and in a liquid to find the buoyancy force and the liquid's density. A position-time graph shows terminal velocity, which is used with Stokes' law to find the viscosity and its uncertainty and to compare it with a literature value.
- Concepts: buoyancy_force, terminal_velocity, viscous_drag_stokes, precision_of_instrument, best_fit_line, uncertainty_propagation
- Context: sphere falling through a viscous liquid | maths: uncertainty_propagation, graph_gradient_or_area, arithmetic, algebra | formulas: Fb = ρVg; η = (m g − ρVg)/(6πr v)
  - part (a) [1] state: precision_of_instrument -> no current link
  - part (b) [1] show: buoyancy_force -> A.2.5/full
  - part (c) [2] calculate: buoyancy_force -> A.2.5/full
  - part (d) [2] draw: best_fit_line -> no current link
  - part (e) [1] outline: terminal_velocity -> A.1.9/partial
  - part (f) [4] calculate: viscous_drag_stokes, uncertainty_propagation -> A.2.5/partial
  - part (g) [1] suggest: uncertainty_propagation -> no current link
- Notes: Stokes' law is given in the question. Uncertainty skills are in the tools section.

## physics-p2 (7 questions)

### p2-5 - 2016 may hl
Image: `site/images/p2/5_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Outline escape speed; find the maximum height reached by a probe launched at 3/4 of escape speed; suggest how a small frictional force affects the speed of an orbiting probe.
- Concepts: escape_speed, gravitational_potential_energy, energy_conservation_gravity, orbital_energy, atmospheric_drag_orbit
- Context: probe launched from planet | maths: algebra | formulas: v_esc = sqrt(2GM/R); E = -GMm/2r; Ep = -GMm/r
  - part (a) [1] outline: escape_speed -> D.1.13/full
  - part (b) [3] determine: energy_conservation_gravity, escape_speed -> D.1.7/full, D.1.13/partial
  - part (c) [3] suggest: orbital_energy, atmospheric_drag_orbit -> D.1.15/full, D.1.14/partial

### p2-119 - 2018 nov sl
Image: `site/images/p2/119_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: For a first-harmonic standing wave in a pipe open at both ends, describe an air molecule's motion, calculate the constant K from f, L and density, and explain a reflected image and the intensity variations from interference as a boat moves.
- Concepts: standing_waves_pipes, speed_of_sound, plane_mirror_reflection, two_source_interference, displacement_nodes_antinodes
- Context: open pipe and boat detecting radio waves reflected from a wall | maths: algebra | formulas: c = sqrt(K/rho); v = f lambda; lambda = 2L
  - part (a) [2] describe: standing_waves_pipes, displacement_nodes_antinodes -> C.4.2/full
  - part (b) [3] determine: standing_waves_pipes, speed_of_sound -> C.4.3/full, C.2.2/partial
  - part (c)(i) [1] other: plane_mirror_reflection -> C.3.2/full
  - part (c)(ii) [2] outline: two_source_interference -> C.3.8/full, C.3.9/partial

### p2-161 - 2019 nov hl
Image: `site/images/p2/161_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Outline random and spontaneous decay; for alpha decay of U-238 to Th-234 calculate the binding energy per nucleon of uranium and the ratio of the kinetic energies of alpha particle and thorium.
- Concepts: random_spontaneous_decay, alpha_decay, binding_energy_per_nucleon, momentum_conservation_decay, decay_energy
- Context: alpha decay of uranium-238 | maths: arithmetic, algebra | formulas: Ek = p^2/2m; Q = BE products - BE parent
  - part (a) [2] outline: random_spontaneous_decay -> E.3.6/full
  - part (b)(i) [3] calculate: binding_energy_per_nucleon, decay_energy -> E.3.2/full
  - part (b)(ii) [2] calculate: momentum_conservation_decay, alpha_decay -> A.2.12/full, A.3.8/partial

### p2-225 - 2021 nov hl
Image: `site/images/p2/225_1.png` | difficulty 3 | **current** (1.0): covered by the current guide
- Summary: Binding energy and the BE/A curve, then alpha decay of Pu-238 (energy release and KE ratio). Then a plutonium power source (power at launch and after 7.2 years) and the photoelectric effect for a receding spacecraft.
- Concepts: binding_energy, binding_energy_per_nucleon_curve, alpha_decay_energy, momentum_conservation_decay, radioactive_decay_law, photoelectric_effect
- Context: spacecraft plutonium power source | maths: arithmetic, logs_exponentials, graph_gradient_or_area | formulas: BE = sum of binding energies; p = sqrt(2mE_k); A = λN; N = N0 e^(-λt); E_max = hf - Φ
  - part (a)(i) [1] state: binding_energy -> E.3.2/full
  - part (a)(ii) [2] draw: binding_energy_per_nucleon_curve -> E.3.3/full
  - part (a)(iii) [1] identify: nuclear_stability -> E.3.3/full
  - part (a)(iv) [1] suggest: beta_minus_decay, neutron_proton_ratio -> E.3.15/full, E.3.7/partial
  - part (b)(i) [3] show: alpha_decay_energy, binding_energy -> E.3.2/full, E.3.8/partial
  - part (b)(ii) [2] calculate: momentum_conservation_decay -> A.2.12/full, A.3.8/partial
  - part (c)(i) [3] estimate: activity, decay_constant -> E.3.21/full
  - part (c)(ii) [2] estimate: radioactive_decay_law -> E.3.19/full
  - part (d)(i) [2] state: photoelectric_effect -> E.2.3/full, C.5.3/partial
  - part (d)(ii) [2] state: photoelectric_effect, photon_flux_intensity -> E.2.1/full

### p2-306 - 2023 may hl
Image: `site/images/p2/306_1.png` | difficulty 3 | **partly** (0.72): only partly covered by the current guide
- Summary: A thin coating on a car window gives thin-film interference so one wavelength is missing in reflected light. Calculate the missing wavelength, then explain and calculate Doppler shift of a car's loudspeaker.
- Concepts: thin_film_interference, phase_change_on_reflection, doppler_effect_sound, path_difference, refractive_index
- Context: coated car window and moving car | maths: algebra, arithmetic | formulas: 2nt = (m+1/2)λ or 2nt = mλ; f' = f v/(v+us)
  - part (a) [2] outline: thin_film_interference -> C.3.7/partial, C.3.10/partial
  - part (b) [3] determine: thin_film_interference, phase_change_on_reflection -> C.3.10/partial
  - part (c)(i) [2] outline: doppler_effect_sound -> C.5.1/full
  - part (c)(ii) [2] calculate: doppler_effect_sound -> C.5.5/full

### p2-370 - 2024 may sl
Image: `site/images/p2/370_1.png` | difficulty 2 | **current** (0.93): covered by the current guide
- Summary: Define half-life, calculate tritium half-life from activity falling to 1/8 in 37 years, and identify the product of D-T fusion. Then show the energy released is about 18 MeV from binding energies and explain why mass is not conserved.
- Concepts: half_life, nuclear_fusion, binding_energy_per_nucleon, mass_energy_equivalence, nuclear_equations
- Context: deuterium-tritium fusion | maths: arithmetic | formulas: A = A0 (1/2)^n; E = Δmc²; energy released = BE(products) - BE(reactants)
  - part (a) [1] state: half_life -> E.3.11/full
  - part (b) [2] calculate: half_life -> E.3.12/full
  - part (c) [1] identify: nuclear_equations -> E.3.4/partial
  - part (d)(i) [2] show: binding_energy_per_nucleon, nuclear_fusion -> E.3.2/full
  - part (d)(ii) [1] outline: mass_energy_equivalence -> E.3.4/full

### p2-434 - 2025 may sl
Image: `site/images/p2/434_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Radium-226 decays to radon plus an alpha particle: find Rn proton number, show the energy released is about 5 MeV from mass data, and show about 98% goes to the alpha particle. Then describe and interpret the Geiger-Marsden-Rutherford alpha scattering observations.
- Concepts: alpha_decay, mass_defect_energy_release, momentum_conservation_in_decay, rutherford_scattering, nuclear_model_of_atom
- Context: radioactive decay and alpha scattering | maths: arithmetic | formulas: E = mc^2; 1 u = 931.5 MeV/c^2; p = sqrt(2mE_k); m_Rn v_Rn = m_alpha v_alpha
  - part (a)(i) [1] identify: nuclear_decay_equation -> E.3.8/full
  - part (a)(ii) [2] show: mass_defect_energy_release -> E.3.4/full, E.3.2/partial
  - part (a)(iii) [2] show: momentum_conservation_in_decay, kinetic_energy_sharing -> A.2.12/full, A.3.8/partial
  - part (b)(i) [2] describe: rutherford_scattering -> E.1.1/full
  - part (b)(ii) [2] outline: nuclear_model_of_atom -> E.1.1/full

## physics-p3 (7 questions)

### p3-49 - 2016 nov hl
Image: `site/images/p3/49_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A mass-spring system in liquid is driven at resonance, and a displacement-time graph is shown. Explain the amplitude changes in terms of energy, and sketch critically damped motion after the driver is switched off.
- Concepts: forced_oscillation, resonance, damping, critical_damping, energy_transfer_in_oscillation
- Context: mass-spring system in liquid driven by a vibrator | maths: - | formulas: -
  - part (a)(i) [1] explain: resonance, energy_transfer_in_oscillation -> C.4.4/full
  - part (a)(ii) [1] explain: steady_state_amplitude, damping -> C.4.5/full
  - part (b) [2] draw: critical_damping -> C.4.6/full
- Notes: Damping and resonance were in Option B (Engineering physics) 2016; now Theme C.

### p3-153 - 2017 nov hl
Image: `site/images/p3/153_1.png` | difficulty 1 | **partly** (0.62): parts (a)(ii), (b)(i) are not in the current guide
- Summary: About Jupiter and Vega appearing equally bright, how stars produce light, constellations, and how parallax is measured. Show that a parallax of 0.13 arc sec gives about 25 ly.
- Concepts: stellar_parallax, apparent_brightness, nuclear_fusion_in_stars, constellation, parsec_light_year
- Context: Jupiter and Vega in the night sky | maths: arithmetic | formulas: d(pc) = 1/p(arcsec); 1 pc = 3.26 ly
  - part (a)(i) [1] identify: nuclear_fusion_in_stars -> E.5.2/full
  - part (a)(ii) [2] outline: apparent_brightness, reflected_light -> B.1.15/partial
  - part (b)(i) [1] outline: constellation -> E.5.6/none
  - part (b)(ii) [2] outline: stellar_parallax -> E.5.6/full
  - part (b)(iii) [2] show: stellar_parallax, parsec_light_year -> E.5.6/full

### p3-218 - 2018 may sl
Image: `site/images/p3/218_1.png` | difficulty 2 | **partly** (0.67): parts (b)(iii) are not in the current guide
- Summary: Using a star's spectrum and the hydrogen spectrum, argue it is main sequence. Find its temperature, luminosity, radius and mass from an HR diagram, and explain white dwarf stability.
- Concepts: wien_displacement_law, hr_diagram, stefan_boltzmann_law, mass_luminosity_relation, electron_degeneracy_pressure, main_sequence_stars
- Context: star X spectrum | maths: algebra, logs_exponentials, estimation | formulas: λmax T = 2.9e-3; L = σAT^4; L ∝ M^3.5
  - part (a)(i) [2] suggest: main_sequence_stars, hydrogen_spectrum -> E.5.5/partial
  - part (a)(ii) [2] show: wien_displacement_law -> B.1.17/full
  - part (b)(i) [1] state: hr_diagram -> E.5.5/full
  - part (b)(ii) [3] determine: stefan_boltzmann_law -> E.5.7/full
  - part (b)(iii) [2] estimate: mass_luminosity_relation -> E.5.5/partial
  - part (c) [2] outline: electron_degeneracy_pressure -> E.5.4/partial
- Notes: Mass-luminosity relation is not in the 2025 guide.

### p3-306 - 2019 may hl
Image: `site/images/p3/306_1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: Explain how a type Ia supernova forms so that it can serve as a standard candle. Describe the r process in type II supernova nucleosynthesis.
- Concepts: type_ia_supernova, standard_candle, chandrasekhar_limit, white_dwarf_accretion, r_process_nucleosynthesis, neutron_capture
- Context: stellar evolution | maths: - | formulas: -
- guide2025: E.5.4 (partial, 0.5)
- guide2016: D.3 (full, 0.7), D.2 (partial, 0.4)
  - part (a) [3] explain: type_ia_supernova, chandrasekhar_limit, standard_candle -> E.5.4/partial
  - part (b) [2] describe: r_process_nucleosynthesis, neutron_capture -> E.5.4/partial
- Notes: Supernova types and the r process are not named in the 2025 guide, and nucleosynthesis is only partly covered by E.5.4.

### p3-393 - 2020 nov sl
Image: `site/images/p3/393_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A person on a freely rotating turntable holds a spinning bicycle wheel and flips it over. Explain the direction the system starts to rotate, and the change in rotational kinetic energy.
- Concepts: angular_momentum_conservation, rotational_kinetic_energy, moment_of_inertia, turntable_wheel_flip
- Context: person on turntable with bicycle wheel | maths: - | formulas: L = Iω; Ek = Iω²/2
- guide2025: 
- guide2016: 
  - part (a) [3] explain: angular_momentum_conservation, vector_angular_momentum -> A.4.10/full, A.4.9/partial
  - part (b) [2] explain: rotational_kinetic_energy, work_done_by_person -> A.4.12/full
- Notes: SL Option B rotational dynamics is HL A.4 in the 2025 guide.

### p3-480 - 2023 nov hl
Image: `site/images/p3/480_1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: Construct a ray diagram for an object in front of a concave mirror. Outline how the magnification changes when the mirror is moved a large distance away.
- Concepts: concave_mirror_ray_diagram, magnification, real_image, mirror_equation
- Context: - | maths: - | formulas: m = v/u; 1/f = 1/u + 1/v
- guide2025: 
- guide2016: 
  - part (a) [2] construct: concave_mirror_ray_diagram, real_image -> no current link
  - part (b) [2] outline: magnification, mirror_equation -> no current link
- Notes: Mirrors are not in the 2025 guide.

### p3-593 - 2024 may sl
Image: `site/images/p3/593_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Using a spacetime diagram with four events, a light path L and observer Q's ct' axis, find Q's speed relative to P and draw the x' axis. Then identify simultaneous events for P, which event is first for Q, and explain why Q receives light from A and D simultaneously.
- Concepts: spacetime_diagram, worldline_gradient_speed, x_prime_axis_construction, relativity_of_simultaneity, simultaneity_lines, light_cone_signals
- Context: spacetime diagram of events for two observers | maths: graph_gradient_or_area | formulas: tanθ = v/c; v = Δx/Δt
  - part (a)(i) [2] determine: worldline_gradient_speed -> A.5.14/full
  - part (a)(ii) [1] draw: x_prime_axis_construction -> A.5.13/full
  - part (b) [1] list: simultaneity_lines -> A.5.12/full
  - part (c) [2] identify: relativity_of_simultaneity -> A.5.12/full
  - part (d) [2] explain: light_cone_signals -> A.5.13/full
- Notes: Option A SL in the 2016 guide; corresponds to A.5 (HL) in the 2025 guide.
