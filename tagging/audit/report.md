# Mapping audit

725 questions audited by an independent Claude reader that was **not shown** the existing mapping (0 failed). 2025 papers are not sampled (see the free check at the end).

Verdicts: **exact** = same objective; **same_topic** = same topic (e.g. A.2), different objective; **same_theme** = same theme letter only; **wrong_theme** = no theme in common; **agree_none** = both say not covered; **forced_link** = we link it, auditor says not covered; **missed_link** = we have no link, auditor found one.

## By stratum

| stratum | in bank | audited | exact | same_topic | same_theme | wrong_theme | agree_none | forced_link | missed_link | right theme or better |
|---|---|---|---|---|---|---|---|---|---|---|
| demoted | 290 | 70 | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 22 (31%) | 0 (0%) | 48 (68%) | 31% |
| unlinked | 1233 | 70 | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 53 (75%) | 0 (0%) | 17 (24%) | 75% |
| guide2016:p1a | 1185 | 80 | 80 (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 100% |
| guide2016:p1b | 36 | 25 | 25 (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 100% |
| guide2016:p2 | 532 | 80 | 77 (96%) | 1 (1%) | 1 (1%) | 0 (0%) | 0 (0%) | 1 (1%) | 0 (0%) | 98% |
| guide2009:p1a | 1000 | 100 | 97 (97%) | 2 (2%) | 0 (0%) | 0 (0%) | 0 (0%) | 1 (1%) | 0 (0%) | 99% |
| guide2009:p2 | 579 | 100 | 95 (95%) | 0 (0%) | 1 (1%) | 0 (0%) | 0 (0%) | 4 (4%) | 0 (0%) | 96% |
| guide1999:p1a | 1288 | 100 | 97 (97%) | 3 (3%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 100% |
| guide1999:p2 | 802 | 100 | 97 (97%) | 2 (2%) | 0 (0%) | 0 (0%) | 0 (0%) | 1 (1%) | 0 (0%) | 99% |

## Estimated for the whole of the old-paper bank (strata weighted by size)

| verdict | estimated questions | share |
|---|---|---|
| exact | 5280 | 76.0% |
| same_topic | 81 | 1.2% |
| same_theme | 12 | 0.2% |
| wrong_theme | 0 | 0.0% |
| agree_none | 1025 | 14.8% |
| forced_link | 48 | 0.7% |
| missed_link | 498 | 7.2% |

Among questions that have a link (about 5422 in the linked strata plus the demoted/unlinked ones), the figures above separate accuracy of links (exact / same_topic / same_theme / wrong_theme / forced_link) from accuracy of 'no link' (agree_none / missed_link).

## The demoted forced fits

Of 70 audited, the auditor also found the current guide does NOT cover 22 (31%) (demotion was right); it found a link for 48 (68%) (demotion may have been too harsh).

## Disagreements to review (72)

Full list with image paths: `tagging/audit/disagreements.csv`.

- `p1a-2409` [guide2009:p1a] **forced_link**: ours ['E.2.1', 'E.2.2', 'E.2.3'] vs auditor none (none, 0.8): CCD pixel capacitance (V=Q/C) is dropped content; capacitors and CCDs are absent from the current guide.
- `p2-1160` [guide2016:p2] **forced_link**: ours ['A.2.5', 'B.3.1'] vs auditor ['B.3.1'] (none, 0.6): Old Option B fluid dynamics (Bernoulli assumptions, Reynolds number, pressure at depth) is not in the current guide; only the basic P=F/A idea in part (a) loosely relates.
- `p2-1392` [guide2009:p2] **forced_link**: ours ['E.2.1', 'E.2.2', 'E.2.3'] vs auditor ['E.2.1'] (none, 0.8): Capacitance and CCDs are not in the current guide; only a loose link to the photoelectric effect for part (b).
- `p2-1800` [guide2009:p2] **forced_link**: ours ['E.3.8', 'E.3.9'] vs auditor none (none, 0.9): The question covers particle physics (quarks, Feynman diagrams, exchange particles, colour charge, conservation laws), which the current guide has dropped; no listed objective addresses it.
- `p2-1816` [guide2009:p2] **forced_link**: ours ['E.3.8', 'E.3.9'] vs auditor none (none, 0.93): Quarks, Feynman diagrams, the weak interaction, gauge bosons and colour are particle physics content that the current guide no longer includes.
- `p2-2210` [guide2009:p2] **forced_link**: ours ['E.3.7', 'E.3.8', 'E.3.9'] vs auditor none (none, 0.93): Quark content, strangeness, baryon number conservation and the range of the weak interaction (particle physics) are not in the current guide. E.3.9 on neutrinos does not address this content.
- `p2-3015` [guide1999:p2] **forced_link**: ours ['C.5.4', 'E.5.4'] vs auditor ['B.1.16', 'C.5.4'] (none, 0.6): Olbers' paradox and the Big Bang cosmology are not in the current guide; only the inverse-square brightness and redshift ideas touch related objectives.
- `p1a-1305` [demoted] **missed_link**: ours none vs auditor ['A.3.9', 'A.3.8', 'B.1.2'] (partial, 0.55): Wind turbine power P=½ρπl²v³ is derived from kinetic energy and power concepts, but the wind-energy topic itself is no longer named in the guide.
- `p1a-1481` [demoted] **missed_link**: ours none vs auditor ['C.3.12', 'C.3.3'] (partial, 0.6): Rayleigh criterion for a circular aperture (1.22λ/d) and resolution are not named in the current guide; only single-slit diffraction θ=λ/b and diffraction through an aperture are covered.
- `p1a-1617` [demoted] **missed_link**: ours none vs auditor ['C.3.10', 'C.3.9', 'C.3.6', 'C.3.7'] (partial, 0.6): Thin-film interference with phase change on reflection is not explicitly named; the guide covers only the interference path-difference conditions and the refractive-index/wavelength relation.
- `p1a-1820` [demoted] **missed_link**: ours none vs auditor ['E.3.9'] (partial, 0.55): Identifying the antineutrino relates to E.3.9, but the weak-interaction W boson exchange particles are no longer in the current guide.
- `p1a-1831` [demoted] **missed_link**: ours none vs auditor ['B.5.12'] (partial, 0.5): The rms/ac concept is not in the current guide; only the P=I²R power relation is covered, which is how the equal-power argument is made.
- `p1a-1968` [demoted] **missed_link**: ours none vs auditor ['C.3.10', 'C.3.7', 'C.3.6'] (partial, 0.6): Thin-film interference is not a named objective in the current guide; only the general path-difference conditions, superposition and wavelength in a medium apply.
- `p1a-2194` [demoted] **missed_link**: ours none vs auditor ['C.1.7', 'C.2.2', 'A.3.9'] (partial, 0.4): Wave power ∝ A² and energy being kinetic plus potential relate loosely to oscillation energy objectives, but the OWC wave-power content is no longer in the guide.
- `p1a-2557` [demoted] **missed_link**: ours none vs auditor ['B.5.5', 'E.1.5', 'D.2.16'] (partial, 0.5): The electronvolt as a unit of energy (1.6e-19 J) relates to V=W/q, but no objective names the eV explicitly.
- `p1a-2575` [demoted] **missed_link**: ours none vs auditor ['A.3.9', 'A.3.10', 'A.3.8'] (partial, 0.6): Wind power scales as v^3 by combining kinetic energy, power as energy per time, and efficiency; the wind-turbine derivation itself is not named in the guide.
- `p1a-2610` [demoted] **missed_link**: ours none vs auditor ['E.2.6', 'E.2.5'] (partial, 0.7): Uses the Heisenberg uncertainty principle (not in the current guide) combined with the de Broglie wavelength λ=h/p, which is covered.
- `p1a-2765` [demoted] **missed_link**: ours none vs auditor ['C.3.6', 'C.3.2'] (partial, 0.6): Brewster's angle/polarization is no longer in the guide; only the Snell's law refraction step (sin50/sin40 = tan50) is covered.
- `p1a-2857` [demoted] **missed_link**: ours none vs auditor ['A.3.1', 'B.2.1', 'B.2.5'] (partial, 0.45): Wind power's origin in solar energy is an old energy-sources topic; only general energy conservation and solar radiation objectives relate to it.
- `p1a-2909` [demoted] **missed_link**: ours none vs auditor ['B.5.5', 'E.1.5', 'D.2.16'] (partial, 0.45): The question is an eV-to-joule unit conversion; no objective names the electronvolt directly, though potential difference as work per unit charge (V = W/q) is closely related.
- `p1a-2921` [demoted] **missed_link**: ours none vs auditor ['D.4.2', 'D.4.1', 'A.3.10'] (partial, 0.6): Transformers are no longer explicitly in the guide; only the underlying flux linkage and Faraday induction (HL) and energy conservation or efficiency relate to the question.
- `p1a-2976` [demoted] **missed_link**: ours none vs auditor ['C.3.12', 'C.3.3'] (partial, 0.55): Resolution via diffraction at an aperture (Rayleigh criterion) is not named in the current guide; only the underlying diffraction θ≈λ/b is covered.
- `p1a-3033` [demoted] **missed_link**: ours none vs auditor ['E.4.4', 'E.4.1', 'E.3.8'] (partial, 0.5): Plutonium breeding by neutron capture on U-238 is a nuclear reactor topic; the current guide has no explicit objective on it, only related fission and decay-equation objectives.
- `p1a-3112` [demoted] **missed_link**: ours none vs auditor ['C.2.2', 'C.2.1'] (partial, 0.5): The intensity–amplitude relation (I ∝ A²) is not explicitly named in the current guide; only general wave properties are covered.
- `p1a-3340` [demoted] **missed_link**: ours none vs auditor ['E.2.6', 'E.2.5', 'C.4.1'] (partial, 0.6): Electron in a box uses de Broglie standing waves (max wavelength 2L); the model itself is not named in the guide, but de Broglie wavelength and standing waves are covered.
- `p1a-3418` [demoted] **missed_link**: ours none vs auditor ['C.3.10', 'C.3.7', 'C.3.2'] (full, 0.7): Reflection from pit and land gives path difference 2×(x/10) = λ/2 for destructive interference, so λ = 2x/5; this uses the destructive interference condition, though the CD context is no longer named.
- `p1a-3439` [demoted] **missed_link**: ours none vs auditor ['B.5.12', 'B.5.13'] (partial, 0.7): Resistor power and series combinations are covered, but the rms and peak ac power content is not in the current guide.
- `p1a-3474` [demoted] **missed_link**: ours none vs auditor ['C.2.2', 'C.2.1'] (partial, 0.4): Wave intensity proportional to amplitude squared is not explicitly named in the current guide; only general wave properties and a loosely related SHM energy result are listed.
- `p1a-3491` [demoted] **missed_link**: ours none vs auditor ['A.3.9'] (partial, 0.6): Deriving the watt in base units uses the power definition (A.3.9), but SI units and dimensional analysis are not named as an objective in the list.
- `p1a-3614` [demoted] **missed_link**: ours none vs auditor ['C.3.7', 'C.2.3'] (partial, 0.6): Beats arise from superposition of sound waves of close frequencies; the guide has no explicit beats objective, so only superposition is covered.
- `p1a-3616` [demoted] **missed_link**: ours none vs auditor ['C.3.7', 'C.3.8', 'C.3.9', 'C.3.10'] (partial, 0.6): Thin-film interference is not named in the current guide, but the question rests on superposition and interference of reflected light, which the guide does cover.
- `p1a-3667` [unlinked] **missed_link**: ours none vs auditor ['B.4.1', 'B.4.11', 'B.4.12'] (partial, 0.6): Needs energy conservation (first law) for a refrigerator cycle, but coefficient of performance is not named in the current guide, which covers only heat engines and efficiency.
- `p1a-3679` [demoted] **missed_link**: ours none vs auditor ['B.5.9', 'B.5.8', 'D.2.10'] (partial, 0.6): The resistance-and-current reasoning is covered, but the magnetic field of a solenoid (B=μ0nI) is not in the current guide.
- `p1a-3680` [demoted] **missed_link**: ours none vs auditor ['D.4.2', 'B.5.12'] (partial, 0.5): Transformer turns-ratio and ideal power conservation are not explicitly in the guide; only Faraday induction and electrical power are related.
- `p1a-3778` [demoted] **missed_link**: ours none vs auditor ['C.3.7', 'C.2.3'] (partial, 0.6): Beats arise from superposition of two sound waves of close frequencies; superposition is covered, but beats are not explicitly named in the current guide.
- `p1a-3820` [demoted] **missed_link**: ours none vs auditor ['D.2.4', 'D.3.2'] (partial, 0.3): Cathode rays being electrons is an old atomic-physics fact not named in the current guide; only loosely related to charged particle or charge-quantization objectives.
- `p1a-4125` [demoted] **missed_link**: ours none vs auditor ['C.3.7', 'C.2.3', 'C.2.2'] (partial, 0.6): Beats arise from superposition of two close frequencies, but the current guide does not explicitly name beats; superposition is the closest objective.
- `p1a-4142` [demoted] **missed_link**: ours none vs auditor ['E.3.5'] (partial, 0.5): Comparing the strengths of all four fundamental interactions is not in the current guide; only the strong nuclear force (E.3.5) is mentioned.
- `p1a-4145` [demoted] **missed_link**: ours none vs auditor ['A.2.1'] (partial, 0.5): Question assesses uncertainty propagation for a=F/m, a skill no objective names; only Newton's second law context is loosely related.
- `p1a-4282` [demoted] **missed_link**: ours none vs auditor ['E.1.5', 'E.1.3', 'E.1.4'] (partial, 0.55): X-ray spectrum: the minimum wavelength follows from photon energy E=hf (partly covered), while characteristic lines come from discrete atomic energy levels; X-ray production itself is not in the guide.
- `p1a-433` [demoted] **missed_link**: ours none vs auditor ['D.2.9'] (partial, 0.7): Field E=V/d between plates is covered (D.2.9), but capacitance is no longer in the current guide.
- `p1a-4476` [demoted] **missed_link**: ours none vs auditor ['C.3.7', 'C.2.3'] (partial, 0.6): Beats arise from superposition of two sound waves of close frequency, but the current guide does not name beat frequency explicitly.
- `p1a-4525` [unlinked] **missed_link**: ours none vs auditor ['A.1.6'] (partial, 0.5): The question tests uncertainty propagation, which no objective names; the only link is the free-fall equation s=ut+at²/2 (A.1.6).
- `p1a-4704` [demoted] **missed_link**: ours none vs auditor ['D.2.6', 'A.1.3', 'A.3.2'] (partial, 0.5): The vector/scalar distinction is not an explicit objective; the question is only loosely covered through electric field strength (D.2.6) and displacement (A.1.3).
- `p1a-484` [demoted] **missed_link**: ours none vs auditor ['B.1.16', 'B.1.15', 'C.2.4'] (partial, 0.5): Inverse-square law for intensity from a point source is covered (b=L/4πd²), but the I ∝ amplitude² relationship is not explicitly in the current guide.
- `p1a-4868` [demoted] **missed_link**: ours none vs auditor ['B.1.2'] (partial, 0.6): Question assesses propagation of percentage uncertainties in density m/V; only the density relation appears in the objectives, not uncertainty handling.
- `p1a-4897` [demoted] **missed_link**: ours none vs auditor ['D.4.2', 'D.4.5'] (partial, 0.6): Transformer operation relies on Faraday's law of induction, but the guide has no explicit objective on transformers, turns ratio or rms AC values.
- `p1a-4952` [demoted] **missed_link**: ours none vs auditor ['A.2.6', 'A.4.2'] (partial, 0.4): Centre of gravity of an extended body is not explicitly named in the current guide; only loosely related to weight as a field force and torque/equilibrium.
- `p1a-537` [demoted] **missed_link**: ours none vs auditor ['E.3.5'] (partial, 0.55): Quark confinement via the strong force is not in the current guide; only the strong nuclear force between nucleons (E.3.5) is named.
- `p1a-5394` [demoted] **missed_link**: ours none vs auditor ['B.1.5', 'B.3.3', 'B.3.6'] (partial, 0.6): Link between temperature and molecular kinetic energy is covered, but the Maxwell-Boltzmann speed distribution itself is not named in the current guide.
- `p1a-581` [demoted] **missed_link**: ours none vs auditor ['A.1.6'] (partial, 0.6): The question tests uncertainty propagation through a power law, which no objective names; only the free-fall equation of motion context (A.1.6) is in the list.
- `p1a-652` [demoted] **missed_link**: ours none vs auditor ['D.2.10', 'D.3.4', 'A.1.3'] (partial, 0.4): The guide has no explicit scalar/vector objective; the vector nature of magnetic field is only implied by the magnetic field line and force-direction objectives.
- `p1a-841` [demoted] **missed_link**: ours none vs auditor ['C.1.5', 'A.2.5'] (partial, 0.2): Only answer options are visible (units in terms of k); likely a spring constant or SHM units question, so the exact content is a guess.
- `p1a-854` [demoted] **missed_link**: ours none vs auditor ['E.3.8', 'E.3.7', 'E.3.9'] (partial, 0.6): Beta-plus decay is covered by E.3.8, but Feynman diagrams, quark flavour changes and W bosons are not named in the current guide.
- `p1a-859` [demoted] **missed_link**: ours none vs auditor ['A.3.11', 'A.3.1'] (partial, 0.5): Primary vs secondary energy sources was old Topic 8 content; the current guide only mentions energy density of fuel sources, so coverage is weak.
- `p1a-991` [demoted] **missed_link**: ours none vs auditor ['C.3.10', 'C.3.7', 'C.3.6'] (partial, 0.6): Thin-film anti-reflection uses destructive interference and wavelength change in a medium, but phase change on reflection and thin films are not explicitly in the guide.
- `p1b-68` [unlinked] **missed_link**: ours none vs auditor ['A.2.1', 'A.2.4', 'A.1.6'] (partial, 0.6): The Atwood machine dynamics are covered by Newton's laws and free-body analysis, but the uncertainty propagation that dominates the marks is not named in any objective.
- `p2-1384` [unlinked] **missed_link**: ours none vs auditor ['C.3.6', 'C.2.2', 'C.2.4'] (partial, 0.6): Part (b) uses frequency being unchanged and wavelength reducing on refraction (covered); colour mixing and perception in (a) is not in the current guide.
- `p2-1530` [unlinked] **missed_link**: ours none vs auditor ['B.1.16', 'E.5.5', 'E.5.4', 'B.1.15'] (partial, 0.75): Brightness/luminosity, HR diagram and stellar evolution are covered, but magnitudes, constellations/clusters, binary stars, the mass-luminosity relation and degeneracy pressure are not in the current guide.
- `p2-1541` [unlinked] **missed_link**: ours none vs auditor ['A.2.7', 'E.3.4', 'D.2.16'] (partial, 0.6): Momentum conservation, mass-energy equivalence and W=qΔV apply, but pair production and relativistic momentum/energy (E²=p²c²+m²c⁴) are not in the current guide.

## Free check of the 2025 papers

297 linked 2025 questions; 3 have a link whose theme is unusual for their lead concept (not necessarily wrong): p2-404, p2-445, p2-455
