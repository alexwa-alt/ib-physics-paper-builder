# Pilot review: raw tags

Read each tag next to its question (images are in `site/`). Things to judge: are the concepts the right
size, are the links to the current guide sensible, would the currency rating (see `derive_tags.py`) be
right, and are the part marks correct?

## physics-p1a (21 questions)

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

### q238 - 2025 may sl
Image: `site/images/p1a/238.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A cell drives current through a rectangular circuit containing a metal rod of length L in a uniform field B out of the page. The rod moves right at speed v. The question asks for the current direction and the initial magnetic force on the rod.
- Concepts: magnetic_force_on_current_conductor, motional_emf, lenz_law
- Context: - | maths: vectors | formulas: F = BIL sinθ; ε = BvL
- guide2025: D.3.5 (full, 0.8), D.4.3 (partial, 0.5)
- guide2016: 5.4 (partial, 0.4)
- Notes: Current direction depends on the cell polarity shown; force is BIL sin90 because the rod is perpendicular to B.

### q239 - 2025 may sl
Image: `site/images/p1a/239.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Two parallel wires carry equal currents and repel with force per unit length F. Current directions are reversed, current in X doubled, and separation doubled. The question asks for the new force per unit length magnitude and direction.
- Concepts: force_between_parallel_wires, current_direction_and_force_nature
- Context: - | maths: algebra | formulas: F/L = μ0 I1 I2/(2πr)
- guide2025: D.3.6 (full, 0.85)
- guide2016: 5.4 (partial, 0.4)
- Notes: Reversing both currents keeps the force repulsive; 2I·I/(2·2r) gives F again.

### q240 - 2025 may sl
Image: `site/images/p1a/240.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Four gases (CO2, N2O, CH4, H2O) have equal volume, pressure and temperature, so equal moles. The question asks which sample has the smallest mass, i.e. the smallest molar mass.
- Concepts: ideal_gas_law, molar_mass, amount_of_substance
- Context: atmospheric gases | maths: arithmetic | formulas: PV = nRT; n = m/M
- guide2025: B.3.5 (full, 0.8), B.3.2 (partial, 0.5)
- guide2016: 3.3 (partial, 0.4)

### q241 - 2025 may sl
Image: `site/images/p1a/241.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: An atomic energy level diagram shows four downward transitions. The question asks which transition emits the photon with the longest wavelength, i.e. the smallest energy difference.
- Concepts: atomic_energy_levels, photon_emission, photon_energy_wavelength_relation
- Context: - | maths: algebra | formulas: E = hf = hc/λ
- guide2025: E.1.4 (full, 0.8), E.1.5 (full, 0.7)
- guide2016: 7.1 (partial, 0.5)

### q242 - 2025 may sl
Image: `site/images/p1a/242.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A fusion reaction (2H + 3H) releases 0.024 u and a fission reaction (U-235) releases 0.48 u. The question asks for the ratio of energy per unit mass of hydrogen reactants to energy per unit mass of uranium.
- Concepts: mass_energy_equivalence, nuclear_fusion, nuclear_fission, specific_energy_per_mass
- Context: nuclear energy | maths: arithmetic | formulas: E = mc²; specific energy = E/m
- guide2025: E.3.4 (full, 0.8), E.4.1 (partial, 0.5)
- guide2016: 7.3 (partial, 0.4), 8.2 (partial, 0.4)
- Notes: Mass numbers 2+3=5 u for hydrogen reactants and 235 u for uranium; ratio ≈ 2.35.

### q243 - 2025 may sl
Image: `site/images/p1a/243.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Three statements compare gamma and beta radiation: speed in vacuum, penetration and ionizing ability. The question asks which statements are correct.
- Concepts: gamma_radiation_properties, beta_radiation_properties, ionizing_and_penetrating_power
- Context: - | maths: - | formulas: -
- guide2025: E.3.10 (full, 0.85)
- guide2016: 7.4 (partial, 0.4)
- Notes: Gamma travels at c, faster than beta; gamma is more penetrating but less ionizing.

### q244 - 2025 may sl
Image: `site/images/p1a/244.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Asks for the function of the moderator in a nuclear power station. The correct answer is that it decreases the kinetic energy of neutrons.
- Concepts: nuclear_reactor_moderator, neutron_induced_fission
- Context: nuclear power station | maths: - | formulas: -
- guide2025: E.4.3 (full, 0.85)
- guide2016: 8.2 (partial, 0.4)

### q245 - 2025 may sl
Image: `site/images/p1a/245.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Stars X and Y have the same surface temperature. Y is at distance d/2 and has twice the apparent brightness of X at distance d. The question asks for the radius of Y in terms of the radius R of X.
- Concepts: apparent_brightness_inverse_square, luminosity_stefan_boltzmann, stellar_radius
- Context: stars | maths: algebra | formulas: b = L/(4πd²); L = σAT⁴; A = 4πR²
- guide2025: B.1.16 (full, 0.8), B.1.14 (full, 0.7)
- guide2016: D.1 (partial, 0.3)
- Notes: Y has half the luminosity of X since L ∝ R² at equal T and brightness scales as L/d²; R_Y = R/√2.

### q76 - 2025 may hl
Image: `site/images/p1a/76.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Asks which option defines instantaneous velocity. The correct answer is the rate of change of position.
- Concepts: instantaneous_velocity, rate_of_change_of_position
- Context: - | maths: calculus | formulas: v = ds/dt
- guide2025: A.1.2 (full, 0.95), A.1.5 (partial, 0.6)
- guide2016: 2.1 (full, 0.8)

### q77 - 2025 may hl
Image: `site/images/p1a/77.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Given an a-t graph starting from rest, find the speed at t = 8 s. The speed equals the area under the graph, a triangle of area 32 m s^-1.
- Concepts: acceleration_time_graph, velocity_from_area_under_graph, uniform_acceleration
- Context: - | maths: graph_gradient_or_area, arithmetic | formulas: Δv = area under a-t graph
- guide2025: A.1.7 (full, 0.7), A.1.5 (partial, 0.5)
- guide2016: 2.1 (partial, 0.6)

### q78 - 2025 may hl
Image: `site/images/p1a/78.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A cube on a frictionless vertical wall is pulled by a force F at angle θ to the vertical. Find its upward acceleration; only the vertical component F cos θ and weight act vertically, giving (F cos θ − mg)/m.
- Concepts: free_body_diagram, resolving_forces, newtons_second_law
- Context: - | maths: trigonometry, algebra | formulas: F_net = ma; F cos θ − mg = ma
- guide2025: A.2.3 (full, 0.85), A.2.4 (full, 0.8), A.2.1 (partial, 0.5)
- guide2016: 2.2 (full, 0.7)

### q79 - 2025 may hl
Image: `site/images/p1a/79.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Two spheres of different density and radius rest in water. Buoyancy depends only on displaced volume, so with radius halved the volume is 1/8 and F1/F2 = 8.
- Concepts: buoyancy, archimedes_principle, sphere_volume_scaling
- Context: - | maths: algebra | formulas: F_B = ρ_fluid V g; V = 4πr³/3
- guide2025: A.2.5 (full, 0.85)
- guide2016: 2.2 (partial, 0.5)
- Notes: The sphere is assumed fully submerged, so its density is not needed.

### q80 - 2025 may hl
Image: `site/images/p1a/80.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: A satellite completes one orbit in 24 h. Find its angular velocity, ω = 2π/T = 7.3 × 10^-5 rad s^-1.
- Concepts: angular_velocity, period_of_circular_motion
- Context: satellite orbit | maths: arithmetic | formulas: ω = 2π/T
- guide2025: A.2.17 (full, 0.9), A.2.14 (partial, 0.5)
- guide2016: 6.1 (full, 0.8)

### q81 - 2025 may hl
Image: `site/images/p1a/81.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A 5.0 kg object at rest receives an impulse of 2.0 N s. Find its final kinetic energy using p = 2.0 N s and E_k = p²/2m = 0.40 J.
- Concepts: impulse_momentum_theorem, kinetic_energy_momentum_relation
- Context: - | maths: algebra, arithmetic | formulas: J = Δp; E_k = p²/2m
- guide2025: A.2.9 (full, 0.85), A.3.8 (partial, 0.6)
- guide2016: 2.2 (full, 0.7), 2.3 (partial, 0.5)

### q82 - 2025 may hl
Image: `site/images/p1a/82.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A rotating system starts from rest with constant angular acceleration. Find the change in angular momentum after four rotations (θ = 8π), giving ΔL = 4I√(πα).
- Concepts: angular_momentum, rotational_kinematics, angular_impulse
- Context: - | maths: algebra | formulas: Δθ = ½αt²; ω = αt; L = Iω
- guide2025: A.4.11 (full, 0.8), A.4.5 (full, 0.8), A.4.9 (partial, 0.6)
- guide2016: 
- Notes: Rotational dynamics is HL in the current guide; the 2016 guide has no direct match.

### q83 - 2025 may hl
Image: `site/images/p1a/83.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Two 10 kg point masses 8.0 m apart are connected by a massless rod and rotate about the midpoint. Each is 4.0 m from the axis, so I = Σmr² = 320 kg m².
- Concepts: moment_of_inertia, point_mass_system
- Context: - | maths: arithmetic | formulas: I = Σmr²
- guide2025: A.4.7 (full, 0.9), A.4.6 (partial, 0.6)
- guide2016: 
- Notes: Rotational dynamics is HL in the current guide; the 2016 guide has no direct match.

## physics-p1 (24 questions)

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

### p1-1 - 2016 may hl
Image: `site/images/p1/1.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: Compare the percentage uncertainty in the volume of a sphere with that of a cube, given both lengths are 10.0 ± 0.2 cm. Give the ratio of the two percentage uncertainties.
- Concepts: percentage_uncertainty_propagation, volume_power_law_uncertainty
- Context: - | maths: uncertainty_propagation, arithmetic | formulas: percentage uncertainty of V = n × percentage uncertainty of length for V ∝ L^n; V_sphere = (4/3)πr³; V_cube = L³
- guide2025: A.1.1 (none, 0.2)
- guide2016: 
- Notes: Both percentage uncertainties are 6%, so the ratio is 1.

### p1-2 - 2016 may hl
Image: `site/images/p1/2.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Choose the graph of vertical speed against time for a parachutist who leaves a horizontally moving aircraft, then opens her parachute. The speed rises towards a terminal value, drops sharply when the parachute opens, and settles to a lower terminal value.
- Concepts: terminal_velocity, fluid_drag, parachute_opening
- Context: skydiving | maths: graph_gradient_or_area | formulas: net force = weight − drag; a = (mg − kv)/m
- guide2025: A.1.9 (full, 0.8), A.2.5 (partial, 0.6)
- guide2016: 2.1 (partial, 0.5)
- Notes: Horizontal motion of the aircraft does not affect the vertical speed. The vertical speed starts at zero.

### p1-3 - 2016 may hl
Image: `site/images/p1/3.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: An object on a plane begins to slide at angle θ0 as the plane is tilted slowly. Find the static friction coefficient and the normal reaction at that angle.
- Concepts: static_friction, inclined_plane_equilibrium, normal_reaction
- Context: - | maths: trigonometry | formulas: μs = tanθ0; N = mg cosθ0; f = mg sinθ0
- guide2025: A.2.5 (full, 0.9), A.2.3 (partial, 0.5)
- guide2016: 2.2 (full, 0.6)
- Notes: At the threshold, friction equals mg sinθ0 and the normal force is mg cosθ0, so μs = tanθ0.

### p1-4 - 2016 may hl
Image: `site/images/p1/4.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A ball bounces off a wall with its speed reduced from u to v. Find the magnitude of the average force from the wall and the loss of kinetic energy.
- Concepts: impulse_momentum, kinetic_energy_loss_collision
- Context: ball hitting a wall | maths: arithmetic, algebra | formulas: F = Δp/Δt = m(u+v)/T; Ek = mv²/2
- guide2025: A.2.8 (full, 0.9), A.2.13 (partial, 0.6)
- guide2016: 2.4 (full, 0.5), 2.3 (partial, 0.4)
- Notes: The rebound reverses the momentum, so the change in momentum is m(u+v).

### p1-5 - 2016 may hl
Image: `site/images/p1/5.png` | difficulty 3 | **current** (1.0): covered by the current guide
- Summary: A train accelerates uniformly from rest against a resistive force that grows with speed. Choose the graph of engine power against time.
- Concepts: power_fv, resistive_force_speed, constant_acceleration
- Context: train motion | maths: graph_gradient_or_area, algebra | formulas: P = Fv; v = at; F_engine = ma + F_resistive
- guide2025: A.3.9 (full, 0.8), A.2.5 (partial, 0.5)
- guide2016: 2.3 (full, 0.7)
- Notes: Since v = at, P = (ma + F_r(t))·at, which is zero at t = 0 and grows faster than linearly.

### p1-6 - 2016 may hl
Image: `site/images/p1/6.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Given the acceleration–displacement graph of a 3.0 kg object, find the total work done on it.
- Concepts: work_energy_theorem, area_under_graph
- Context: - | maths: graph_gradient_or_area, arithmetic | formulas: W = ΔEk; W = m∫a dx; v² = u² + 2as
- guide2025: A.3.5 (full, 0.8)
- guide2016: 2.3 (full, 0.8)
- Notes: Area is 300 + 100 = 400 m²s⁻² and 3.0 × 400 = 1200 J.

### p1-8 - 2016 may hl
Image: `site/images/p1/8.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: State the density and pressure conditions under which a real gas behaves most like an ideal gas.
- Concepts: ideal_gas_model_limits, real_gas_deviation
- Context: - | maths: - | formulas: PV = nRT
- guide2025: B.3.8 (full, 0.9)
- guide2016: 3.2 (partial, 0.5)
- Notes: Ideal gas behaviour holds at low density and low pressure, where intermolecular forces and molecular volume are negligible.

### p1-9 - 2016 may hl
Image: `site/images/p1/9.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: Horizontally polarized light passes through a polarizer at angle θ and then a vertical polarizer A. Choose the graph of transmitted intensity against θ.
- Concepts: malus_law, polarization_of_light
- Context: - | maths: trigonometry, graph_gradient_or_area | formulas: I = I0 cos²θ; I = I0 cos²θ sin²θ = (I0/4) sin²2θ
- guide2025: C.2.4 (none, 0.3)
- guide2016: C.2 (none, 0.3)
- Notes: The intensity after P is I0cos²θ and the angle to A is 90°−θ, so I = I0cos²θ sin²θ, which peaks at 0.25 I0 at 45°.

### p1-861 - 2021 may hl
Image: `site/images/p1/861.png` | difficulty 1 | **partly** (0.5): only partly covered by the current guide
- Summary: Asks for the relation between the numerical value of the unified atomic mass unit in grams and Avogadro's constant in mol⁻¹. The answer is that their product is 1, since 1 u = 1 g/N_A.
- Concepts: atomic_mass_unit, avogadro_constant, amount_of_substance
- Context: - | maths: algebra | formulas: n = N/N_A
- guide2025: B.3.2 (partial, 0.6)
- guide2016: 3.1 (partial, 0.3)

### p1-862 - 2021 may hl
Image: `site/images/p1/862.png` | difficulty 1 | **partly** (0.5): only partly covered by the current guide
- Summary: Asks which interaction is mainly responsible for the mass defect in a hydrogen atom, where the proton plus electron mass exceeds the atom's mass. The answer is the electromagnetic interaction, which gives the electron's binding energy.
- Concepts: binding_energy, mass_defect, electromagnetic_interaction
- Context: - | maths: - | formulas: E = mc²
- guide2025: E.3.2 (partial, 0.5)
- guide2016: 7.2 (partial, 0.4)

### p1-863 - 2021 may hl
Image: `site/images/p1/863.png` | difficulty 1 | **legacy** (0.0): not covered by the current guide
- Summary: Asks which Feynman diagram shows electron-positron annihilation into a photon. Option A has an incoming electron and incoming positron meeting at a vertex that emits a photon.
- Concepts: feynman_diagram, pair_annihilation, antiparticles
- Context: - | maths: - | formulas: -
- guide2025: 
- guide2016: 
- Notes: Feynman diagrams are not clearly in either guide; no confident link given.

### p1-864 - 2021 may hl
Image: `site/images/p1/864.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Given that burning 1 litre of gasoline releases more energy than 1 kg of coal and gasoline density is below 1 g/cm³, asks what can be deduced. Gasoline has greater specific energy (energy per kg), so B is correct.
- Concepts: specific_energy, energy_density, fuel_comparison
- Context: fuel energy comparison | maths: algebra | formulas: energy density = energy / volume; specific energy = energy / mass
- guide2025: A.3.11 (full, 0.8)
- guide2016: 8.1 (partial, 0.4)

### p1-865 - 2021 may hl
Image: `site/images/p1/865.png` | difficulty 2 | **legacy** (0.0): not covered by the current guide
- Summary: Asks which change gives the largest percentage increase in the maximum theoretical power of a wind turbine. Power scales with v³, so doubling the fluid speed gives an eightfold increase, the largest.
- Concepts: wind_turbine_power, power_scaling
- Context: wind turbine | maths: algebra, estimation | formulas: P = ½ρAv³
- guide2025: A.3.9 (partial, 0.4)
- guide2016: 8.1 (partial, 0.3)
- Notes: The P = ½ρAv³ form is not explicitly in the given guide objectives.

### p1-866 - 2021 may hl
Image: `site/images/p1/866.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Asks for the correct description of the tangential acceleration of a simple pendulum at small amplitudes. It is proportional to displacement and opposite in direction, so D is correct.
- Concepts: simple_harmonic_motion, simple_pendulum, restoring_force
- Context: - | maths: - | formulas: a = -ω²x; T = 2π√(l/g)
- guide2025: C.1.2 (full, 0.8), C.1.6 (partial, 0.5)
- guide2016: 4.1 (full, 0.6)

### p1-867 - 2021 may hl
Image: `site/images/p1/867.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: Using a single-slit diffraction intensity graph, asks for the ratio of wavelength to slit width. The first minimum is at 0.01 rad, so λ/b = 0.01, which is A.
- Concepts: single_slit_diffraction, diffraction_minimum
- Context: - | maths: graph_gradient_or_area | formulas: sinθ = λ/b
- guide2025: C.3.12 (full, 0.8)
- guide2016: 9.1 (full, 0.6)

### p1-868 - 2021 may hl
Image: `site/images/p1/868.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Two wavelengths 600.0 nm and 601.5 nm are just resolved in second order of a grating. Using R = λ/Δλ = nN gives N ≈ 200 slits illuminated, so C is correct.
- Concepts: diffraction_grating, resolving_power, rayleigh_criterion
- Context: - | maths: arithmetic, algebra | formulas: nλ = d sinθ; R = λ/Δλ = nN
- guide2025: C.3.14 (full, 0.7)
- guide2016: 9.1 (partial, 0.4)
- Notes: Resolving power formula is not stated in the given objectives; it is derived from the grating equation and Rayleigh criterion.

## physics-p1b (9 questions)

### p1b-14 - 2025 may hl
Image: `site/images/p1b/14_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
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
Image: `site/images/p1b/22_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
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
Image: `site/images/p1b/30_1.png` | difficulty 2 | **partly** (0.83): parts (d) are not in the current guide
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

### p1b-18 - 2025 may sl
Image: `site/images/p1b/18_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: Resistivity of a wire is found from measured length, several diameter readings and resistance. Students outline the measurement method, choose instruments, find the mean diameter and the uncertainties, then calculate ρ with its uncertainty.
- Concepts: resistivity, fractional_uncertainty, mean_of_readings, uncertainty_propagation, measuring_instruments, significant_figures
- Context: measuring resistivity of a wire | maths: arithmetic, uncertainty_propagation, statistics | formulas: ρ = RA/L; A = πd²/4
- guide2025: B.5.9 (full, 0.8)
- guide2016: 1.2 (full, 0.8), 5.1 (partial, 0.5)
  - part (a) [1] outline: diameter_variation -> no current link
  - part (b)(i) [1] suggest: measuring_instruments -> no current link
  - part (b)(ii) [1] suggest: micrometer -> no current link
  - part (c)(i) [2] show: mean_of_readings -> no current link
  - part (c)(ii) [2] calculate: fractional_uncertainty -> no current link
  - part (c)(iii) [1] calculate: fractional_uncertainty -> no current link
  - part (d) [3] calculate: uncertainty_propagation, resistivity -> B.5.9/full

### p1b-19 - 2025 may sl
Image: `site/images/p1b/19_1.png` | difficulty 2 | **partly** (0.89): only partly covered by the current guide
- Summary: Students test Boyle's law (PV = K) using pressure and volume data. They plot a missing P against 1/V point, draw a best-fit line, explain how the graph supports PV = K, determine K and its unit, and find the number of molecules at 291 K.
- Concepts: boyle_law, ideal_gas_law, graph_plotting, best_fit_line, gradient_of_graph, number_of_molecules
- Context: gas law experiment | maths: arithmetic, graph_gradient_or_area | formulas: PV = NkBT; K = gradient of P vs 1/V
- guide2025: B.3.5 (full, 0.8)
- guide2016: 3.2 (full, 0.8), 1.2 (partial, 0.4)
  - part (a)(i) [1] plot: graph_plotting -> no current link
  - part (a)(ii) [1] draw: best_fit_line -> no current link
  - part (a)(iii) [3] explain: boyle_law, straight_line_through_origin -> B.3.4/full
  - part (b)(i) [2] determine: gradient_of_graph -> B.3.5/partial
  - part (b)(ii) [1] state: units -> no current link
  - part (c) [1] determine: number_of_molecules -> B.3.5/full

### p1b-20 - 2025 may sl
Image: `site/images/p1b/20_1.png` | difficulty 2 | **partly** (0.62): parts (b)(iv), (c)(i), (c)(iii) are not in the current guide
- Summary: Students use pressurized air to drive a nail into wood and record depth d against gauge pressure P. They discuss measurement and control variables, show non-proportionality, plot d against √P with an uncertainty bar, find the units of k and critique the method.
- Concepts: pressure, uncertainty_bars, linearising_data, dimensional_analysis, control_variables, proportionality_test
- Context: nail driven into wood by pressurized air | maths: algebra, uncertainty_propagation, graph_gradient_or_area | formulas: P = F/A; d = k√P
- guide2025: B.3.1 (partial, 0.4)
- guide2016: 1.2 (full, 0.7), 1.1 (partial, 0.5)
  - part (a) [1] describe: ruler_placement -> no current link
  - part (b)(i) [1] state: control_variables -> no current link
  - part (b)(ii) [1] outline: depth_by_subtraction -> no current link
  - part (b)(iii) [1] state: absolute_uncertainty -> no current link
  - part (b)(iv) [2] show: proportionality_test -> no current link
  - part (c)(i) [1] determine: linearising_data -> no current link
  - part (c)(ii) [3] determine: uncertainty_bars -> no current link
  - part (c)(iii) [2] determine: dimensional_analysis -> no current link
  - part (d) [1] suggest: repeat_readings -> no current link

### p1b-8 - 2025 may hl
Image: `site/images/p1b/8_1.png` | difficulty 2 | **partly** (0.5): parts (b)(ii), (c) are not in the current guide
- Summary: A student measures the volume and mass of a water sample. The question asks how to read the volume accurately, to calculate the density with its uncertainty, and to judge from a density-temperature graph whether the water is pure.
- Concepts: density_measurement, uncertainty_propagation, significant_figures, meniscus_reading, density_temperature_graph
- Context: water density measurement | maths: arithmetic, uncertainty_propagation, graph_gradient_or_area | formulas: rho = m/V; fractional uncertainty addition
  - part (a) [1] identify: meniscus_reading -> B.1.2/partial
  - part (b)(i) [2] calculate: density_measurement, uncertainty_propagation -> B.1.2/full
  - part (b)(ii) [1] state: significant_figures -> B.1.2/partial
  - part (c) [2] suggest: density_temperature_graph -> B.1.2/partial
- Notes: Paper 1B experimental skills

### p1b-9 - 2025 may hl
Image: `site/images/p1b/9_1.png` | difficulty 2 | **partly** (0.88): only partly covered by the current guide
- Summary: Students investigate refraction in a semicircular glass block. They read angles from a protractor, complete a table, find the gradient and maximum gradient of a sin-sin graph, and determine the refractive index with its uncertainty.
- Concepts: snells_law, refractive_index_determination, graph_gradient_uncertainty, protractor_reading, ray_along_radius
- Context: refraction experiment | maths: trigonometry, graph_gradient_or_area, uncertainty_propagation | formulas: n = sin θ_r / sin θ_i
  - part (a) [1] outline: ray_along_radius -> C.3.2/partial
  - part (b)(i) [1] state: protractor_reading -> C.3.6/partial
  - part (b)(ii) [1] other: snells_law -> C.3.6/partial
  - part (c)(i) [2] determine: graph_gradient_uncertainty -> C.3.6/partial
  - part (c)(ii) [1] draw: graph_gradient_uncertainty -> C.3.6/partial
  - part (c)(iii) [2] determine: refractive_index_determination -> C.3.6/full
- Notes: Paper 1B experimental skills

### p1b-10 - 2025 may hl
Image: `site/images/p1b/10_1.png` | difficulty 3 | **legacy** (0.0): not covered by the current guide
- Summary: Students use two coils and a magnetic needle to find the horizontal component of the Earth's field. They choose the coil separation from field graphs, explain the east-west axis, and find B_H from a 24° deflection.
- Concepts: helmholtz_coils, uniform_magnetic_field, earth_magnetic_field, vector_addition_of_fields, magnetic_field_of_coil
- Context: measuring Earth's magnetic field | maths: trigonometry, vectors, graph_gradient_or_area | formulas: tan θ = B_coils / B_H
  - part (a) [2] state: helmholtz_coils, uniform_magnetic_field -> D.2.10/partial
  - part (b) [2] explain: earth_magnetic_field, vector_addition_of_fields -> D.2.10/partial
  - part (c) [2] determine: vector_addition_of_fields -> D.2.10/partial
- Notes: Paper 1B experimental skills, unfamiliar context

## physics-p2 (13 questions)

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

### p2-1 - 2016 may hl
Image: `site/images/p2/1_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: An ice block is launched by a compressed spring along a horizontal track and then up a frictionless ramp to a truck. Questions cover energy conservation, Newton's laws, a displacement-time graph, average force, motor efficiency and the effect of friction.
- Concepts: elastic_potential_energy, conservation_of_energy, newtons_first_law, impulse_momentum, motor_efficiency, dynamic_friction
- Context: spring system loading ice blocks onto a truck | maths: arithmetic, algebra | formulas: Ek=mv²/2; ΔEp=mgΔh; FΔt=Δp; P=IV; efficiency=useful output/input; F=μR
  - part (a)(i) [2] show: conservation_of_energy, elastic_potential_energy -> A.3.7/full
  - part (a)(ii) [2] calculate: kinetic_energy, conservation_of_energy -> A.3.8/full
  - part (b)(i) [1] describe: newtons_first_law -> A.2.1/full
  - part (b)(ii) [2] describe: newtons_second_law, resultant_force -> A.2.4/full
  - part (c) [2] sketch: displacement_time_graph, non_uniform_acceleration -> A.1.7/full
  - part (d) [2] determine: impulse, average_force -> A.2.8/full
  - part (e) [2] estimate: motor_efficiency, electrical_power -> A.3.10/full
  - part (f) [2] determine: dynamic_friction, work_energy -> A.3.5/full, A.2.5/partial

### p2-2 - 2016 may hl
Image: `site/images/p2/2_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A planet sits at equal distances from two equal stars. Draw the gravitational field vectors due to each star, then calculate the magnitude and direction of the resultant field.
- Concepts: gravitational_field_strength, vector_addition, superposition_of_fields
- Context: planet near two stars | maths: trigonometry, vectors, arithmetic | formulas: g=GM/r²
  - part (a) [2] draw: gravitational_field_strength -> D.1.4/full
  - part (b) [3] calculate: gravitational_field_strength, vector_addition -> D.1.4/full

### p2-3 - 2016 may hl
Image: `site/images/p2/3_1.png` | difficulty 2 | **partly** (0.83): only partly covered by the current guide
- Summary: An ice cube is dropped into water in an insulated calorimeter. Estimate the specific latent heat of fusion from the data, then suggest the effects of crushing the ice on the final temperature and the time taken.
- Concepts: specific_latent_heat, specific_heat_capacity, calorimetry, energy_conservation_thermal
- Context: calorimetry experiment | maths: arithmetic, algebra | formulas: Q=mcΔT; Q=mL
  - part (a) [4] estimate: specific_latent_heat, specific_heat_capacity -> B.1.9/full
  - part (b)(i) [1] suggest: energy_conservation_thermal -> B.1.9/partial
  - part (b)(ii) [1] suggest: rate_of_heat_transfer, surface_area -> B.1.10/partial

### p2-223 - 2021 nov hl
Image: `site/images/p2/223_1.png` | difficulty 2 | **current** (0.96): covered by the current guide
- Summary: A longitudinal wave's displacement-time graph is used to find wavelength and the acceleration of a particle. Then superposition of two waves is analysed, and a standing wave in a closed-open tube.
- Concepts: wave_speed, shm_acceleration, phase_difference, superposition, standing_wave_closed_pipe, longitudinal_wave
- Context: sound in a tube | maths: arithmetic, graph_gradient_or_area | formulas: v = fλ; a = -ω²x; ω = 2π/T; L = λ/4
  - part (a) [2] calculate: wave_speed -> C.2.2/full
  - part (b) [3] determine: shm_acceleration -> C.1.2/full
  - part (c)(i) [1] state: phase_difference -> C.1.8/partial
  - part (c)(ii) [1] identify: superposition -> C.3.7/full
  - part (c)(iii) [1] estimate: superposition -> C.3.7/full
  - part (d)(i) [1] calculate: standing_wave_closed_pipe -> C.4.3/full
  - part (d)(ii) [2] state: standing_wave_closed_pipe -> C.4.2/full
  - part (d)(iii) [1] draw: standing_wave_closed_pipe -> C.4.2/full

### p2-224 - 2021 nov hl
Image: `site/images/p2/224_1.png` | difficulty 2 | **partly** (0.59): parts (c)(i), (c)(ii) are not in the current guide
- Summary: Electric field at a point from two equal charges, then SHM of a charge on the perpendicular bisector, then RC charging and discharging.
- Concepts: electric_field_point_charges, shm_conditions, capacitor_discharge, rc_time_constant, field_superposition
- Context: - | maths: trigonometry, logs_exponentials, vectors | formulas: E = kQ/r²; T = 2π√(m/k); V = V0 e^(-t/RC)
  - part (a)(i) [2] show: electric_field_point_charges -> D.2.6/full
  - part (a)(ii) [1] state: field_superposition -> D.2.7/partial
  - part (b)(i) [2] explain: shm_conditions -> C.1.1/full
  - part (b)(ii) [2] calculate: shm_conditions -> C.1.4/full
  - part (c)(i) [2] draw: capacitor_discharge -> no current link
  - part (c)(ii) [2] determine: rc_time_constant -> no current link
- Notes: Capacitor discharge is not in the 2025 guide.

### p2-226 - 2021 nov hl
Image: `site/images/p2/226_1.png` | difficulty 2 | **current** (1.0): covered by the current guide
- Summary: A square coil moves at constant speed through a magnetic field region. Students find speed, sketch flux and emf graphs, then compute maximum emf, magnetic force and heating.
- Concepts: faraday_law, magnetic_flux, lenz_law, induced_emf_graph, joule_heating, magnetic_force_on_conductor
- Context: coil moving through magnetic field | maths: arithmetic, graph_gradient_or_area | formulas: Φ = BA; ε = -NΔΦ/Δt; F = BIL; E = I²Rt; Q = mcΔT
  - part (a) [1] show: speed -> A.1.2/full
  - part (b)(i) [1] sketch: magnetic_flux -> D.4.1/full
  - part (b)(ii) [1] sketch: induced_emf_graph -> D.4.2/full
  - part (c)(i) [2] calculate: faraday_law -> D.4.2/full
  - part (c)(ii) [2] calculate: magnetic_force_on_conductor -> D.3.5/full
  - part (d)(i) [2] show: joule_heating -> B.5.12/full
  - part (d)(ii) [2] estimate: specific_heat_capacity -> B.1.9/full

## physics-p3 (13 questions)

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

### p3-304 - 2019 may hl
Image: `site/images/p3/304_1.png` | difficulty 2 | **partly** (0.6): parts (a)(i) are not in the current guide
- Summary: Uses Hubble's law with H0 = 2.3e-18 /s to find a galaxy's recession speed from its distance in light-years, then calculates the redshifted wavelength. Also asks how galaxy spectra show the universe is expanding.
- Concepts: hubble_law, cosmological_redshift, doppler_shift_light, expanding_universe
- Context: distant galaxy | maths: arithmetic | formulas: v = H0 d; Δλ/λ = v/c
  - part (a)(i) [2] show: hubble_law -> E.5.4/none
  - part (a)(ii) [2] calculate: doppler_shift_light -> C.5.3/full
  - part (b) [1] outline: cosmological_redshift -> C.5.4/full

### p3-305 - 2019 may hl
Image: `site/images/p3/305_1.png` | difficulty 2 | **current** (0.93): covered by the current guide
- Summary: Using an HR diagram, locate the Sun, and discuss the conditions for red giant formation and white dwarf stability. Calculate the ratio of white dwarf to red giant radii from luminosity and temperature.
- Concepts: hr_diagram, stellar_evolution, red_giant, white_dwarf, electron_degeneracy_pressure, stefan_boltzmann_law
- Context: stellar evolution of the Sun | maths: algebra, arithmetic | formulas: L = σAT^4 = 4πR²σT^4
  - part (a) [1] identify: hr_diagram -> E.5.5/full
  - part (b) [3] suggest: red_giant, stellar_evolution -> E.5.4/full
  - part (c) [1] outline: electron_degeneracy_pressure -> E.5.1/partial
  - part (d) [2] calculate: stefan_boltzmann_law -> B.1.14/full, E.5.7/full

### p3-307 - 2019 may hl
Image: `site/images/p3/307_1.png` | difficulty 2 | **legacy** (0.2): not covered by the current guide
- Summary: Using the homogeneous model of the universe as a sphere of uniform density, justify the total energy of an edge particle, derive the critical density 3H0²/8πG, and estimate its value from H0.
- Concepts: critical_density, hubble_law, gravitational_potential_energy, homogeneous_universe_model, escape_speed
- Context: cosmological model of the universe | maths: algebra, arithmetic | formulas: E = ½mv² − GMm/r; M = (4/3)πr³ρ; v = H0 r; ρc = 3H0²/8πG
  - part (a) [2] justify: gravitational_potential_energy, homogeneous_universe_model -> D.1.7/partial
  - part (b) [2] show: critical_density, hubble_law -> D.1.13/partial
  - part (c) [1] estimate: critical_density -> D.1.4/none

### p3-1 - 2016 may hl
Image: `site/images/p3/1_1.png` | difficulty 2 | **legacy** (0.33): not covered by the current guide
- Summary: A rod oscillates and the largest displacement of each cycle is plotted against time with error bars. Students draw a best-fit line, find a percentage uncertainty, plot a point on an x against 1/t graph, and judge the range over which x = a/t holds.
- Concepts: damped_oscillation, error_bars, percentage_uncertainty, linearizing_graphs, line_of_best_fit
- Context: oscillating rod on a string | maths: graph_gradient_or_area, uncertainty_propagation, arithmetic | formulas: percentage uncertainty = Δx/x × 100%
  - part (a) [1] draw: line_of_best_fit -> no current link
  - part (b) [2] calculate: percentage_uncertainty -> no current link
  - part (c)(i) [1] plot: linearizing_graphs -> no current link
  - part (c)(ii) [2] suggest: error_bars, linearizing_graphs -> no current link
- Notes: Internal-assessment style data analysis skills, in guide2016 topic 1 and in the guide2025 tool skills.

### p3-2 - 2016 may hl
Image: `site/images/p3/2_1.png` | difficulty 2 | **partly** (0.67): parts (a)(i), (b)(ii) are not in the current guide
- Summary: A travelling microscope is used to find the refractive index of a glass slide from three position readings. Students calculate n and its uncertainty, name and explain the effect of a zero error, and explain the effect of a thicker block.
- Concepts: apparent_depth, refractive_index, uncertainty_propagation, systematic_error, zero_error
- Context: measuring refractive index of a glass slide | maths: arithmetic, uncertainty_propagation | formulas: n = (x3 − x1)/(x3 − x2)
  - part (a)(i) [1] determine: refractive_index -> no current link
  - part (a)(ii) [3] determine: uncertainty_propagation -> no current link
  - part (b)(i) [1] state: systematic_error -> no current link
  - part (b)(ii) [2] outline: zero_error -> no current link
  - part (c) [2] explain: uncertainty_propagation -> no current link
- Notes: Practical and uncertainty skills.

### p3-3 - 2016 may hl
Image: `site/images/p3/3_1.png` | difficulty 1 | **current** (1.0): covered by the current guide
- Summary: State what is meant by an inertial frame. Then determine the speed of light measured by an observer moving towards a source, according to Maxwell's theory and according to the Galilean transformation.
- Concepts: inertial_frame, galilean_transformation, constancy_of_speed_of_light, velocity_addition
- Context: observer moving towards a light source | maths: arithmetic | formulas: u' = u + v
  - part (a) [1] state: inertial_frame -> A.5.1/full
  - part (b)(i) [1] determine: constancy_of_speed_of_light -> A.5.5/full
  - part (b)(ii) [1] determine: galilean_transformation -> A.5.4/full
- Notes: Option A (2016 guide) corresponds to A.5 in the 2025 guide (HL).
