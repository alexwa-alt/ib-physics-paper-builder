# Mapping audit

945 questions audited by an independent Claude reader that was **not shown** the existing mapping (0 failed). 2025 papers are not sampled (see the free check at the end).

Verdicts: **exact** = same objective; **same_topic** = same topic (e.g. A.2), different objective; **same_theme** = same theme letter only; **wrong_theme** = no theme in common; **agree_none** = both say not covered; **forced_link** = we link it, auditor says not covered; **missed_link** = we have no link, auditor found one.

## By stratum

| stratum | in bank | audited | exact | same_topic | same_theme | wrong_theme | agree_none | forced_link | missed_link | right theme or better |
|---|---|---|---|---|---|---|---|---|---|---|
| demoted | 290 | 290 | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 107 (36%) | 0 (0%) | 183 (63%) | 36% |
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
| agree_none | 1041 | 15.0% |
| forced_link | 48 | 0.7% |
| missed_link | 482 | 6.9% |

Among questions that have a link (about 5422 in the linked strata plus the demoted/unlinked ones), the figures above separate accuracy of links (exact / same_topic / same_theme / wrong_theme / forced_link) from accuracy of 'no link' (agree_none / missed_link).

## The demoted forced fits

Of 290 audited, the auditor also found the current guide does NOT cover 107 (36%) (demotion was right); it found a link for 183 (63%) (demotion may have been too harsh).

## Disagreements to review (207)

Full list with image paths: `tagging/audit/disagreements.csv`.

- `p1a-2409` [guide2009:p1a] **forced_link**: ours ['E.2.1', 'E.2.2', 'E.2.3'] vs auditor none (none, 0.8): CCD pixel capacitance (V=Q/C) is dropped content; capacitors and CCDs are absent from the current guide.
- `p2-1160` [guide2016:p2] **forced_link**: ours ['A.2.5', 'B.3.1'] vs auditor ['B.3.1'] (none, 0.6): Old Option B fluid dynamics (Bernoulli assumptions, Reynolds number, pressure at depth) is not in the current guide; only the basic P=F/A idea in part (a) loosely relates.
- `p2-1392` [guide2009:p2] **forced_link**: ours ['E.2.1', 'E.2.2', 'E.2.3'] vs auditor ['E.2.1'] (none, 0.8): Capacitance and CCDs are not in the current guide; only a loose link to the photoelectric effect for part (b).
- `p2-1800` [guide2009:p2] **forced_link**: ours ['E.3.8', 'E.3.9'] vs auditor none (none, 0.9): The question covers particle physics (quarks, Feynman diagrams, exchange particles, colour charge, conservation laws), which the current guide has dropped; no listed objective addresses it.
- `p2-1816` [guide2009:p2] **forced_link**: ours ['E.3.8', 'E.3.9'] vs auditor none (none, 0.93): Quarks, Feynman diagrams, the weak interaction, gauge bosons and colour are particle physics content that the current guide no longer includes.
- `p2-2210` [guide2009:p2] **forced_link**: ours ['E.3.7', 'E.3.8', 'E.3.9'] vs auditor none (none, 0.93): Quark content, strangeness, baryon number conservation and the range of the weak interaction (particle physics) are not in the current guide. E.3.9 on neutrinos does not address this content.
- `p2-3015` [guide1999:p2] **forced_link**: ours ['C.5.4', 'E.5.4'] vs auditor ['B.1.16', 'C.5.4'] (none, 0.6): Olbers' paradox and the Big Bang cosmology are not in the current guide; only the inverse-square brightness and redshift ideas touch related objectives.
- `p1a-1022` [demoted] **missed_link**: ours none vs auditor ['C.3.12', 'C.3.3'] (partial, 0.6): Resolution via diffraction at an aperture (Rayleigh criterion) is not named in the guide; only single-slit diffraction θ=λ/b and aperture diffraction are listed.
- `p1a-1028` [demoted] **missed_link**: ours none vs auditor ['A.3.10', 'D.4.2', 'B.5.12'] (partial, 0.6): Efficiency and power calculation are covered, but transformer turns ratio and rms values are not named in the current guide.
- `p1a-1101` [demoted] **missed_link**: ours none vs auditor ['B.3.1'] (partial, 0.55): The question tests SI base units, which no objective names; it can only be answered by using pressure = force/area (B.3.1).
- `p1a-1135` [demoted] **missed_link**: ours none vs auditor ['B.5.8', 'B.5.5'] (partial, 0.6): Capacitance and capacitor discharge are no longer in the guide; only the V=IR step (B.5.8) and potential difference (B.5.5) are covered.
- `p1a-1171` [demoted] **missed_link**: ours none vs auditor ['B.3.1', 'A.3.2'] (partial, 0.55): Units analysis (energy/volume = N/m² = pressure) relies on pressure P=F/A and work/energy, but no objective names units or dimensional analysis.
- `p1a-1193` [demoted] **missed_link**: ours none vs auditor ['E.2.5', 'E.3.4', 'B.1.1'] (partial, 0.4): The question tests the nature-of-science idea of a paradigm shift, which the objective list does not name; only the physics topics it mentions (wave-particle duality, mass-energy equivalence, kinetic model) are covered.
- `p1a-1212` [demoted] **missed_link**: ours none vs auditor ['A.1.4', 'A.1.2', 'A.1.1'] (partial, 0.55): Scalar vs vector classification is only implicit in the kinematics objectives (distance/displacement, acceleration); no objective names scalars and vectors explicitly.
- `p1a-1292` [demoted] **missed_link**: ours none vs auditor ['C.2.2', 'C.1.3', 'C.2.4'] (partial, 0.5): The intensity ∝ amplitude² relationship is not stated in any current objective; only the general wave and amplitude concepts are covered.
- `p1a-1305` [demoted] **missed_link**: ours none vs auditor ['A.3.9', 'A.3.8', 'B.1.2'] (partial, 0.55): Wind turbine power P=½ρπl²v³ is derived from kinetic energy and power concepts, but the wind-energy topic itself is no longer named in the guide.
- `p1a-1381` [demoted] **missed_link**: ours none vs auditor ['A.2.7'] (partial, 0.55): The question tests uncertainty propagation for p=mv; momentum is in the guide (A.2.7) but no objective names uncertainty calculations.
- `p1a-1408` [demoted] **missed_link**: ours none vs auditor ['C.3.9', 'C.3.7', 'C.3.6', 'C.3.8'] (partial, 0.6): Thin-film interference with phase change on reflection is not named in the current guide; only the general path-difference and constructive-interference conditions and refractive index are covered.
- `p1a-1418` [demoted] **missed_link**: ours none vs auditor ['E.2.5', 'E.2.6', 'C.3.12', 'E.2.4'] (partial, 0.6): Heisenberg uncertainty principle is not listed in the current guide; the 1/d result can be reached via electron single-slit diffraction (θ=λ/b) with de Broglie wavelength, so only partly covered.
- `p1a-1481` [demoted] **missed_link**: ours none vs auditor ['C.3.12', 'C.3.3'] (partial, 0.6): Rayleigh criterion for a circular aperture (1.22λ/d) and resolution are not named in the current guide; only single-slit diffraction θ=λ/b and diffraction through an aperture are covered.
- `p1a-1605` [demoted] **missed_link**: ours none vs auditor ['C.2.3', 'B.1.16', 'C.2.2'] (partial, 0.55): Needs intensity ∝ amplitude² and the inverse-square law for sound; the guide only gives the inverse-square law for light (B.1.16) and sound waves generally (C.2.3), with no explicit wave-intensity/amplitude relation.
- `p1a-1617` [demoted] **missed_link**: ours none vs auditor ['C.3.10', 'C.3.9', 'C.3.6', 'C.3.7'] (partial, 0.6): Thin-film interference with phase change on reflection is not explicitly named; the guide covers only the interference path-difference conditions and the refractive-index/wavelength relation.
- `p1a-1618` [demoted] **missed_link**: ours none vs auditor ['C.3.12', 'E.5.6'] (partial, 0.4): Telescope resolution (angular separation = s/d) is the old resolution topic; only loosely related to single-slit diffraction and small-angle distance objectives in the current guide.
- `p1a-1625` [demoted] **missed_link**: ours none vs auditor ['B.5.12', 'D.4.2'] (partial, 0.55): Transformers are not named in the current guide; only the I²R power-loss reasoning (B.5.12) and induction (D.4.2) relate to it.
- `p1a-1820` [demoted] **missed_link**: ours none vs auditor ['E.3.9'] (partial, 0.55): Identifying the antineutrino relates to E.3.9, but the weak-interaction W boson exchange particles are no longer in the current guide.
- `p1a-1831` [demoted] **missed_link**: ours none vs auditor ['B.5.12'] (partial, 0.5): The rms/ac concept is not in the current guide; only the P=I²R power relation is covered, which is how the equal-power argument is made.
- `p1a-1838` [demoted] **missed_link**: ours none vs auditor ['E.3.7', 'E.2.5', 'E.3.6'] (partial, 0.5): Quantum tunnelling in alpha decay (wave function extending beyond the barrier) is not named in the current guide; only alpha decay and wave-particle duality are nearby.
- `p1a-1968` [demoted] **missed_link**: ours none vs auditor ['C.3.10', 'C.3.7', 'C.3.6'] (partial, 0.6): Thin-film interference is not a named objective in the current guide; only the general path-difference conditions, superposition and wavelength in a medium apply.
- `p1a-1975` [demoted] **missed_link**: ours none vs auditor ['B.5.12', 'D.4.5'] (partial, 0.5): RMS current of an alternating square wave is not named in the current guide; only the P=I²R power idea in B.5.12 connects to it, and D.4.5 touches AC generation.
- `p1a-1980` [demoted] **missed_link**: ours none vs auditor ['E.3.20', 'E.3.7', 'E.3.19'] (partial, 0.5): Alpha-decay tunnelling through a potential barrier is not in the current guide; only the link between decay constant and decay probability (E.3.20) and alpha decay itself are covered.
- `p1a-2015` [demoted] **missed_link**: ours none vs auditor ['D.4.5', 'B.5.3'] (partial, 0.6): Rectification with a diode and smoothing capacitor is not in the current guide; only the ac generator output (D.4.5) and circuit diagrams (B.5.3) are loosely related.
- `p1a-2104` [demoted] **missed_link**: ours none vs auditor ['A.3.11'] (partial, 0.5): Classifying primary energy sources (nuclear, solar, fossil) is only loosely tied to the guide's energy density of fuel sources; the primary/secondary classification is not explicitly named.
- `p1a-2109` [demoted] **missed_link**: ours none vs auditor ['C.3.12', 'C.3.3', 'C.3.13'] (partial, 0.6): Diffraction width scales with wavelength (θ=λ/b), but resolution and the Rayleigh criterion are not explicitly named in the current guide.
- `p1a-2145` [demoted] **missed_link**: ours none vs auditor ['B.5.12', 'D.4.2'] (partial, 0.5): Transformers and transmission are not named in the guide; only the I²R power-loss reasoning and induction (D.4.2) relate to the question.
- `p1a-2178` [demoted] **missed_link**: ours none vs auditor ['C.3.6', 'C.3.2'] (partial, 0.6): Brewster's angle (polarization by reflection) is no longer in the guide; only Snell's law/refraction is related, so coverage is partial.
- `p1a-2180` [demoted] **missed_link**: ours none vs auditor ['B.5.5', 'D.2.16', 'E.1.10'] (partial, 0.5): The electronvolt is an energy unit tied to work per unit charge (W = qV), but the guide does not list it explicitly as an objective.
- `p1a-2194` [demoted] **missed_link**: ours none vs auditor ['C.1.7', 'C.2.2', 'A.3.9'] (partial, 0.4): Wave power ∝ A² and energy being kinetic plus potential relate loosely to oscillation energy objectives, but the OWC wave-power content is no longer in the guide.
- `p1a-2226` [demoted] **missed_link**: ours none vs auditor ['A.3.11'] (partial, 0.4): World energy source proportions are not explicitly in the current guide; only energy density of fuel sources (A.3.11) is loosely related.
- `p1a-2279` [demoted] **missed_link**: ours none vs auditor ['C.3.12', 'C.3.3'] (partial, 0.6): Resolution via the Rayleigh criterion for a circular aperture (θ=1.22λ/D) is not explicitly in the guide; only single-slit diffraction θ=λ/b and diffraction through an aperture are listed.
- `p1a-2294` [demoted] **missed_link**: ours none vs auditor ['A.3.11', 'B.2.5'] (partial, 0.5): Asks about wind as a source derived from solar energy; the current guide has no explicit renewable-sources objective, only loosely related energy-source and solar-constant objectives.
- `p1a-2351` [demoted] **missed_link**: ours none vs auditor ['C.3.12', 'C.3.3'] (partial, 0.6): The Rayleigh criterion (resolution) is not in the current guide; only the underlying single-slit diffraction pattern (central maximum, first minimum) is covered.
- `p1a-2539` [demoted] **missed_link**: ours none vs auditor ['B.2.10'] (partial, 0.5): Sea-level rise from thermal expansion of water is a consequence of the enhanced greenhouse effect and global warming; the current guide has no objective on thermal expansion or its effects, so only the climate context is covered.
- `p1a-2555` [demoted] **missed_link**: ours none vs auditor ['C.3.12', 'C.3.3'] (partial, 0.6): Tests the Rayleigh criterion for resolution through a circular aperture (1.22λ/b); the current guide covers only single-slit diffraction θ=λ/b and aperture diffraction, not resolution or the 1.22 factor.
- `p1a-2557` [demoted] **missed_link**: ours none vs auditor ['B.5.5', 'E.1.5', 'D.2.16'] (partial, 0.5): The electronvolt as a unit of energy (1.6e-19 J) relates to V=W/q, but no objective names the eV explicitly.
- `p1a-2560` [demoted] **missed_link**: ours none vs auditor ['B.5.12', 'D.4.5'] (partial, 0.5): The question needs rms values and peak ac power, which no objective names; only the general P = IV power relation (B.5.12) and sinusoidal emf (D.4.5) are close.
- `p1a-2575` [demoted] **missed_link**: ours none vs auditor ['A.3.9', 'A.3.10', 'A.3.8'] (partial, 0.6): Wind power scales as v^3 by combining kinetic energy, power as energy per time, and efficiency; the wind-turbine derivation itself is not named in the guide.
- `p1a-2579` [demoted] **missed_link**: ours none vs auditor ['C.3.10', 'C.3.7', 'C.3.9'] (partial, 0.5): Pit depth of λ/4 gives destructive interference by path difference (superposition), but the CD digital storage context was dropped from the current guide.
- `p1a-2604` [demoted] **missed_link**: ours none vs auditor ['B.5.12'] (partial, 0.55): The rms/AC concept is not in the current guide (AC was dropped); only the power dissipation P=I²R in B.5.12 is related.
- `p1a-2608` [demoted] **missed_link**: ours none vs auditor ['E.2.6', 'E.2.5', 'C.4.1'] (partial, 0.6): Uses de Broglie p=h/λ with a standing-wave condition λ=2L, but the guide has no explicit particle-in-a-box or confinement objective.
- `p1a-2610` [demoted] **missed_link**: ours none vs auditor ['E.2.6', 'E.2.5'] (partial, 0.7): Uses the Heisenberg uncertainty principle (not in the current guide) combined with the de Broglie wavelength λ=h/p, which is covered.
- `p1a-2615` [demoted] **missed_link**: ours none vs auditor ['E.4.4', 'E.3.8', 'E.4.1'] (partial, 0.5): Plutonium breeding via neutron capture by U-238 is not explicitly in the guide; only nuclear reaction and decay equations and fission product topics are loosely related.
- `p1a-2653` [demoted] **missed_link**: ours none vs auditor ['A.1.4', 'A.2.7', 'A.2.8', 'A.3.6'] (partial, 0.5): Scalar vs vector classification is only implicit in objectives on displacement vs distance, momentum, impulse and energy; none names it directly.
- `p1a-2738` [demoted] **missed_link**: ours none vs auditor ['B.5.5', 'D.2.16', 'D.3.1'] (full, 0.6): Energy gained by a charge through a potential difference (W = qV) is covered; the electronvolt unit is only implicit.
- `p1a-2764` [demoted] **missed_link**: ours none vs auditor ['C.3.12', 'C.3.3'] (partial, 0.6): The Rayleigh criterion for a circular aperture (resolution) is not explicitly in the current guide; only single-slit diffraction θ=λ/b and general diffraction are listed.
- `p1a-2765` [demoted] **missed_link**: ours none vs auditor ['C.3.6', 'C.3.2'] (partial, 0.6): Brewster's angle/polarization is no longer in the guide; only the Snell's law refraction step (sin50/sin40 = tan50) is covered.
- `p1a-2781` [demoted] **missed_link**: ours none vs auditor ['E.2.6', 'E.2.5', 'C.4.1'] (partial, 0.6): Uses de Broglie p=h/λ with standing-wave condition λ=2l; the electron-in-a-box model itself is not named in the guide.
- `p1a-2824` [demoted] **missed_link**: ours none vs auditor ['A.3.11'] (partial, 0.4): Renewable vs non-renewable resource classification is not explicitly in the current guide; only the loosely related fuel energy density objective (A.3.11) applies.
- `p1a-2825` [demoted] **missed_link**: ours none vs auditor ['A.3.9', 'A.3.8', 'A.3.11'] (partial, 0.55): Wind turbine power scaling (P ∝ area ∝ r²) uses kinetic energy and power concepts, but the guide has no explicit wind-power objective.
- `p1a-2828` [demoted] **missed_link**: ours none vs auditor ['E.2.1'] (partial, 0.5): CCD pixel charge arises from the photoelectric effect (E.2.1, HL), but the CCD device itself is no longer in the guide.
- `p1a-2857` [demoted] **missed_link**: ours none vs auditor ['A.3.1', 'B.2.1', 'B.2.5'] (partial, 0.45): Wind power's origin in solar energy is an old energy-sources topic; only general energy conservation and solar radiation objectives relate to it.

## Free check of the 2025 papers

297 linked 2025 questions; 3 have a link whose theme is unusual for their lead concept (not necessarily wrong): p2-404, p2-445, p2-455
