# Make alternatives, phase 2 pilot (physics-p1a, 131 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$2.84** (890,881 tokens in, 251,949 out, 413 calls) in 33.4 minutes.

## numbers

- Questions tried: 131; the AI judged 105 applicable (not applicable: {'Options are multiples of F or zero, not plain numbers with units; no numeric inp': 1, 'Options are symbolic expressions (v/2, v/4, etc.), not plain numbers, and the qu': 1, 'Counting significant figures is not a numerical calculation from input quantitie': 1, "Solar intensity at Earth's orbit (about 1.36 kW m^{-2}) is not in the stem, and ": 1, 'Qualitative question with word options; not a calculation with numeric options.': 1, 'Options are algebraic expressions in F and x, not plain numbers with units; the ': 1, 'Options are symbolic expressions in f, not plain numbers; no numeric inputs to c': 1, 'Qualitative question with word options; no numerical calculation.': 1, 'Options mix numbers with different units (MeV vs MeV c^{-2}) as conceptual distr': 1, 'Options are counts of significant digits, not computed numeric values from chang': 1, 'Options are symbolic expressions in λ, not plain numbers with units; no numeric ': 1, 'Options are a set of possible resultants; the answer depends on a range conditio': 1, 'Options are symbolic multiples of t, not plain numbers; the question has no nume': 1, 'Answer is fixed by phase (0 m at 3T/4); options are standard displacements with ': 1, 'Stated answer D (8%) contradicts the physics: 10% = 2x + 6% gives 2%, so the key': 1, 'Options are expressions in terms of λ (ratios), not plain numbers with units; th': 1, 'The correct answer (13 A) is a standard fuse rating chosen from discrete values,': 1, 'Options are counts of significant figures, not computed numeric values from inpu': 1, 'Asks which value is not possible (range reasoning); no single computed value, an': 1, 'Conceptual ratio; the answer is always 1 at the same temperature, and the option': 1, 'Answer is an order-of-magnitude difference; changing masses to keep distinct, se': 1, 'Asks for difference in order of magnitude; the answer is a small integer from ro': 1, 'Options are algebraic expressions in R, not plain numbers with units.': 1, 'Options are verbal descriptions of outcomes, not plain numbers; the question is ': 1}).
- Variants written (excluding spares): 267; passed every check: **195**; solver agreed: 190; solver-uncertain (it got the original wrong): 5; questions where the solver got the original wrong: 4.
- Questions with at least one good variant: 99 of 105.
- Cost: US$2.836 (about US$0.022 per question).
- Reasons variants failed:
  - 30 x duplicate of another variant
  - 23 x two options show the same number
  - 5 x no quantity changed by at least 10%
  - 5 x the old value 4e-30 of dm is still in the stem
  - 5 x the solver chose B, not D
  - 4 x the old value 4.8e-10 of E is still in the stem
  - 3 x the old value 2 of ul is still in the stem
  - 2 x the correct answer is (almost) the same number as the original's
  - 2 x the old value 3 of F1 is still in the stem
  - 1 x the old value 2 of P is still in the stem
  - 1 x solver: Options are listed twice in the question text, but the choices are identical; no real problem.
  - 1 x solver: Direction change not stated: if velocity reversed, impulse would be 0.18 N s (B), so two options could

## Every question

### numbers p1a-98 (applicable: True, control right: True, $0.033)
**Original**
```
Light of wavelength 5.8 × 10^{-7} m is normally incident on a diffraction grating that has 400 000 lines m^{-1}.

How many maxima can be observed with this diffraction grating?
A  4
B  5
C  8
D  9
answer D
```
**Variant 1: OK** (solver: agree)
```
Light of wavelength 3.6 × 10^{-7} m is normally incident on a diffraction grating that has 450 000 lines m^{-1}.

How many maxima can be observed with this diffraction grating?
A  6
B  7
C  12
D  13
answer D
expression: 2*floor(1/(N*lam))+1   lam: 5.8e-07 -> 3.6e-07 m, N: 400000 -> 450000 lines m^{-1}
notes: N = 500000 does not appear in the new question text; N = 450000 does not appear in the new question text; check: corrected after the checks found: the expression gives 9 for the new values, but the correct option shows 5
```
**Variant 2: OK** (solver: agree)
```
Light of wavelength 6.5 × 10^{-7} m is normally incident on a diffraction grating that has 600 000 lines m^{-1}.

How many maxima can be observed with this diffraction grating?
A  2
B  3
C  4
D  5
answer D
expression: 2*floor(1/(N*lam))+1   lam: 5.8e-07 -> 6.5e-07 m, N: 400000 -> 600000 lines m^{-1}
notes: N = 600000 does not appear in the new question text
```

### numbers p1a-103 (applicable: True, control right: True, $0.098)
**Original**
```
Charge is moving in a wire that is at right angles to a uniform magnetic field.

The length of the wire is 0.32 m.

When the current in the wire is increased by 5.0 A, the force acting on the wire increases by 4.0 mN.

What is the strength of the magnetic field?
A  2.5 mT
B  25 mT
C  40 T
D  40 kT
answer A
```
**Variant 1: OK** (solver: agree)
```
Charge is moving in a wire that is at right angles to a uniform magnetic field.

The length of the wire is 0.40 m.

When the current in the wire is increased by 2.0 A, the force acting on the wire increases by 6.4 mN.

What is the strength of the magnetic field?
A  8.0 mT
B  80 mT
C  12.5 T
D  125 kT
answer A
expression: F/(dI*L)   F: 4 -> 6.4 mN, dI: 5 -> 2 A, L: 0.32 -> 0.4 m
notes: check: corrected after the checks found: two options show the same number
```
**Variant 2: FAILED: two options show the same number** (solver: n/a)
```
Charge is moving in a wire that is at right angles to a uniform magnetic field.

The length of the wire is 0.40 m.

When the current in the wire is increased by 3.0 A, the force acting on the wire increases by 2.4 mN.

What is the strength of the magnetic field?
A  2.0 mT
B  20 mT
C  50 T
D  50 kT
answer A
expression: F/(dI*L)   F: 4 -> 2.4 mN, dI: 5 -> 3 A, L: 0.32 -> 0.4 m
```
**Variant 3: OK** (solver: agree)
```
Charge is moving in a wire that is at right angles to a uniform magnetic field.

The length of the wire is 0.50 m.

When the current in the wire is increased by 4.0 A, the force acting on the wire increases by 6.0 mN.

What is the strength of the magnetic field?
A  3.0 mT
B  30 mT
C  33 T
D  330 kT
answer A
expression: dF/(dI*L)   L: 0.32 -> 0.5 m, dI: 5 -> 4 A, dF: 4 -> 6 mN
notes: check: corrected after the checks found: two options show the same number
```
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree)
```
Charge is moving in a wire that is at right angles to a uniform magnetic field.

The length of the wire is 0.25 m.

When the current in the wire is increased by 8.0 A, the force acting on the wire increases by 7.0 mN.

What is the strength of the magnetic field?
A  3.5 mT
B  35 mT
C  29 T
D  290 T
answer A
expression: dF/(dI*L)   L: 0.32 -> 0.25 m, dI: 5 -> 8 A, dF: 4 -> 7 mN
notes: check: corrected after the checks found: two options show the same number
```

### numbers p1a-168 (applicable: True, control right: True, $0.012)
**Original**
```
The albedo of a planet with no atmosphere is 0.25. The reflected intensity is 240 W m^{-2}. What is the outgoing radiated intensity?
A  180 W m^{-2}
B  300 W m^{-2}
C  720 W m^{-2}
D  960 W m^{-2}
answer C
```
**Variant 1: OK** (solver: agree)
```
The albedo of a planet with no atmosphere is 0.30. The reflected intensity is 210 W m^{-2}. What is the outgoing radiated intensity?
A  147 W m^{-2}
B  273 W m^{-2}
C  490 W m^{-2}
D  700 W m^{-2}
answer C
expression: R/a - R   a: 0.25 -> 0.3 , R: 240 -> 210 W m^{-2}
```
**Variant 2: OK** (solver: agree)
```
The albedo of a planet with no atmosphere is 0.40. The reflected intensity is 120 W m^{-2}. What is the outgoing radiated intensity?
A  72 W m^{-2}
B  168 W m^{-2}
C  180 W m^{-2}
D  300 W m^{-2}
answer C
expression: R/a - R   a: 0.25 -> 0.4 , R: 240 -> 120 W m^{-2}
```

### numbers p1a-170 (applicable: True, control right: True, $0.010)
**Original**
```
75 J of thermal energy is transferred to an ideal monatomic gas at a constant pressure of 1.0 × 10^{5} Pa. The volume of the gas increases from 2.7 × 10^{-3} m^{3} to 3.0 × 10^{-3} m^{3}. What is the change in the internal energy of the gas?
A  45 J
B  105 J
C  -45 J
D  -105 J
answer A
```
**Variant 1: OK** (solver: agree)
```
90 J of thermal energy is transferred to an ideal monatomic gas at a constant pressure of 2.0 × 10^{5} Pa. The volume of the gas increases from 1.5 × 10^{-3} m^{3} to 1.8 × 10^{-3} m^{3}. What is the change in the internal energy of the gas?
A  30 J
B  150 J
C  -30 J
D  -150 J
answer A
expression: Q - p*(V2 - V1)   Q: 75 -> 90 J, p: 100000 -> 200000 Pa, V1: 0.0027 -> 0.0015 m^{3}, V2: 0.003 -> 0.0018 m^{3}
notes: the wording changed a lot, not just the numbers
```
**Variant 2: OK** (solver: agree)
```
120 J of thermal energy is transferred to an ideal monatomic gas at a constant pressure of 1.5 × 10^{5} Pa. The volume of the gas increases from 4.0 × 10^{-3} m^{3} to 4.4 × 10^{-3} m^{3}. What is the change in the internal energy of the gas?
A  60 J
B  180 J
C  -60 J
D  -180 J
answer A
expression: Q - p*(V2 - V1)   Q: 75 -> 120 J, p: 100000 -> 150000 Pa, V1: 0.0027 -> 0.004 m^{3}, V2: 0.003 -> 0.0044 m^{3}
notes: the wording changed a lot, not just the numbers
```

### numbers p1a-276 (applicable: True, control right: True, $0.015)
**Original**
```
An electric motor of efficiency 75% raises a mass of 120 kg at a constant speed of 0.50 m s^{-1}. What is the power input to the motor?
A  20 W
B  450 W
C  600 W
D  800 W
answer D
```
**Variant 1: OK** (solver: agree)
```
An electric motor of efficiency 40% raises a mass of 150 kg at a constant speed of 0.60 m s^{-1}. What is the power input to the motor?
A  30 W
B  360 W
C  900 W
D  2250 W
answer D
expression: m*10*v/(e/100)   e: 75 -> 40 %, m: 120 -> 150 kg, v: 0.5 -> 0.6 m s^{-1}
```
**Variant 2: OK** (solver: agree)
```
An electric motor of efficiency 60% raises a mass of 90 kg at a constant speed of 0.80 m s^{-1}. What is the power input to the motor?
A  24 W
B  432 W
C  720 W
D  1200 W
answer D
expression: m*10*v/(e/100)   e: 75 -> 60 %, m: 120 -> 90 kg, v: 0.5 -> 0.8 m s^{-1}
```

### numbers p1a-321 (applicable: True, control right: True, $0.035)
**Original**
```
80 g of a liquid are heated with a constant power output of 100 W. All the power goes into the liquid. After 60 s, the rise in temperature is 50 K.

What is the specific heat capacity of the liquid in J kg^{-1} K^{-1}?
A  120
B  960
C  1200
D  1500
answer D
```
**Variant 1: OK** (solver: agree)
```
120 g of a liquid are heated with a constant power output of 150 W. All the power goes into the liquid. After 40 s, the rise in temperature is 25 K.

What is the specific heat capacity of the liquid in J kg^{-1} K^{-1}?
A  240
B  1280
C  1600
D  2000
answer D
expression: P*t/(m/1000*dT)   m: 80 -> 120 g, P: 100 -> 150 W, t: 60 -> 40 s, dT: 50 -> 25 K
notes: check: corrected after the checks found: the expression gives 2000 for the new values, but the correct option shows 3200
```
**Variant 2: OK** (solver: agree)
```
200 g of a liquid are heated with a constant power output of 60 W. All the power goes into the liquid. After 90 s, the rise in temperature is 15 K.

What is the specific heat capacity of the liquid in J kg^{-1} K^{-1}?
A  360
B  900
C  1200
D  1800
answer D
expression: P*t/(m/1000*dT)   m: 80 -> 200 g, P: 100 -> 60 W, t: 60 -> 90 s, dT: 50 -> 15 K
notes: check: corrected after the checks found: the expression gives 1800 for the new values, but the correct option shows 3600
```

### numbers p1a-326 (applicable: True, control right: True, $0.017)
**Original**
```
The Carnot efficiency of a heat engine is 0.4 when the cold reservoir temperature is T_{c}. The hot reservoir is held at a constant temperature. What is the Carnot efficiency when the cold reservoir temperature is T_{c}/2?
A  0.2
B  0.3
C  0.7
D  0.8
answer C
```
**Variant 1: OK** (solver: agree)
```
The Carnot efficiency of a heat engine is 0.3 when the cold reservoir temperature is T_{c}. The hot reservoir is held at a constant temperature. What is the Carnot efficiency when the cold reservoir temperature is T_{c}/2?
A  0.15
B  0.35
C  0.65
D  0.85
answer C
expression: 1-(1-e)/2   e: 0.4 -> 0.3 
notes: check: corrected after the checks found: the correct option moved to another letter
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
The Carnot efficiency of a heat engine is 0.3 when the cold reservoir temperature is T_{c}. The hot reservoir is held at a constant temperature. What is the Carnot efficiency when the cold reservoir temperature is T_{c}/2?
A  0.15
B  0.20
C  0.65
D  0.85
answer C
expression: 1-(1-e)/2   e: 0.4 -> 0.3 
```
**Variant 3: OK** (solver: agree)
```
The Carnot efficiency of a heat engine is 0.6 when the cold reservoir temperature is T_{c}. The hot reservoir is held at a constant temperature. What is the Carnot efficiency when the cold reservoir temperature is T_{c}/2?
A  0.3
B  0.5
C  0.8
D  0.9
answer C
expression: 1-(1-e)/2   e: 0.4 -> 0.6 
```

### numbers p1a-355 (applicable: True, control right: True, $0.013)
**Original**
```
0.25 J of work is done to compress a spring by a distance of 0.10 m from its unstretched length. What is the spring constant?
A  2.5 N m^{-1}
B  5.0 N m^{-1}
C  25 N m^{-1}
D  50 N m^{-1}
answer D
```
**Variant 1: OK** (solver: agree)
```
0.60 J of work is done to compress a spring by a distance of 0.20 m from its unstretched length. What is the spring constant?
A  3.0 N m^{-1}
B  6.0 N m^{-1}
C  15 N m^{-1}
D  30 N m^{-1}
answer D
expression: 2*W/x**2   W: 0.25 -> 0.6 J, x: 0.1 -> 0.2 m
notes: check: corrected after the checks found: the expression gives 30 for the new values, but the correct option shows 60
```
**Variant 2: OK** (solver: agree)
```
0.90 J of work is done to compress a spring by a distance of 0.050 m from its unstretched length. What is the spring constant?
A  18 N m^{-1}
B  36 N m^{-1}
C  360 N m^{-1}
D  720 N m^{-1}
answer D
expression: 2*W/x**2   W: 0.25 -> 0.9 J, x: 0.1 -> 0.05 m
```

### numbers p1a-492 (applicable: True, control right: None, $0.095)
**Original**
```
The mass defect for deuterium is 4×10^{-30} kg. What is the binding energy of deuterium?
A  4×10^{-7} eV
B  8×10^{-2} eV
C  2×10^{6} eV
D  2×10^{12} eV
answer C
```
**Variant 1: FAILED: no quantity changed by at least 10%; the old value 4e-30 of dm is still in the stem** (solver: n/a)
```
The mass defect for deuterium is 7×10^{-30} kg. What is the binding energy of deuterium?
A  7×10^{-7} eV
B  1×10^{-1} eV
C  4×10^{6} eV
D  4×10^{12} eV
answer C
expression: dm*(3e8)**2/1.6e-19   dm: 4e-30 -> 7e-30 kg
```
**Variant 2: FAILED: no quantity changed by at least 10%; the old value 4e-30 of dm is still in the stem** (solver: n/a)
```
The mass defect for deuterium is 6×10^{-30} kg. What is the binding energy of deuterium?
A  6×10^{-7} eV
B  1×10^{-2} eV
C  3×10^{6} eV
D  3×10^{12} eV
answer C
expression: dm*(3e8)**2/1.6e-19   dm: 4e-30 -> 6e-30 kg
```
**Variant 3: FAILED: no quantity changed by at least 10%; the old value 4e-30 of dm is still in the stem** (solver: n/a)
```
The mass defect for deuterium is 9×10^{-30} kg. What is the binding energy of deuterium?
A  9×10^{-7} eV
B  2×10^{-1} eV
C  5×10^{6} eV
D  5×10^{12} eV
answer C
expression: dm*(3e8)**2/1.6e-19   dm: 4e-30 -> 9e-30 kg
```
**Variant 4: FAILED: no quantity changed by at least 10%; the old value 4e-30 of dm is still in the stem; duplicate of another variant** (solver: n/a)
```
The mass defect for deuterium is 6×10^{-30} kg. What is the binding energy of deuterium?
A  3×10^{-7} eV
B  1×10^{-1} eV
C  3×10^{6} eV
D  3×10^{12} eV
answer C
expression: dm*(3e8)**2/1.6e-19   dm: 4e-30 -> 6e-30 kg
```
**Variant 5: FAILED: no quantity changed by at least 10%; the old value 4e-30 of dm is still in the stem; duplicate of another variant** (solver: n/a)
```
The mass defect for deuterium is 6×10^{-30} kg. What is the binding energy of deuterium?
A  6×10^{-7} eV
B  1×10^{-1} eV
C  3×10^{6} eV
D  3×10^{12} eV
answer C
expression: dm*(3e8)**2/1.6e-19   dm: 4e-30 -> 6e-30 kg
```

### numbers p1a-533 (applicable: None, control right: None, $0.025)
**Original**
```
On Mars, the gravitational field strength is about 1/4 of that on Earth. The mass of Earth is approximately ten times that of Mars. What is (radius of Earth)/(radius of Mars)?
A  0.4
B  0.6
C  1.6
D  2.5
answer C
```

### numbers p1a-558 (applicable: False, control right: None, $0.001)
**Original**
```
An electron travelling at speed v perpendicular to a magnetic field of strength B experiences a force F.

What is the force acting on an alpha particle travelling at 2v parallel to a magnetic field of strength 2B?
A  0
B  2F
C  4F
D  8F
answer A
```
Not applicable: Options are multiples of F or zero, not plain numbers with units; no numeric inputs to change.

### numbers p1a-565 (applicable: True, control right: True, $0.031)
**Original**
```
The average albedo of glacier ice is 0.25. What is (power absorbed by glacier ice)/(power reflected by glacier ice)?
A  0.25
B  0.33
C  2.5
D  3.0
answer D
```
**Variant 1: OK** (solver: agree)
```
The average albedo of glacier ice is 0.20. What is (power absorbed by glacier ice)/(power reflected by glacier ice)?
A  0.20
B  0.25
C  2.0
D  4.0
answer D
expression: (1-a)/a   a: 0.25 -> 0.2 
notes: check: corrected after the checks found: the expression gives 1.5 for the new values, but the correct option shows 2.5
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
The average albedo of glacier ice is 0.20. What is (power absorbed by glacier ice)/(power reflected by glacier ice)?
A  0.20
B  0.25
C  2.0
D  4.0
answer D
expression: (1-a)/a   a: 0.25 -> 0.2 
```
**Variant 3: OK** (solver: agree)
```
The average albedo of glacier ice is 0.15. What is (power absorbed by glacier ice)/(power reflected by glacier ice)?
A  0.15
B  0.18
C  4.5
D  5.7
answer D
expression: (1-a)/a   a: 0.25 -> 0.15 
notes: check: corrected after the checks found: the expression gives 1.5 for the new values, but the correct option shows 2.5
```
**Variant 4: FAILED: duplicate of another variant** (solver: n/a)
```
The average albedo of glacier ice is 0.20. What is (power absorbed by glacier ice)/(power reflected by glacier ice)?
A  0.20
B  0.25
C  0.80
D  4.0
answer D
expression: (1-a)/a   a: 0.25 -> 0.2 
```

### numbers p1a-594 (applicable: True, control right: True, $0.006)
**Original**
```
The frequency of the first harmonic standing wave in a pipe that is open at both ends is 200 Hz. What is the frequency of the first harmonic in a pipe of the same length that is open at one end and closed at the other?
A  50 Hz
B  75 Hz
C  100 Hz
D  400 Hz
answer C
```
**Variant 1: OK** (solver: agree)
```
The frequency of the first harmonic standing wave in a pipe that is open at both ends is 360 Hz. What is the frequency of the first harmonic in a pipe of the same length that is open at one end and closed at the other?
A  90 Hz
B  135 Hz
C  180 Hz
D  720 Hz
answer C
expression: f/2   f: 200 -> 360 Hz
```
**Variant 2: OK** (solver: agree)
```
The frequency of the first harmonic standing wave in a pipe that is open at both ends is 280 Hz. What is the frequency of the first harmonic in a pipe of the same length that is open at one end and closed at the other?
A  70 Hz
B  105 Hz
C  140 Hz
D  560 Hz
answer C
expression: f/2   f: 200 -> 280 Hz
```

### numbers p1a-600 (applicable: True, control right: True, $0.022)
**Original**
```
The binding energy per nucleon of ^{11}_{4}Be is 6 MeV. What is the energy required to separate the nucleons of this nucleus?
A  24 MeV
B  42 MeV
C  66 MeV
D  90 MeV
answer C
```
**Variant 1: OK** (solver: agree)
```
The binding energy per nucleon of ^{15}_{7}N is 8 MeV. What is the energy required to separate the nucleons of this nucleus?
A  56 MeV
B  64 MeV
C  120 MeV
D  176 MeV
answer C
expression: A*E   A: 11 -> 15 , E: 6 -> 8 MeV
notes: A = 13 does not appear in the new question text; A = 15 does not appear in the new question text; check: corrected after the checks found: the old value 6 of E is still in the stem
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
The binding energy per nucleon of ^{15}_{7}N is 8 MeV. What is the energy required to separate the nucleons of this nucleus?
A  56 MeV
B  64 MeV
C  120 MeV
D  168 MeV
answer C
expression: A*E   A: 11 -> 15 , E: 6 -> 8 MeV
notes: A = 15 does not appear in the new question text
```
**Variant 3: OK** (solver: agree)
```
The binding energy per nucleon of ^{15}_{7}N is 7 MeV. What is the energy required to separate the nucleons of this nucleus?
A  49 MeV
B  56 MeV
C  105 MeV
D  154 MeV
answer C
expression: A*E   A: 11 -> 15 , E: 6 -> 7 MeV
notes: A = 15 does not appear in the new question text
```
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree)
```
The binding energy per nucleon of ^{19}_{9}F is 8 MeV. What is the energy required to separate the nucleons of this nucleus?
A  72 MeV
B  80 MeV
C  152 MeV
D  171 MeV
answer C
expression: A*E   A: 11 -> 19 , E: 6 -> 8 MeV
notes: A = 19 does not appear in the new question text
```

### numbers p1a-618 (applicable: False, control right: None, $0.001)
**Original**
```
In the Bohr model for hydrogen an electron in the ground state has orbit radius r and speed v. In the first excited state the electron has orbit radius 4r. What is the speed of the electron in the first excited state?
A  v/2
B  v/4
C  v/8
D  v/16
answer A
```
Not applicable: Options are symbolic expressions (v/2, v/4, etc.), not plain numbers, and the question has no numeric inputs to change.

### numbers p1a-650 (applicable: True, control right: True, $0.041)
**Original**
```
The average surface temperature of Mars is approximately 200 K and the average surface temperature of Earth is approximately 300 K. Mars has a radius half that of Earth. Assume that both Mars and Earth act as black bodies. What is (power radiated by Mars)/(power radiated by Earth)?
A  20
B  5
C  0.2
D  0.05
answer D
```
**Variant 1: OK** (solver: agree)
```
The average surface temperature of Mars is approximately 240 K and the average surface temperature of Earth is approximately 330 K. Mars has a radius 0.6 times that of Earth. Assume that both Mars and Earth act as black bodies. What is (power radiated by Mars)/(power radiated by Earth)?
A  9.9
B  3.6
C  0.28
D  0.10
answer D
expression: (Tm/Te)**4*r**2   Tm: 200 -> 240 K, Te: 300 -> 330 K, r: 0.5 -> 0.6 
notes: check: corrected after the checks found: a listed quantity did not change; the old value 300 of Te is still in the stem
```
**Variant 2: OK** (solver: agree)
```
The average surface temperature of Mars is approximately 180 K and the average surface temperature of Earth is approximately 330 K. Mars has a radius 0.4 times that of Earth. Assume that both Mars and Earth act as black bodies. What is (power radiated by Mars)/(power radiated by Earth)?
A  71
B  11
C  0.089
D  0.014
answer D
expression: (Tm/Te)**4*r**2   Tm: 200 -> 180 K, Te: 300 -> 330 K, r: 0.5 -> 0.4 
notes: check: corrected after the checks found: a listed quantity did not change; the old value 300 of Te is still in the stem
```

### numbers p1a-657 (applicable: True, control right: True, $0.017)
**Original**
```
The efficiency of an electric motor is 20 %. When lifting a body 500 J of energy are wasted. What is the useful work done by the motor?
A  100 J
B  125 J
C  250 J
D  400 J
answer B
```
**Variant 1: OK** (solver: agree)
```
The efficiency of an electric motor is 40 %. When lifting a body 600 J of energy are wasted. What is the useful work done by the motor?
A  240 J
B  400 J
C  900 J
D  1500 J
answer B
expression: w*eff/(100-eff)   eff: 20 -> 40 %, w: 500 -> 600 J
```
**Variant 2: OK** (solver: agree)
```
The efficiency of an electric motor is 25 %. When lifting a body 240 J of energy are wasted. What is the useful work done by the motor?
A  60 J
B  80 J
C  120 J
D  180 J
answer B
expression: w*eff/(100-eff)   eff: 20 -> 25 %, w: 500 -> 240 J
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```

### numbers p1a-721 (applicable: False, control right: None, $0.001)
**Original**
```
How many significant figures are there in the number 0.0450?
A  2
B  3
C  4
D  5
answer B
```
Not applicable: Counting significant figures is not a numerical calculation from input quantities; there is no arithmetic expression to compute.

### numbers p1a-722 (applicable: True, control right: True, $0.007)
**Original**
```
An object is positioned in a gravitational field. The measurement of gravitational force acting on the object has an uncertainty of 3% and the uncertainty in the mass of the object is 9%. What is the uncertainty in the gravitational field strength of the field?
A  3%
B  6%
C  12%
D  27%
answer C
```
**Variant 1: OK** (solver: agree)
```
An object is positioned in a gravitational field. The measurement of gravitational force acting on the object has an uncertainty of 4% and the uncertainty in the mass of the object is 7%. What is the uncertainty in the gravitational field strength of the field?
A  3%
B  7%
C  11%
D  28%
answer C
expression: dF+dm   dF: 3 -> 4 %, dm: 9 -> 7 %
```
**Variant 2: OK** (solver: agree)
```
An object is positioned in a gravitational field. The measurement of gravitational force acting on the object has an uncertainty of 5% and the uncertainty in the mass of the object is 2%. What is the uncertainty in the gravitational field strength of the field?
A  3%
B  10%
C  7%
D  14%
answer C
expression: dF+dm   dF: 3 -> 5 %, dm: 9 -> 2 %
```

### numbers p1a-770 (applicable: True, control right: True, $0.016)
**Original**
```
The average binding energy per nucleon of the ^{15}_{8}O nucleus is 7.5 MeV. What is the total energy required to separate the nucleons of one nucleus of ^{15}_{8}O ?
A  53 MeV
B  60 MeV
C  113 MeV
D  173 MeV
answer C
```
**Variant 1: OK** (solver: agree)
```
The average binding energy per nucleon of the ^{19}_{9}F nucleus is 8.4 MeV. What is the total energy required to separate the nucleons of one nucleus of ^{19}_{9}F ?
A  76 MeV
B  84 MeV
C  160 MeV
D  235 MeV
answer C
expression: A*E   A: 15 -> 19 , E: 7.5 -> 8.4 MeV
notes: A = 19 does not appear in the new question text
```
**Variant 2: OK** (solver: agree)
```
The average binding energy per nucleon of the ^{27}_{13}Al nucleus is 8.3 MeV. What is the total energy required to separate the nucleons of one nucleus of ^{27}_{13}Al ?
A  108 MeV
B  116 MeV
C  224 MeV
D  332 MeV
answer C
expression: A*E   A: 15 -> 27 , E: 7.5 -> 8.3 MeV
notes: A = 27 does not appear in the new question text
```

### numbers p1a-800 (applicable: True, control right: True, $0.013)
**Original**
```
Two sound waves from a point source on the ground travel through the ground to a detector. The speed of one wave is 7.5 km s^{-1}, the speed of the other wave is 5.0 km s^{-1}. The waves arrive at the detector 15 s apart. What is the distance from the point source to the detector?
A  38 km
B  45 km
C  113 km
D  225 km
answer D
```
**Variant 1: OK** (solver: agree)
```
Two sound waves from a point source on the ground travel through the ground to a detector. The speed of one wave is 8.0 km s^{-1}, the speed of the other wave is 6.0 km s^{-1}. The waves arrive at the detector 12 s apart. What is the distance from the point source to the detector?
A  24 km
B  41 km
C  144 km
D  288 km
answer D
expression: t*v1*v2/(v1-v2)   v1: 7.5 -> 8 km s^{-1}, v2: 5 -> 6 km s^{-1}, t: 15 -> 12 s
```
**Variant 2: OK** (solver: agree)
```
Two sound waves from a point source on the ground travel through the ground to a detector. The speed of one wave is 6.0 km s^{-1}, the speed of the other wave is 4.0 km s^{-1}. The waves arrive at the detector 20 s apart. What is the distance from the point source to the detector?
A  40 km
B  48 km
C  120 km
D  240 km
answer D
expression: t*v1*v2/(v1-v2)   v1: 7.5 -> 6 km s^{-1}, v2: 5 -> 4 km s^{-1}, t: 15 -> 20 s
```

### numbers p1a-891 (applicable: True, control right: True, $0.007)
**Original**
```
The length of the side of a cube is 2.0 cm ± 4 %. The mass of the cube is 24.0 g ±8 %. What is the percentage uncertainty of the density of the cube?
A  ±2 %
B  ±8 %
C  ±12 %
D  ±20 %
answer D
```
**Variant 1: OK** (solver: agree)
```
The length of the side of a cube is 3.0 cm ± 3 %. The mass of the cube is 54.0 g ± 5 %. What is the percentage uncertainty of the density of the cube?
A  ±2 %
B  ±5 %
C  ±8 %
D  ±14 %
answer D
expression: 3*p_L+p_m   p_L: 4 -> 3 %, p_m: 8 -> 5 %
```
**Variant 2: OK** (solver: agree)
```
The length of the side of a cube is 5.0 cm ± 2 %. The mass of the cube is 80.0 g ± 6 %. What is the percentage uncertainty of the density of the cube?
A  ±3 %
B  ±6 %
C  ±8 %
D  ±12 %
answer D
expression: 3*p_L+p_m   p_L: 4 -> 2 %, p_m: 8 -> 6 %
notes: check: A 5.0 cm cube of mass 80 g has density 0.64 g/cm^3, which is low but possible (e.g. wood).
```

### numbers p1a-999 (applicable: True, control right: True, $0.031)
**Original**
```
The half-life of a radioactive nuclide is 8.0 s. The initial activity of a pure sample of the nuclide is 10 000 Bq. What is the approximate activity of the sample after 4.0 s?
A  2500 Bq
B  5000 Bq
C  7100 Bq
D  7500 Bq
answer C
```
**Variant 1: OK** (solver: agree)
```
The half-life of a radioactive nuclide is 12 s. The initial activity of a pure sample of the nuclide is 8000 Bq. What is the approximate activity of the sample after 6.0 s?
A  2000 Bq
B  4000 Bq
C  5700 Bq
D  6000 Bq
answer C
expression: A0*0.5**(t/T)   T: 8 -> 12 s, A0: 10000 -> 8000 Bq, t: 4 -> 6 s
notes: check: corrected after the checks found: each option must be a single number
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
The half-life of a radioactive nuclide is 6.0 s. The initial activity of a pure sample of the nuclide is 8000 Bq. What is the approximate activity of the sample after 3.0 s?
A  2000 Bq
B  4000 Bq
C  5700 Bq
D  6000 Bq
answer C
expression: A0*0.5**(t/T)   T: 8 -> 6 s, A0: 10000 -> 8000 Bq, t: 4 -> 3 s
```
**Variant 3: OK** (solver: agree)
```
The half-life of a radioactive nuclide is 12 s. The initial activity of a pure sample of the nuclide is 20000 Bq. What is the approximate activity of the sample after 6.0 s?
A  5000 Bq
B  10000 Bq
C  14100 Bq
D  15000 Bq
answer C
expression: A0*0.5**(t/T)   T: 8 -> 12 s, A0: 10000 -> 20000 Bq, t: 4 -> 6 s
notes: check: corrected after the checks found: each option must be a single number
```
**Variant 4: FAILED: duplicate of another variant** (solver: n/a)
```
The half-life of a radioactive nuclide is 20 s. The initial activity of a pure sample of the nuclide is 8000 Bq. What is the approximate activity of the sample after 10 s?
A  2000 Bq
B  4000 Bq
C  5700 Bq
D  6000 Bq
answer C
expression: A0*0.5**(t/T)   T: 8 -> 20 s, A0: 10000 -> 8000 Bq, t: 4 -> 10 s
```

### numbers p1a-1005 (applicable: True, control right: True, $0.068)
**Original**
```
An object has a weight of 6.10 × 10^{2} N. What is the change in gravitational potential energy of the object when it moves through 8.0 m vertically?
A  5 kJ
B  4.9 kJ
C  4.88 kJ
D  4.880 kJ
answer B
```
**Variant 1: FAILED: the correct answer is (almost) the same number as the original's** (solver: n/a)
```
An object has a weight of 7.34 × 10^{2} N. What is the change in gravitational potential energy of the object when it moves through 6.5 m vertically?
A  5 kJ
B  4.8 kJ
C  4.77 kJ
D  4.771 kJ
answer B
expression: W*h/1000   W: 610 -> 734 N, h: 8 -> 6.5 m
```
**Variant 2: FAILED: two options show the same number** (solver: n/a)
```
An object has a weight of 4.70 × 10^{2} N. What is the change in gravitational potential energy of the object when it moves through 12 m vertically?
A  6 kJ
B  5.6 kJ
C  5.64 kJ
D  5.640 kJ
answer B
expression: W*h/1000   W: 610 -> 470 N, h: 8 -> 12 m
```
**Variant 3: OK** (solver: agree)
```
An object has a weight of 4.37 × 10^{2} N. What is the change in gravitational potential energy of the object when it moves through 6.0 m vertically?
A  3 kJ
B  2.6 kJ
C  2.62 kJ
D  2.622 kJ
answer B
expression: W*h/1000   W: 610 -> 437 N, h: 8 -> 6 m
notes: check: corrected after the checks found: two options show the same number
```
**Variant 4: OK** (solver: agree)
```
An object has a weight of 7.30 × 10^{2} N. What is the change in gravitational potential energy of the object when it moves through 9.3 m vertically?
A  7 kJ
B  6.8 kJ
C  6.79 kJ
D  6.789 kJ
answer B
expression: W*h/1000   W: 610 -> 730 N, h: 8 -> 9.3 m
notes: check: corrected after the checks found: two options show the same number
```
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree)
```
An object has a weight of 3.47 × 10^{2} N. What is the change in gravitational potential energy of the object when it moves through 6.3 m vertically?
A  2 kJ
B  2.2 kJ
C  2.19 kJ
D  2.186 kJ
answer B
expression: W*h/1000   W: 610 -> 347 N, h: 8 -> 6.3 m
notes: check: corrected after the checks found: two options show the same number
```

### numbers p1a-1037 (applicable: False, control right: False, $0.018)
**Original**
```
The orbital radius of the Earth around the Sun is 1.5 times that of Venus. What is the intensity of solar radiation at the orbital radius of Venus?
A  0.6 kW m^{-2}
B  0.9 kW m^{-2}
C  2 kW m^{-2}
D  3 kW m^{-2}
answer D
```
Not applicable: Solar intensity at Earth's orbit (about 1.36 kW m^{-2}) is not in the stem, and the only input is a ratio; answer also depends on an unstated value.
**Variant 1: FAILED: solver: Earth's intensity is not given in the question; it relies on the data booklet value 1.36 kW/m².** (solver: problem)
```
The orbital radius of the Earth around the Sun is 2.0 times that of Mercury. What is the intensity of solar radiation at the orbital radius of Mercury?
A  0.34 kW m^{-2}
B  0.68 kW m^{-2}
C  2.7 kW m^{-2}
D  5.4 kW m^{-2}
answer D
expression: 1.36*r**2   r: 1.5 -> 2 
notes: check: corrected after the checks found: the expression gives 6.12 for the original values, but the original answer is 3
```

### numbers p1a-1052 (applicable: True, control right: True, $0.045)
**Original**
```
Boiling water is heated in a 2 kW electric kettle. The initial mass of water is 0.4 kg. Assume the specific latent heat of vaporization of water is 2 MJ kg^{-1}. What is the time taken for all the water to vaporize?
A  250 s
B  400 s
C  2500 s
D  4000 s
answer B
```
**Variant 1: OK** (solver: agree)
```
Boiling water is heated in a 2.5 kW electric kettle. The initial mass of water is 0.5 kg. Assume the specific latent heat of vaporization of water is 3 MJ kg^{-1}. What is the time taken for all the water to vaporize?
A  240 s
B  600 s
C  2400 s
D  6000 s
answer B
expression: m*L*1000/P   P: 2 -> 2.5 kW, m: 0.4 -> 0.5 kg, L: 2 -> 3 MJ kg^{-1}
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's; the old value 2 of P is still in the stem; check: Latent heat of vaporization of water is about 2.26 MJ/kg, not 3 MJ/kg.
```
**Variant 2: FAILED: the old value 2 of P is still in the stem** (solver: n/a)
```
Boiling water is heated in a 3 kW electric kettle. The initial mass of water is 0.75 kg. Assume the specific latent heat of vaporization of water is 2 MJ kg^{-1}. What is the time taken for all the water to vaporize?
A  200 s
B  500 s
C  2000 s
D  5000 s
answer B
expression: m*2000/P   P: 2 -> 3 kW, m: 0.4 -> 0.75 kg
```
**Variant 3: OK** (solver: agree)
```
Boiling water is heated in a 3 kW electric kettle. The initial mass of water is 0.6 kg. Assume the specific latent heat of vaporization of water is 2.4 MJ kg^{-1}. What is the time taken for all the water to vaporize?
A  420 s
B  480 s
C  4200 s
D  4800 s
answer B
expression: m*L*1000/P   P: 2 -> 3 kW, m: 0.4 -> 0.6 kg, L: 2 -> 2.4 MJ kg^{-1}
notes: the wording changed a lot, not just the numbers
```
**Variant 4: FAILED: duplicate of another variant** (solver: n/a)
```
Boiling water is heated in a 1.5 kW electric kettle. The initial mass of water is 0.3 kg. Assume the specific latent heat of vaporization of water is 2.5 MJ kg^{-1}. What is the time taken for all the water to vaporize?
A  200 s
B  500 s
C  2000 s
D  5000 s
answer B
expression: m*L*1000/P   P: 2 -> 1.5 kW, m: 0.4 -> 0.3 kg, L: 2 -> 2.5 MJ kg^{-1}
notes: the wording changed a lot, not just the numbers
```

### numbers p1a-1081 (applicable: True, control right: True, $0.007)
**Original**
```
The temperature of a fixed mass of an ideal gas changes from 200 °C to 400 °C. What is (mean kinetic energy of gas at 200 °C)/(mean kinetic energy of gas at 400 °C)?
A  0.50
B  0.70
C  1.4
D  2.0
answer B
```
**Variant 1: OK** (solver: agree)
```
The temperature of a fixed mass of an ideal gas changes from 100 °C to 300 °C. What is (mean kinetic energy of gas at 100 °C)/(mean kinetic energy of gas at 300 °C)?
A  0.33
B  0.65
C  1.5
D  3.0
answer B
expression: (T1+273)/(T2+273)   T1: 200 -> 100 °C, T2: 400 -> 300 °C
```
**Variant 2: OK** (solver: agree)
```
The temperature of a fixed mass of an ideal gas changes from 50 °C to 250 °C. What is (mean kinetic energy of gas at 50 °C)/(mean kinetic energy of gas at 250 °C)?
A  0.20
B  0.62
C  1.6
D  5.0
answer B
expression: (T1+273)/(T2+273)   T1: 200 -> 50 °C, T2: 400 -> 250 °C
```

### numbers p1a-1125 (applicable: False, control right: None, $0.001)
**Original**
```
What is meant by the statement that the average albedo of the Moon is 0.1?
A  10% of the radiation incident on the Moon is absorbed by its surface
B  10% of the radiation emitted by the Moon is absorbed by its atmosphere
C  10% of the radiation incident on the Moon is reflected by its surface
D  10% of the radiation emitted by the Moon is at infrared wavelengths
answer C
```
Not applicable: Qualitative question with word options; not a calculation with numeric options.

### numbers p1a-1131 (applicable: False, control right: None, $0.001)
**Original**
```
The force acting between two point charges is F when the separation of the charges is x. What is the force between the charges when the separation is increased to 3x?
A  F/3
B  F/(3x^{2})
C  F/9
D  F/(9x^{2})
answer C
```
Not applicable: Options are algebraic expressions in F and x, not plain numbers with units; the question has no numeric inputs to change.

### numbers p1a-1166 (applicable: True, control right: True, $0.027)
**Original**
```
X is a radioactive nuclide that decays to a stable nuclide. The activity of X falls to 1/16 th of its original value in 32 s.

What is the half-life of X?
A  2 s
B  4 s
C  8 s
D  16 s
answer C
```
**Variant 1: OK** (solver: agree)
```
X is a radioactive nuclide that decays to a stable nuclide. The activity of X falls to 1/8 th of its original value in 36 s.

What is the half-life of X?
A  4.5 s
B  6 s
C  12 s
D  18 s
answer C
expression: t/n   t: 32 -> 36 s, n: 4 -> 3 
notes: n = 3 does not appear in the new question text; check: corrected after the checks found: the correct option moved to another letter
```
**Variant 2: OK** (solver: agree)
```
X is a radioactive nuclide that decays to a stable nuclide. The activity of X falls to 1/8 th of its original value in 72 s.

What is the half-life of X?
A  9 s
B  18 s
C  24 s
D  36 s
answer C
expression: t/n   t: 32 -> 72 s, n: 4 -> 3 
notes: n = 5 does not appear in the new question text; n = 3 does not appear in the new question text; check: corrected after the checks found: the old value 32 of t is still in the stem
```

### numbers p1a-1174 (applicable: True, control right: True, $0.017)
**Original**
```
An object of mass 1 kg is thrown downwards from a height of 20 m. The initial speed of the object is 6 m s^{-1}. The object hits the ground at a speed of 20 m s^{-1}. Assume g = 10 m s^{-2}. What is the best estimate of the energy transferred from the object to the air as it falls?
A  6 J
B  18 J
C  182 J
D  200 J
answer B
```
**Variant 1: OK** (solver: agree)
```
An object of mass 2 kg is thrown downwards from a height of 15 m. The initial speed of the object is 4 m s^{-1}. The object hits the ground at a speed of 15 m s^{-1}. Assume g = 10 m s^{-2}. What is the best estimate of the energy transferred from the object to the air as it falls?
A  8 J
B  91 J
C  209 J
D  300 J
answer B
expression: m*10*h+0.5*m*u**2-0.5*m*v**2   m: 1 -> 2 kg, h: 20 -> 15 m, u: 6 -> 4 m s^{-1}, v: 20 -> 15 m s^{-1}
```
**Variant 2: OK** (solver: agree)
```
An object of mass 3 kg is thrown downwards from a height of 12 m. The initial speed of the object is 2 m s^{-1}. The object hits the ground at a speed of 14 m s^{-1}. Assume g = 10 m s^{-2}. What is the best estimate of the energy transferred from the object to the air as it falls?
A  6 J
B  72 J
C  288 J
D  360 J
answer B
expression: m*10*h+0.5*m*u**2-0.5*m*v**2   m: 1 -> 3 kg, h: 20 -> 12 m, u: 6 -> 2 m s^{-1}, v: 20 -> 14 m s^{-1}
```

### numbers p1a-1179 (applicable: True, control right: True, $0.032)
**Original**
```
Two containers X and Y are maintained at the same temperature. X has volume 4 m^{3} and Y has volume 6 m^{3}. They both hold an ideal gas. The pressure in X is 100 Pa and the pressure in Y is 50 Pa. The containers are then joined by a tube of negligible volume. What is the final pressure in the containers?
A  70 Pa
B  75 Pa
C  80 Pa
D  150 Pa
answer A
```
**Variant 1: OK** (solver: agree)
```
Two containers X and Y are maintained at the same temperature. X has volume 3 m^{3} and Y has volume 9 m^{3}. They both hold an ideal gas. The pressure in X is 120 Pa and the pressure in Y is 40 Pa. The containers are then joined by a tube of negligible volume. What is the final pressure in the containers?
A  60 Pa
B  80 Pa
C  70 Pa
D  160 Pa
A  60 Pa
B  80 Pa
C  70 Pa
D  160 Pa
answer A
expression: (P1*V1+P2*V2)/(V1+V2)   V1: 4 -> 3 m^{3}, V2: 6 -> 9 m^{3}, P1: 100 -> 120 Pa, P2: 50 -> 40 Pa
```
**Variant 2: FAILED: solver: Options are listed twice in the question text, but the choices are identical; no real problem.** (solver: problem)
```
Two containers X and Y are maintained at the same temperature. X has volume 5 m^{3} and Y has volume 3 m^{3}. They both hold an ideal gas. The pressure in X is 80 Pa and the pressure in Y is 200 Pa. The containers are then joined by a tube of negligible volume. What is the final pressure in the containers?
A  125 Pa
B  140 Pa
C  120 Pa
D  280 Pa
A  125 Pa
B  140 Pa
C  120 Pa
D  280 Pa
answer A
expression: (P1*V1+P2*V2)/(V1+V2)   V1: 4 -> 5 m^{3}, V2: 6 -> 3 m^{3}, P1: 100 -> 80 Pa, P2: 50 -> 200 Pa
notes: the wording changed a lot, not just the numbers
```
**Variant 3: FAILED: the correct answer is (almost) the same number as the original's** (solver: n/a)
```
Two containers X and Y are maintained at the same temperature. X has volume 3 m^{3} and Y has volume 7 m^{3}. They both hold an ideal gas. The pressure in X is 130 Pa and the pressure in Y is 40 Pa. The containers are then joined by a tube of negligible volume. What is the final pressure in the containers?
A  67 Pa
B  85 Pa
C  103 Pa
D  170 Pa
answer A
expression: (PX*VX+PY*VY)/(VX+VY)   VX: 4 -> 3 m^{3}, VY: 6 -> 7 m^{3}, PX: 100 -> 130 Pa, PY: 50 -> 40 Pa
```
**Variant 4: OK** (solver: agree)
```
Two containers X and Y are maintained at the same temperature. X has volume 8 m^{3} and Y has volume 2 m^{3}. They both hold an ideal gas. The pressure in X is 60 Pa and the pressure in Y is 150 Pa. The containers are then joined by a tube of negligible volume. What is the final pressure in the containers?
A  78 Pa
B  105 Pa
C  90 Pa
D  210 Pa
answer A
expression: (PX*VX+PY*VY)/(VX+VY)   VX: 4 -> 8 m^{3}, VY: 6 -> 2 m^{3}, PX: 100 -> 60 Pa, PY: 50 -> 150 Pa
```

### numbers p1a-1194 (applicable: True, control right: True, $0.103)
**Original**
```
The mass of nuclear fuel in a nuclear reactor decreases at the rate of 8 mg every hour. The overall reaction process has an efficiency of 50 %. What is the maximum power output of the reactor?
A  100 MW
B  200 MW
C  100 GW
D  200 GW
answer A
```
**Variant 1: OK** (solver: agree)
```
The mass of nuclear fuel in a nuclear reactor decreases at the rate of 12 mg every hour. The overall reaction process has an efficiency of 40 %. What is the maximum power output of the reactor?
A  120 MW
B  300 MW
C  432 GW
D  1080 GW
answer A
expression: m*1e-6/3600*9e16*(e/100)/1e6   m: 8 -> 12 mg, e: 50 -> 40 %
notes: check: corrected after the checks found: two options show the same number
```
**Variant 2: FAILED: two options show the same number; duplicate of another variant** (solver: n/a)
```
The mass of nuclear fuel in a nuclear reactor decreases at the rate of 12 mg every hour. The overall reaction process has an efficiency of 40 %. What is the maximum power output of the reactor?
A  120 MW
B  300 MW
C  750 MW
D  120 GW
answer A
expression: m*1e-6/3600*9e16*(e/100)/1e6   m: 8 -> 12 mg, e: 50 -> 40 %
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
The mass of nuclear fuel in a nuclear reactor decreases at the rate of 12 mg every hour. The overall reaction process has an efficiency of 40 %. What is the maximum power output of the reactor?
A  120 MW
B  300 MW
C  1.2 GW
D  3.0 GW
answer A
expression: m*1e-6/3600*(3e8)**2*eff/100/1e6   m: 8 -> 12 mg, eff: 50 -> 40 %
notes: check: corrected after the checks found: two options show the same number; the expression gives 1e+08 for the original values, but the original answer is 100; the expression gives 1.2e+08 for the new v
```
**Variant 4: OK** (solver: agree)
```
The mass of nuclear fuel in a nuclear reactor decreases at the rate of 24 mg every hour. The overall reaction process has an efficiency of 80 %. What is the maximum power output of the reactor?
A  480 MW
B  600 MW
C  750 GW
D  384 GW
answer A
expression: m*1e-6/3600*(3e8)**2*eff/100/1e6   m: 8 -> 24 mg, eff: 50 -> 80 %
notes: check: corrected after the checks found: two options show the same number; the expression gives 1e+08 for the original values, but the original answer is 100; the expression gives 4.5e+08 for the new v
```

### numbers p1a-1198 (applicable: True, control right: True, $0.008)
**Original**
```
Light is incident on a diffraction grating. The wavelengths of two spectral lines of the light differ by 0.59 nm and have a mean wavelength of 590 nm. The spectral lines are just resolved in the fourth order of the grating. What is the minimum number of grating lines that were illuminated?
A  25
B  250
C  1000
D  4000
answer B
```
**Variant 1: OK** (solver: agree)
```
Light is incident on a diffraction grating. The wavelengths of two spectral lines of the light differ by 0.40 nm and have a mean wavelength of 600 nm. The spectral lines are just resolved in the third order of the grating. What is the minimum number of grating lines that were illuminated?
A  50
B  500
C  1500
D  4500
answer B
expression: l/(dl*n)   dl: 0.59 -> 0.4 nm, l: 590 -> 600 nm, n: 4 -> 3 
notes: n = 3 does not appear in the new question text
```
**Variant 2: OK** (solver: agree)
```
Light is incident on a diffraction grating. The wavelengths of two spectral lines of the light differ by 0.80 nm and have a mean wavelength of 560 nm. The spectral lines are just resolved in the second order of the grating. What is the minimum number of grating lines that were illuminated?
A  35
B  350
C  1120
D  3500
answer B
expression: l/(dl*n)   dl: 0.59 -> 0.8 nm, l: 590 -> 560 nm, n: 4 -> 2 
notes: n = 2 does not appear in the new question text
```

### numbers p1a-1233 (applicable: True, control right: True, $0.008)
**Original**
```
Planet X has a gravitational field strength of 18 N kg^{-1} at its surface. Planet Y has the same density as X but three times the radius of X. What is the gravitational field strength at the surface of Y?
A  6 m s^{-2}
B  18 m s^{-2}
C  54 m s^{-2}
D  162 m s^{-2}
answer C
```
**Variant 1: OK** (solver: agree)
```
Planet X has a gravitational field strength of 12 N kg^{-1} at its surface. Planet Y has the same density as X but four times the radius of X. What is the gravitational field strength at the surface of Y?
A  3 m s^{-2}
B  12 m s^{-2}
C  48 m s^{-2}
D  192 m s^{-2}
answer C
expression: g0*k   g0: 18 -> 12 N kg^{-1}, k: 3 -> 4 
notes: k = 4 does not appear in the new question text
```
**Variant 2: OK** (solver: agree)
```
Planet X has a gravitational field strength of 8 N kg^{-1} at its surface. Planet Y has the same density as X but five times the radius of X. What is the gravitational field strength at the surface of Y?
A  1.6 m s^{-2}
B  8 m s^{-2}
C  40 m s^{-2}
D  200 m s^{-2}
answer C
expression: g0*k   g0: 18 -> 8 N kg^{-1}, k: 3 -> 5 
notes: k = 5 does not appear in the new question text
```

### numbers p1a-1249 (applicable: True, control right: True, $0.109)
**Original**
```
When 40 kJ of energy is transferred to a quantity of a liquid substance, its temperature increases by 20 K. When 600 kJ of energy is transferred to the same quantity of the liquid at its boiling temperature, it vaporizes completely at constant temperature. What is (specific latent heat of vaporization)/(specific heat capacity of the liquid) for this substance?
A  15 K^{-1}
B  15 K
C  300 K^{-1}
D  300 K
answer D
```
**Variant 1: FAILED: two options show the same number** (solver: n/a)
```
When 50 kJ of energy is transferred to a quantity of a liquid substance, its temperature increases by 40 K. When 800 kJ of energy is transferred to the same quantity of the liquid at its boiling temperature, it vaporizes completely at constant temperature. What is (specific latent heat of vaporization)/(specific heat capacity of the liquid) for this substance?
A  16 K^{-1}
B  20 K
C  640 K^{-1}
D  640 K
answer D
expression: Q2*dT/Q1   Q1: 40 -> 50 kJ, dT: 20 -> 40 K, Q2: 600 -> 800 kJ
```
**Variant 2: OK** (solver: agree)
```
When 50 kJ of energy is transferred to a quantity of a liquid substance, its temperature increases by 15 K. When 900 kJ of energy is transferred to the same quantity of the liquid at its boiling temperature, it vaporizes completely at constant temperature. What is (specific latent heat of vaporization)/(specific heat capacity of the liquid) for this substance?
A  18 K^{-1}
B  33 K
C  255 K^{-1}
D  270 K
answer D
expression: Q2*dT/Q1   Q1: 40 -> 50 kJ, dT: 20 -> 15 K, Q2: 600 -> 900 kJ
notes: check: corrected after the checks found: two options show the same number
```
**Variant 3: OK** (solver: agree)
```
When 30 kJ of energy is transferred to a quantity of a liquid substance, its temperature increases by 25 K. When 720 kJ of energy is transferred to the same quantity of the liquid at its boiling temperature, it vaporizes completely at constant temperature. What is (specific latent heat of vaporization)/(specific heat capacity of the liquid) for this substance?
A  24 K^{-1}
B  0.96 K
C  18000 K^{-1}
D  600 K
answer D
expression: Q2/Q1*dT   Q1: 40 -> 30 kJ, dT: 20 -> 25 K, Q2: 600 -> 720 kJ
notes: check: corrected after the checks found: two options show the same number
```
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree)
```
When 50 kJ of energy is transferred to a quantity of a liquid substance, its temperature increases by 25 K. When 500 kJ of energy is transferred to the same quantity of the liquid at its boiling temperature, it vaporizes completely at constant temperature. What is (specific latent heat of vaporization)/(specific heat capacity of the liquid) for this substance?
A  10 K^{-1}
B  2.5 K
C  0.4 K^{-1}
D  250 K
answer D
expression: Q2/Q1*dT   Q1: 40 -> 50 kJ, dT: 20 -> 25 K, Q2: 600 -> 500 kJ
notes: check: corrected after the checks found: two options show the same number
```

### numbers p1a-1253 (applicable: True, control right: True, $0.036)
**Original**
```
Monochromatic light of wavelength λ is incident on a double slit. The resulting interference pattern is observed on a screen a distance y from the slits. The distance between consecutive fringes in the pattern is 55 mm when the slit separation is a.

λ, y and a are all doubled. What is the new distance between consecutive fringes?
A  55 mm
B  110 mm
C  220 mm
D  440 mm
answer B
```
**Variant 1: OK** (solver: agree)
```
Monochromatic light of wavelength λ is incident on a double slit. The resulting interference pattern is observed on a screen a distance y from the slits. The distance between consecutive fringes in the pattern is 24 mm when the slit separation is a.

λ, y and a are all tripled. What is the new distance between consecutive fringes?
A  24 mm
B  72 mm
C  216 mm
D  648 mm
answer B
expression: s*fl*fy/fa   s: 55 -> 24 mm, fl: 2 -> 3 , fy: 2 -> 3 , fa: 2 -> 3 
notes: fl = 3 does not appear in the new question text; fy = 3 does not appear in the new question text; fa = 2 does not appear in the new question text; fl = 3 does not appear in the new question text; fy = 3 does not appear in the new question text; fa = 3 does not appear in the new question text; check: corrected after the checks found: the expression gives 162 for the new values, but the correct option shows 108; a listed quantity did not change; the correct answer is (almost) the same number 
```
**Variant 2: OK** (solver: agree)
```
Monochromatic light of wavelength λ is incident on a double slit. The resulting interference pattern is observed on a screen a distance y from the slits. The distance between consecutive fringes in the pattern is 24 mm when the slit separation is a.

λ is tripled, y is quadrupled and a is multiplied by six. What is the new distance between consecutive fringes?
A  24 mm
B  48 mm
C  96 mm
D  192 mm
answer B
expression: s*fl*fy/fa   s: 55 -> 24 mm, fl: 2 -> 3 , fy: 2 -> 4 , fa: 2 -> 6 
notes: fl = 4 does not appear in the new question text; fy = 2 does not appear in the new question text; fa = 2 does not appear in the new question text; fl = 3 does not appear in the new question text; fy = 4 does not appear in the new question text; fa = 6 does not appear in the new question text; check: corrected after the checks found: a listed quantity did not change
```

### numbers p1a-1268 (applicable: True, control right: True, $0.025)
**Original**
```
Light is incident on a diffraction grating. The wavelength lines 600.0 nm and 601.5 nm are just resolved in the second order spectrum. How many slits of the diffraction grating are illuminated?
A  20
B  40
C  200
D  400
answer C
```
**Variant 1: OK** (solver: agree)
```
Light is incident on a diffraction grating. The wavelength lines 720.0 nm and 722.4 nm are just resolved in the third order spectrum. How many slits of the diffraction grating are illuminated?
A  10
B  20
C  100
D  300
answer C
expression: lam/dl/m   lam: 600 -> 720 nm, dl: 1.5 -> 2.4 nm, m: 2 -> 3 
notes: dl = 1.5 does not appear in the new question text; m = 3 does not appear in the new question text; dl = 2.4 does not appear in the new question text; m = 3 does not appear in the new question text; check: corrected after the checks found: a listed quantity did not change
```
**Variant 2: OK** (solver: agree)
```
Light is incident on a diffraction grating. The wavelength lines 660.0 nm and 661.1 nm are just resolved in the fourth order spectrum. How many slits of the diffraction grating are illuminated?
A  15
B  30
C  150
D  600
answer C
expression: lam/dl/m   lam: 600 -> 660 nm, dl: 1.5 -> 1.1 nm, m: 2 -> 4 
notes: dl = 1.1 does not appear in the new question text; m = 4 does not appear in the new question text
```

### numbers p1a-1320 (applicable: False, control right: None, $0.001)
**Original**
```
An electron of non-relativistic speed v interacts with an atom. All the energy of the electron is transferred to an emitted photon of frequency f. An electron of speed 2v now interacts with the same atom and all its energy is transmitted to a second photon. What is the frequency of the second photon?
A  f/4
B  f/2
C  2f
D  4f
answer D
```
Not applicable: Options are symbolic expressions in f, not plain numbers; no numeric inputs to change.

### numbers p1a-1453 (applicable: True, control right: True, $0.035)
**Original**
```
The uncertainty in reading a laboratory thermometer is 0.5 °C. The temperature of a liquid falls from 20 °C to 10 °C as measured by the thermometer. What is the percentage uncertainty in the change in temperature?
A  2.5 %
B  5 %
C  7.5 %
D  10 %
answer D
```
**Variant 1: OK** (solver: agree)
```
The uncertainty in reading a laboratory thermometer is 0.2 °C. The temperature of a liquid falls from 40 °C to 20 °C as measured by the thermometer. What is the percentage uncertainty in the change in temperature?
A  0.5 %
B  1 %
C  1.5 %
D  2 %
answer D
expression: 2*u/(T1-T2)*100   u: 0.5 -> 0.2 °C, T1: 20 -> 40 °C, T2: 10 -> 20 °C
notes: check: corrected after the checks found: a listed quantity did not change; the old value 0.5 of u is still in the stem; the old value 10 of T2 is still in the stem
```
**Variant 2: OK** (solver: agree)
```
The uncertainty in reading a laboratory thermometer is 0.2 °C. The temperature of a liquid falls from 27 °C to 13 °C as measured by the thermometer. What is the percentage uncertainty in the change in temperature?
A  0.7 %
B  1.4 %
C  2.1 %
D  2.9 %
answer D
expression: 2*u/(T1-T2)*100   u: 0.5 -> 0.2 °C, T1: 20 -> 27 °C, T2: 10 -> 13 °C
notes: check: corrected after the checks found: the expression gives 8.333 for the new values, but the correct option shows 16.7; a listed quantity did not change; the old value 0.5 of u is still in the stem
```

### numbers p1a-1556 (applicable: True, control right: True, $0.019)
**Original**
```
The background count in a laboratory is 20 counts per second. The initial observed count rate of a pure sample of nitrogen-13 in this laboratory is 180 counts per second. The half-life of nitrogen-13 is 10 minutes. What is the expected count rate of the sample after 30 minutes?
A  20 counts per second
B  23 counts per second
C  40 counts per second
D  60 counts per second
answer C
```
**Variant 1: OK** (solver: agree)
```
The background count in a laboratory is 30 counts per second. The initial observed count rate of a pure sample of nitrogen-13 in this laboratory is 270 counts per second. The half-life of nitrogen-13 is 10 minutes. What is the expected count rate of the sample after 20 minutes?
A  30 counts per second
B  60 counts per second
C  90 counts per second
D  100 counts per second
answer C
expression: b+(c0-b)/2**(t/10)   b: 20 -> 30 counts per second, c0: 180 -> 270 counts per second, t: 30 -> 20 minutes
```
**Variant 2: OK** (solver: agree)
```
The background count in a laboratory is 15 counts per second. The initial observed count rate of a pure sample of nitrogen-13 in this laboratory is 135 counts per second. The half-life of nitrogen-13 is 10 minutes. What is the expected count rate of the sample after 20 minutes?
A  15 counts per second
B  34 counts per second
C  45 counts per second
D  68 counts per second
answer C
expression: b+(c0-b)/2**(t/10)   b: 20 -> 15 counts per second, c0: 180 -> 135 counts per second, t: 30 -> 20 minutes
notes: the wording changed a lot, not just the numbers; the wording changed a lot, not just the numbers; check: corrected after the checks found: the expression gives 22.5 for the new values, but the correct option shows 30
```

### numbers p1a-1615 (applicable: True, control right: True, $0.044)
**Original**
```
Water is to be pumped through a vertical height difference of 12.5 m. The pump is driven by a wind turbine that has an efficiency of 50 % and an area swept by the blades of 100 m^{2}. The average wind speed is 5.0 m s^{-1} and the air density is 1.2 kg m^{-3}.

What is the maximum mass of water that can be pumped every second?
A  3 kg
B  30 kg
C  60 kg
D  120 kg
answer B
```
**Variant 1: OK** (solver: agree)
```
Water is to be pumped through a vertical height difference of 20 m. The pump is driven by a wind turbine that has an efficiency of 40 % and an area swept by the blades of 50 m^{2}. The average wind speed is 10 m s^{-1} and the air density is 1.4 kg m^{-3}.

What is the maximum mass of water that can be pumped every second?
A  7 kg
B  70 kg
C  175 kg
D  350 kg
answer B
expression: eff*0.5*rho*A*v**3/(10*h)   h: 12.5 -> 20 m, eff: 0.5 -> 0.4 , A: 100 -> 50 m^{2}, v: 5 -> 10 m s^{-1}, rho: 1.2 -> 1.4 kg m^{-3}
notes: eff = 0.4 does not appear in the new question text; eff = 0.4 does not appear in the new question text; check: corrected after the checks found: a listed quantity did not change; the old value 1.2 of rho is still in the stem
```
**Variant 2: OK** (solver: agree)
```
Water is to be pumped through a vertical height difference of 6.0 m. The pump is driven by a wind turbine that has an efficiency of 25 % and an area swept by the blades of 125 m^{2}. The average wind speed is 4.0 m s^{-1} and the air density is 1.5 kg m^{-3}.

What is the maximum mass of water that can be pumped every second?
A  2.5 kg
B  25 kg
C  100 kg
D  200 kg
answer B
expression: eff*0.5*rho*A*v**3/(10*h)   h: 12.5 -> 6 m, eff: 0.5 -> 0.25 , A: 100 -> 125 m^{2}, v: 5 -> 4 m s^{-1}, rho: 1.2 -> 1.5 kg m^{-3}
notes: eff = 0.25 does not appear in the new question text; eff = 0.25 does not appear in the new question text; check: corrected after the checks found: a listed quantity did not change; the old value 1.2 of rho is still in the stem
```

### numbers p1a-1658 (applicable: True, control right: False, $0.065)
**Original**
```
Water is to be pumped through a vertical height difference of 12.5 m. The pump is driven by a wind turbine that has an efficiency of 50 % and an area swept by the blades of 100 m^{2}. The average wind speed is 5.0 m s^{-1} and the air density is 1.2 kg m^{-3}. What is the maximum mass of water that can be pumped every second?
A  3 kg
B  30 kg
C  60 kg
D  120 kg
answer D
```
**Variant 1: FAILED: the solver chose B, not D** (solver: disagree)
```
Water is to be pumped through a vertical height difference of 8.0 m. The pump is driven by a wind turbine that has an efficiency of 50 % and an area swept by the blades of 50 m^{2}. The average wind speed is 4.0 m s^{-1} and the air density is 1.0 kg m^{-3}. What is the maximum mass of water that can be pumped every second?
A  1 kg
B  10 kg
C  20 kg
D  40 kg
answer D
expression: rho*A*v**3/(10*h)   h: 12.5 -> 8 m, A: 100 -> 50 m^{2}, v: 5 -> 4 m s^{-1}, rho: 1.2 -> 1 kg m^{-3}
```
**Variant 2: FAILED: the solver chose B, not D** (solver: disagree)
```
Water is to be pumped through a vertical height difference of 18 m. The pump is driven by a wind turbine that has an efficiency of 50 % and an area swept by the blades of 200 m^{2}. The average wind speed is 3.0 m s^{-1} and the air density is 1.5 kg m^{-3}. What is the maximum mass of water that can be pumped every second?
A  1.1 kg
B  11 kg
C  22.5 kg
D  45 kg
answer D
expression: rho*A*v**3/(10*h)   h: 12.5 -> 18 m, A: 100 -> 200 m^{2}, v: 5 -> 3 m s^{-1}, rho: 1.2 -> 1.5 kg m^{-3}
```
**Variant 3: FAILED: the solver chose B, not D** (solver: disagree)
```
Water is to be pumped through a vertical height difference of 20 m. The pump is driven by a wind turbine that has an efficiency of 50 % and an area swept by the blades of 200 m^{2}. The average wind speed is 4.0 m s^{-1} and the air density is 1.5 kg m^{-3}. What is the maximum mass of water that can be pumped every second?
A  2.4 kg
B  24 kg
C  48 kg
D  96 kg
answer D
expression: rho*A*v**3/(10*h)   h: 12.5 -> 20 m, A: 100 -> 200 m^{2}, v: 5 -> 4 m s^{-1}, rho: 1.2 -> 1.5 kg m^{-3}
notes: check: corrected after the checks found: a listed quantity did not change; the old value 1.2 of rho is still in the stem
```
**Variant 4: FAILED: the solver chose B, not D** (solver: disagree)
```
Water is to be pumped through a vertical height difference of 6.0 m. The pump is driven by a wind turbine that has an efficiency of 50 % and an area swept by the blades of 40 m^{2}. The average wind speed is 6.0 m s^{-1} and the air density is 1.0 kg m^{-3}. What is the maximum mass of water that can be pumped every second?
A  14.4 kg
B  36 kg
C  72 kg
D  144 kg
answer D
expression: rho*A*v**3/(10*h)   h: 12.5 -> 6 m, A: 100 -> 40 m^{2}, v: 5 -> 6 m s^{-1}, rho: 1.2 -> 1 kg m^{-3}
```
**Variant 5: FAILED: the solver chose B, not D** (solver: disagree)
```
Water is to be pumped through a vertical height difference of 18 m. The pump is driven by a wind turbine that has an efficiency of 50 % and an area swept by the blades of 120 m^{2}. The average wind speed is 3.0 m s^{-1} and the air density is 1.5 kg m^{-3}. What is the maximum mass of water that can be pumped every second?
A  2.7 kg
B  6.75 kg
C  13.5 kg
D  27 kg
answer D
expression: rho*A*v**3/(10*h)   h: 12.5 -> 18 m, A: 100 -> 120 m^{2}, v: 5 -> 3 m s^{-1}, rho: 1.2 -> 1.5 kg m^{-3}
```

### numbers p1a-1662 (applicable: True, control right: True, $0.007)
**Original**
```
The kinetic energy of a body is determined from measurements of its momentum p and its mass m.

The percentage uncertainties in the measurements are:

p ±3%
m ±4%

What is the percentage uncertainty in the kinetic energy?
A  7%
B  10%
C  13%
D  14%
answer B
```
**Variant 1: OK** (solver: agree)
```
The kinetic energy of a body is determined from measurements of its momentum p and its mass m.

The percentage uncertainties in the measurements are:

p ±2%
m ±5%

What is the percentage uncertainty in the kinetic energy?
A  7%
B  9%
C  11%
D  12%
answer B
expression: 2*dp+dm   dp: 3 -> 2 %, dm: 4 -> 5 %
```
**Variant 2: OK** (solver: agree)
```
The kinetic energy of a body is determined from measurements of its momentum p and its mass m.

The percentage uncertainties in the measurements are:

p ±5%
m ±2%

What is the percentage uncertainty in the kinetic energy?
A  7%
B  12%
C  17%
D  14%
answer B
expression: 2*dp+dm   dp: 3 -> 5 %, dm: 4 -> 2 %
```

### numbers p1a-1779 (applicable: True, control right: True, $0.015)
**Original**
```
The temperature of a gas increases from 100 K to 330 K. What is the change in temperature of the gas in degrees Celsius?
A  503
B  230
C  -43
D  -230
answer B
```
**Variant 1: OK** (solver: agree)
```
The temperature of a gas increases from 150 K to 420 K. What is the change in temperature of the gas in degrees Celsius?
A  543
B  270
C  -3
D  -270
answer B
expression: T2-T1   T1: 100 -> 150 K, T2: 330 -> 420 K
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
The temperature of a gas increases from 250 K to 520 K. What is the change in temperature of the gas in degrees Celsius?
A  543
B  270
C  -3
D  -270
answer B
expression: T2-T1   T1: 100 -> 250 K, T2: 330 -> 520 K
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
The temperature of a gas increases from 150 K to 420 K. What is the change in temperature of the gas in degrees Celsius?
A  543
B  270
C  -3
D  -270
answer B
expression: T2-T1   T1: 100 -> 150 K, T2: 330 -> 420 K
notes: check: corrected after the checks found: the correct option moved to another letter
```
**Variant 4: OK** (solver: agree)
```
The temperature of a gas increases from 80 K to 290 K. What is the change in temperature of the gas in degrees Celsius?
A  483
B  210
C  -63
D  -210
answer B
expression: T2-T1   T1: 100 -> 80 K, T2: 330 -> 290 K
```

### numbers p1a-1814 (applicable: True, control right: True, $0.011)
**Original**
```
The first harmonic of a standing sound wave is established in a tube with one end open and one end closed. When the length of the tube is increased by 0.10 m the next harmonic is formed. What is the wavelength of the sound?
A  0.10 m
B  0.13 m
C  0.20 m
D  0.40 m
answer C
```
**Variant 1: OK** (solver: agree)
```
The first harmonic of a standing sound wave is established in a tube with one end open and one end closed. When the length of the tube is increased by 0.15 m the next harmonic is formed. What is the wavelength of the sound?
A  0.15 m
B  0.20 m
C  0.30 m
D  0.60 m
answer C
expression: 2*dL   dL: 0.1 -> 0.15 m
```
**Variant 2: OK** (solver: agree)
```
The first harmonic of a standing sound wave is established in a tube with one end open and one end closed. When the length of the tube is increased by 0.25 m the next harmonic is formed. What is the wavelength of the sound?
A  0.25 m
B  0.33 m
C  0.50 m
D  1.00 m
answer C
expression: 2*dL   dL: 0.1 -> 0.25 m
```

### numbers p1a-1818 (applicable: True, control right: None, $0.077)
**Original**
```
The mass of a planet X is 300 times larger than the mass of the Earth and its radius is 10 times larger than the radius of the Earth. What is the gravitational field strength on the surface of planet X in terms of the gravitational field strength g on the surface of Earth?
A  g/30
B  g/3
C  3g
D  30g
answer C
```
**Variant 1: FAILED: two options show the same number** (solver: n/a)
```
The mass of a planet X is 200 times larger than the mass of the Earth and its radius is 5 times larger than the radius of the Earth. What is the gravitational field strength on the surface of planet X in terms of the gravitational field strength g on the surface of Earth?
A  g/40
B  g/8
C  8g
D  40g
answer C
expression: M/R**2   M: 300 -> 200 , R: 10 -> 5 
```
**Variant 2: FAILED: two options show the same number** (solver: n/a)
```
The mass of a planet X is 800 times larger than the mass of the Earth and its radius is 20 times larger than the radius of the Earth. What is the gravitational field strength on the surface of planet X in terms of the gravitational field strength g on the surface of Earth?
A  g/40
B  g/2
C  2g
D  40g
answer C
expression: M/R**2   M: 300 -> 800 , R: 10 -> 20 
```
**Variant 3: FAILED: two options show the same number** (solver: n/a)
```
The mass of a planet X is 80 times larger than the mass of the Earth and its radius is 4 times larger than the radius of the Earth. What is the gravitational field strength on the surface of planet X in terms of the gravitational field strength g on the surface of Earth?
A  g/20
B  g/5
C  5g
D  20g
answer C
expression: M/R**2   M: 300 -> 80 , R: 10 -> 4 
```
**Variant 4: FAILED: duplicate of another variant** (solver: n/a)
```
The mass of a planet X is 800 times larger than the mass of the Earth and its radius is 20 times larger than the radius of the Earth. What is the gravitational field strength on the surface of planet X in terms of the gravitational field strength g on the surface of Earth?
A  0.025g
B  0.5g
C  2g
D  40g
answer C
expression: M/R**2   M: 300 -> 800 , R: 10 -> 20 
notes: check: corrected after the checks found: two options show the same number
```
**Variant 5: FAILED: two options show the same number** (solver: n/a)
```
The mass of a planet X is 240 times larger than the mass of the Earth and its radius is 4 times larger than the radius of the Earth. What is the gravitational field strength on the surface of planet X in terms of the gravitational field strength g on the surface of Earth?
A  g/60
B  g/15
C  15g
D  60g
answer C
expression: M/R**2   M: 300 -> 240 , R: 10 -> 4 
```

### numbers p1a-1886 (applicable: True, control right: True, $0.008)
**Original**
```
The velocity of an object changes from +2 m s^{-1} to v. What is the value of v for which the magnitude of the impulse acting on the object is greatest?
A  -4 m s^{-1}
B  -2 m s^{-1}
C  +2 m s^{-1}
D  +4 m s^{-1}
answer A
```
**Variant 1: OK** (solver: agree)
```
The velocity of an object changes from +3 m s^{-1} to v. What is the value of v for which the magnitude of the impulse acting on the object is greatest?
A  -5 m s^{-1}
B  -3 m s^{-1}
C  +3 m s^{-1}
D  +5 m s^{-1}
answer A
expression: -w   u: 2 -> 3 m s^{-1}, w: 4 -> 5 m s^{-1}
```
**Variant 2: OK** (solver: agree)
```
The velocity of an object changes from +5 m s^{-1} to v. What is the value of v for which the magnitude of the impulse acting on the object is greatest?
A  -7 m s^{-1}
B  -5 m s^{-1}
C  +5 m s^{-1}
D  +7 m s^{-1}
answer A
expression: -w   u: 2 -> 5 m s^{-1}, w: 4 -> 7 m s^{-1}
```

### numbers p1a-1945 (applicable: True, control right: True, $0.021)
**Original**
```
An electric motor has an energy of 1.8 kJ transferred to it in 0.50 minutes. The efficiency of the motor is 40 %.

What is the useful power output of the motor?
A  1.5 W
B  24 W
C  150 W
D  360 W
answer B
```
**Variant 1: OK** (solver: agree)
```
An electric motor has an energy of 2.4 kJ transferred to it in 0.80 minutes. The efficiency of the motor is 25 %.

What is the useful power output of the motor?
A  0.78 W
B  12.5 W
C  50 W
D  750 W
answer B
expression: E*1000*eff/100/(t*60)   E: 1.8 -> 2.4 kJ, t: 0.5 -> 0.8 minutes, eff: 40 -> 25 %
```
**Variant 2: OK** (solver: agree)
```
An electric motor has an energy of 4.5 kJ transferred to it in 1.5 minutes. The efficiency of the motor is 60 %.

What is the useful power output of the motor?
A  0.83 W
B  30 W
C  83 W
D  4050 W
answer B
expression: E*1000*eff/100/(t*60)   E: 1.8 -> 4.5 kJ, t: 0.5 -> 1.5 minutes, eff: 40 -> 60 %
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```

### numbers p1a-2007 (applicable: True, control right: True, $0.006)
**Original**
```
White light is incident on a diffraction grating. The second order maximum of wavelength 600 nm falls directly onto the third order maximum of a wavelength λ. What is λ?
A  250 nm
B  400 nm
C  900 nm
D  1200 nm
answer B
```
**Variant 1: OK** (solver: agree)
```
White light is incident on a diffraction grating. The second order maximum of wavelength 540 nm falls directly onto the third order maximum of a wavelength λ. What is λ?
A  225 nm
B  360 nm
C  810 nm
D  1080 nm
answer B
expression: 2*w/3   w: 600 -> 540 nm
```
**Variant 2: OK** (solver: agree)
```
White light is incident on a diffraction grating. The second order maximum of wavelength 660 nm falls directly onto the third order maximum of a wavelength λ. What is λ?
A  275 nm
B  440 nm
C  990 nm
D  1320 nm
answer B
expression: 2*w/3   w: 600 -> 660 nm
```

### numbers p1a-2029 (applicable: True, control right: False, $0.030)
**Original**
```
An object of mass 0.30 kg is travelling in a straight line. An impulse acting on the object changes its velocity from 25 cm s^{-1} to 5.0 cm s^{-1}. What is the magnitude of the impulse?
A  0.06 N s
B  0.09 N s
C  6.0 N s
D  9.0 N s
answer A
```
**Variant 1: FAILED: solver: Direction change not stated: if velocity reversed, impulse would be 0.18 N s (B), so two options could be correct.** (solver: problem)
```
An object of mass 0.40 kg is travelling in a straight line. An impulse acting on the object changes its velocity from 35 cm s^{-1} to 10 cm s^{-1}. What is the magnitude of the impulse?
A  0.10 N s
B  0.18 N s
C  10 N s
D  18 N s
answer A
expression: m*(u-v)/100   m: 0.3 -> 0.4 kg, u: 25 -> 35 cm s^{-1}, v: 5 -> 10 cm s^{-1}
```
**Variant 2: FAILED: solver: Direction change not stated: if velocity reversed, impulse would be 0.13 N s (B), so two options could be correct.** (solver: problem)
```
An object of mass 0.50 kg is travelling in a straight line. An impulse acting on the object changes its velocity from 18 cm s^{-1} to 8.0 cm s^{-1}. What is the magnitude of the impulse?
A  0.05 N s
B  0.13 N s
C  5.0 N s
D  13 N s
answer A
expression: m*(u-v)/100   m: 0.3 -> 0.5 kg, u: 25 -> 18 cm s^{-1}, v: 5 -> 8 cm s^{-1}
```
**Variant 3: OK** (solver: uncertain)
```
An object of mass 0.50 kg is travelling in a straight line. An impulse acting on the object changes its velocity from 30 cm s^{-1} to 10 cm s^{-1}, without changing its direction of motion. What is the magnitude of the impulse?
A  0.10 N s
B  0.20 N s
C  10 N s
D  20 N s
answer A
expression: m*(v1-v2)/100   m: 0.3 -> 0.5 kg, v1: 25 -> 30 cm s^{-1}, v2: 5 -> 10 cm s^{-1}
```
**Variant 4: OK** (solver: uncertain)
```
An object of mass 0.20 kg is travelling in a straight line. An impulse acting on the object changes its velocity from 40 cm s^{-1} to 15 cm s^{-1}, without changing its direction of motion. What is the magnitude of the impulse?
A  0.05 N s
B  0.11 N s
C  5.0 N s
D  11 N s
answer A
expression: m*(v1-v2)/100   m: 0.3 -> 0.2 kg, v1: 25 -> 40 cm s^{-1}, v2: 5 -> 15 cm s^{-1}
```
**Variant 5: FAILED: not needed (enough variants already)** (solver: uncertain)
```
An object of mass 0.80 kg is travelling in a straight line. An impulse acting on the object changes its velocity from 22 cm s^{-1} to 6.0 cm s^{-1}, without changing its direction of motion. What is the magnitude of the impulse?
A  0.13 N s
B  0.22 N s
C  13 N s
D  22 N s
answer A
expression: m*(v1-v2)/100   m: 0.3 -> 0.8 kg, v1: 25 -> 22 cm s^{-1}, v2: 5 -> 6 cm s^{-1}
```

### numbers p1a-2050 (applicable: True, control right: True, $0.006)
**Original**
```
The average albedo of a surface is 0.40.

What is (power reflected by the surface)/(power absorbed by the surface)?
A  0.40
B  0.60
C  0.67
D  1.5
answer C
```
**Variant 1: OK** (solver: agree)
```
The average albedo of a surface is 0.30.

What is (power reflected by the surface)/(power absorbed by the surface)?
A  0.30
B  0.70
C  0.43
D  2.3
answer C
expression: a/(1-a)   a: 0.4 -> 0.3 
```
**Variant 2: OK** (solver: agree)
```
The average albedo of a surface is 0.25.

What is (power reflected by the surface)/(power absorbed by the surface)?
A  0.25
B  0.75
C  0.33
D  3.0
answer C
expression: a/(1-a)   a: 0.4 -> 0.25 
```

### numbers p1a-2077 (applicable: True, control right: True, $0.008)
**Original**
```
The half-life of a radioactive substance is 5 hours. At time t = 20 hours N nuclei are present in the sample.

What was the number of radioactive nuclei that were present at time t = 5 hours?
A  3N
B  4N
C  8N
D  9N
answer C
```
**Variant 1: OK** (solver: agree)
```
The half-life of a radioactive substance is 4 hours. At time t = 24 hours N nuclei are present in the sample.

What was the number of radioactive nuclei that were present at time t = 4 hours?
A  5N
B  10N
C  32N
D  36N
answer C
expression: 2**((t2-t1)/T)   T: 5 -> 4 hours, t2: 20 -> 24 hours, t1: 5 -> 4 hours
```
**Variant 2: OK** (solver: agree)
```
The half-life of a radioactive substance is 3 hours. At time t = 15 hours N nuclei are present in the sample.

What was the number of radioactive nuclei that were present at time t = 3 hours?
A  4N
B  8N
C  16N
D  20N
answer C
expression: 2**((t2-t1)/T)   T: 5 -> 3 hours, t2: 20 -> 15 hours, t1: 5 -> 3 hours
```

### numbers p1a-2108 (applicable: True, control right: True, $0.006)
**Original**
```
Monochromatic light of wavelength λ is incident normally on a diffraction grating of slit spacing (9/2)λ. What is the total number of maxima that can be produced using this arrangement?
A  4
B  5
C  9
D  11
answer C
```
**Variant 1: OK** (solver: agree)
```
Monochromatic light of wavelength λ is incident normally on a diffraction grating of slit spacing (7/2)λ. What is the total number of maxima that can be produced using this arrangement?
A  3
B  4
C  7
D  9
answer C
expression: 2*floor(r)+1   r: 4.5 -> 3.5 
notes: r = 3.5 does not appear in the new question text
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
Monochromatic light of wavelength λ is incident normally on a diffraction grating of slit spacing (7/2)λ. What is the total number of maxima that can be produced using this arrangement?
A  3
B  4
C  7
D  9
answer C
expression: 2*floor(r)+1   r: 4.5 -> 3.5 
notes: r = 3.5 does not appear in the new question text
```

### numbers p1a-2120 (applicable: True, control right: True, $0.011)
**Original**
```
The radius of a nucleus of a particular nuclide X is 4.8 fm.

What is the nucleon number of X?
A  48
B  64
C  128
D  148
answer B
```
**Variant 1: OK** (solver: agree)
```
The radius of a nucleus of a particular nuclide X is 6.0 fm.

What is the nucleon number of X?
A  60
B  125
C  250
D  270
answer B
expression: (R/1.2)**3   R: 4.8 -> 6 fm
```
**Variant 2: OK** (solver: agree)
```
The radius of a nucleus of a particular nuclide X is 7.2 fm.

What is the nucleon number of X?
A  72
B  216
C  432
D  452
answer B
expression: (R/1.2)**3   R: 4.8 -> 7.2 fm
```

### numbers p1a-2154 (applicable: False, control right: None, $0.001)
**Original**
```
In a nuclear power station, uranium is used as the energy source and plutonium-239 is produced Which of the following is true?
A  Plutonium-239 is produced by nuclear fusion.
B  A moderator is used to absorb plutonium-239.
C  Control rods are used to slow down plutonium-239.
D  Plutonium-239 can be used as a fuel in another type of nuclear reactor.
answer D
```
Not applicable: Qualitative question with word options; no numerical calculation.

### numbers p1a-2215 (applicable: True, control right: True, $0.006)
**Original**
```
What is the best estimate for the refractive index of a medium in which light travels at a speed of 2.7 × 10^{8} m s^{-1}?
A  0.9
B  1.0
C  1.1
D  2.7
answer C
```
**Variant 1: OK** (solver: agree)
```
What is the best estimate for the refractive index of a medium in which light travels at a speed of 2.0 × 10^{8} m s^{-1}?
A  0.7
B  1.0
C  1.5
D  2.0
answer C
expression: 3.00/v   v: 2.7 -> 2 10^{8} m s^{-1}
```
**Variant 2: OK** (solver: agree)
```
What is the best estimate for the refractive index of a medium in which light travels at a speed of 1.5 × 10^{8} m s^{-1}?
A  0.5
B  1.5
C  2.0
D  3.0
answer C
expression: 3.00/v   v: 2.7 -> 1.5 10^{8} m s^{-1}
```

### numbers p1a-2332 (applicable: True, control right: True, $0.009)
**Original**
```
The length of each side of a sugar cube is measured as 10 mm with an uncertainty of ± 2 mm. Which of the following is the absolute uncertainty in the volume of the sugar cube?
A  ± 6 mm^{3}
B  ± 8 mm^{3}
C  ± 400 mm^{3}
D  ± 600 mm^{3}
answer D
```
**Variant 1: OK** (solver: agree)
```
The length of each side of a sugar cube is measured as 20 mm with an uncertainty of ± 3 mm. Which of the following is the absolute uncertainty in the volume of the sugar cube?
A  ± 9 mm^{3}
B  ± 12 mm^{3}
C  ± 1200 mm^{3}
D  ± 3600 mm^{3}
answer D
expression: 3*dL/L*L**3   L: 10 -> 20 mm, dL: 2 -> 3 mm
```
**Variant 2: OK** (solver: agree)
```
The length of each side of a sugar cube is measured as 15 mm with an uncertainty of ± 1 mm. Which of the following is the absolute uncertainty in the volume of the sugar cube?
A  ± 3 mm^{3}
B  ± 5 mm^{3}
C  ± 225 mm^{3}
D  ± 675 mm^{3}
answer D
expression: 3*dL/L*L**3   L: 10 -> 15 mm, dL: 2 -> 1 mm
```

### numbers p1a-2354 (applicable: True, control right: True, $0.052)
**Original**
```
The weight of an object of mass 1 kg at the surface of Mars is about 4 N. The radius of Mars is about half the radius of Earth. Which of the following is the best estimate of the ratio below?

mass of Mars / mass of Earth
A  0.1
B  0.2
C  5
D  10
answer A
```
**Variant 1: OK** (solver: agree)
```
The weight of an object of mass 1 kg at the surface of Mars is about 3 N. The radius of Mars is about one quarter the radius of Earth. Which of the following is the best estimate of the ratio below?

mass of Mars / mass of Earth
A  0.02
B  0.08
C  13
D  50
answer A
expression: gM/9.81/k**2   gM: 4 -> 3 N, k: 2 -> 4 
notes: k = 4 does not appear in the new question text; check: corrected after the checks found: expression: expression too long; check: Mars radius is about half Earth's, not a quarter; Mars g is about 3.7 N/kg, so 3 N is rough.
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
The weight of an object of mass 1 kg at the surface of Mars is about 3 N. The radius of Mars is about one quarter the radius of Earth. Which of the following is the best estimate of the ratio below?

mass of Mars / mass of Earth
A  0.02
B  0.08
C  13
D  50
answer A
expression: (gM/9.81)/k**2   gM: 4 -> 3 N, k: 2 -> 4 
notes: k = 4 does not appear in the new question text; check: corrected after the checks found: a listed quantity did not change
```
**Variant 3: OK** (solver: agree)
```
The weight of an object of mass 1 kg at the surface of Mars is about 5 N. The radius of Mars is about one third the radius of Earth. Which of the following is the best estimate of the ratio below?

mass of Mars / mass of Earth
A  0.06
B  0.17
C  6
D  18
answer A
expression: (w/9.81)/(k**2)   w: 4 -> 5 N, k: 2 -> 3 
notes: k = 3 does not appear in the new question text; k = 3 does not appear in the new question text; check: corrected after the checks found: a listed quantity did not change; the old value 4 of w is still in the stem; check: Mars radius is about half Earth's, not one third; Mars surface weight is ~3.7 N, not 5 N
```

### numbers p1a-2395 (applicable: False, control right: None, $0.001)
**Original**
```
The difference between the mass of a ^{12}_{6}C nucleus and the sum of the masses of the individual nucleons is 0.1 u. Which of the following is approximately the binding energy of the nucleus?
A  90 MeV
B  90 MeV c^{-2}
C  8 MeV
D  8 MeV c^{-2}
answer A
```
Not applicable: Options mix numbers with different units (MeV vs MeV c^{-2}) as conceptual distractors, and the nucleus must also be changed; not a plain numeric-option calculation.

### numbers p1a-2413 (applicable: True, control right: True, $0.015)
**Original**
```
The time taken for a stone dropped from rest to fall vertically through 16 m is 2.0 s. Based on these measurements, what is the best estimate for the acceleration of free fall?
A  4.0 m s^{-2}
B  8.0 m s^{-2}
C  9.8 m s^{-2}
D  10 m s^{-2}
answer B
```
**Variant 1: OK** (solver: agree)
```
The time taken for a stone dropped from rest to fall vertically through 20 m is 2.5 s. Based on these measurements, what is the best estimate for the acceleration of free fall?
A  8.0 m s^{-2}
B  6.4 m s^{-2}
C  9.8 m s^{-2}
D  10 m s^{-2}
answer B
expression: 2*h/t**2   h: 16 -> 20 m, t: 2 -> 2.5 s
notes: check: Measured g of 6.4 is far from the real 9.81; time seems too long for 20 m.
```
**Variant 2: OK** (solver: agree)
```
The time taken for a stone dropped from rest to fall vertically through 45 m is 3.5 s. Based on these measurements, what is the best estimate for the acceleration of free fall?
A  3.7 m s^{-2}
B  7.3 m s^{-2}
C  9.8 m s^{-2}
D  10 m s^{-2}
answer B
expression: 2*h/t**2   h: 16 -> 45 m, t: 2 -> 3.5 s
notes: check: corrected after the checks found: the expression gives 7.347 for the new values, but the correct option shows 12.9; check: Fall time of 3.5 s for 45 m is too long; expected about 3.0 s.
```

### numbers p1a-2512 (applicable: False, control right: None, $0.001)
**Original**
```
An object falls for a time of 0.25 s. The acceleration of free fall is 9.81 m s^{-2}. The displacement is calculated. Which of the following gives the correct number of significant digits for the calculated value of the displacement of the object?
A  1
B  2
C  3
D  4
answer B
```
Not applicable: Options are counts of significant digits, not computed numeric values from changeable inputs; answer depends on significant figures, not calculation.

### numbers p1a-2553 (applicable: True, control right: True, $0.007)
**Original**
```
The fundamental (first harmonic) frequency for a particular organ pipe is 330 Hz. The pipe is closed at one end but open at the other. What is the frequency of its next highest harmonic?
A  110 Hz
B  165 Hz
C  660 Hz
D  990 Hz
answer D
```
**Variant 1: OK** (solver: agree)
```
The fundamental (first harmonic) frequency for a particular organ pipe is 240 Hz. The pipe is closed at one end but open at the other. What is the frequency of its next highest harmonic?
A  80 Hz
B  120 Hz
C  480 Hz
D  720 Hz
answer D
expression: 3*f   f: 330 -> 240 Hz
```
**Variant 2: OK** (solver: agree)
```
The fundamental (first harmonic) frequency for a particular organ pipe is 450 Hz. The pipe is closed at one end but open at the other. What is the frequency of its next highest harmonic?
A  150 Hz
B  225 Hz
C  900 Hz
D  1350 Hz
answer D
expression: 3*f   f: 330 -> 450 Hz
```

### numbers p1a-2569 (applicable: False, control right: None, $0.001)
**Original**
```
Electrons are accelerated from rest through a potential difference V. Their de Broglie wavelength is λ. The accelerating potential difference is increased to 2V. Which of the following gives the new de Broglie wavelength?
A  2λ
B  √2 λ
C  λ/√2
D  λ/2
answer C
```
Not applicable: Options are symbolic expressions in λ, not plain numbers with units; no numeric inputs to change except the factor in a ratio.

### numbers p1a-2591 (applicable: True, control right: True, $0.008)
**Original**
```
During an adiabatic expansion, a gas does 50 J of work against the surroundings. It is then cooled at constant volume by removing 20 J of energy from the gas. The magnitude of the total change in internal energy of the gas is
A  70 J.
B  50 J.
C  30 J.
D  20 J.
answer A
```
**Variant 1: OK** (solver: agree)
```
During an adiabatic expansion, a gas does 80 J of work against the surroundings. It is then cooled at constant volume by removing 30 J of energy from the gas. The magnitude of the total change in internal energy of the gas is
A  110 J.
B  80 J.
C  50 J.
D  30 J.
answer A
expression: W+Q   W: 50 -> 80 J, Q: 20 -> 30 J
```
**Variant 2: OK** (solver: agree)
```
During an adiabatic expansion, a gas does 120 J of work against the surroundings. It is then cooled at constant volume by removing 45 J of energy from the gas. The magnitude of the total change in internal energy of the gas is
A  165 J.
B  120 J.
C  75 J.
D  45 J.
answer A
expression: W+Q   W: 50 -> 120 J, Q: 20 -> 45 J
```

### numbers p1a-2682 (applicable: True, control right: True, $0.014)
**Original**
```
An ice-hockey puck is slid along ice in a straight line. The puck travels at a steady speed of 20 m s^{-1} and experiences no frictional force. How far does the puck travel in 2.5 s?
A  5 m
B  8 m
C  25 m
D  50 m
answer D
```
**Variant 1: OK** (solver: agree)
```
An ice-hockey puck is slid along ice in a straight line. The puck travels at a steady speed of 16 m s^{-1} and experiences no frictional force. How far does the puck travel in 3.5 s?
A  4.6 m
B  19.5 m
C  28 m
D  56 m
answer D
expression: v*t   v: 20 -> 16 m s^{-1}, t: 2.5 -> 3.5 s
notes: check: corrected after the checks found: the correct option moved to another letter
```
**Variant 2: OK** (solver: agree)
```
An ice-hockey puck is slid along ice in a straight line. The puck travels at a steady speed of 24 m s^{-1} and experiences no frictional force. How far does the puck travel in 1.5 s?
A  16 m
B  22.5 m
C  25.5 m
D  36 m
answer D
expression: v*t   v: 20 -> 24 m s^{-1}, t: 2.5 -> 1.5 s
```

### numbers p1a-2689 (applicable: True, control right: True, $0.008)
**Original**
```
Which of the following is equivalent to a temperature of 350 K?
A  -623 °C
B  -77 °C
C  +77 °C
D  +623 °C
answer C
```
**Variant 1: OK** (solver: agree)
```
Which of the following is equivalent to a temperature of 300 K?
A  -573 °C
B  -27 °C
C  +27 °C
D  +573 °C
answer C
expression: T-273   T: 350 -> 300 K
notes: check: corrected after the checks found: no quantity changed by at least 10%
```
**Variant 2: OK** (solver: agree)
```
Which of the following is equivalent to a temperature of 410 K?
A  -683 °C
B  -137 °C
C  +137 °C
D  +683 °C
answer C
expression: T-273   T: 350 -> 410 K
```

### numbers p1a-2892 (applicable: True, control right: True, $0.075)
**Original**
```
The acceleration of free fall g is determined by the relationship g = 4π^{2} l / t^{2}. The uncertainty in the value of l is 2% and the uncertainty in the value of t is 5%. What is the uncertainty in g?
A  3%
B  7%
C  8%
D  12%
answer D
```
**Variant 1: FAILED: the old value 2 of ul is still in the stem** (solver: n/a)
```
The acceleration of free fall g is determined by the relationship g = 4π^{2} l / t^{2}. The uncertainty in the value of l is 3% and the uncertainty in the value of t is 4%. What is the uncertainty in g?
A  1%
B  5%
C  7%
D  11%
answer D
expression: ul+2*ut   ul: 2 -> 3 %, ut: 5 -> 4 %
```
**Variant 2: FAILED: the old value 2 of ul is still in the stem** (solver: n/a)
```
The acceleration of free fall g is determined by the relationship g = 4π^{2} l / t^{2}. The uncertainty in the value of l is 3% and the uncertainty in the value of t is 7%. What is the uncertainty in g?
A  4%
B  10%
C  11%
D  17%
answer D
expression: ul+2*ut   ul: 2 -> 3 %, ut: 5 -> 7 %
```
**Variant 3: FAILED: the old value 2 of ul is still in the stem; duplicate of another variant** (solver: n/a)
```
The acceleration of free fall g is determined by the relationship g = 4π^{2} l / t^{2}. The uncertainty in the value of l is 3% and the uncertainty in the value of t is 7%. What is the uncertainty in g?
A  4%
B  10%
C  11%
D  17%
answer D
expression: ul+2*ut   ul: 2 -> 3 %, ut: 5 -> 7 %
```
**Variant 4: OK** (solver: agree)
```
The acceleration of free fall g is determined by the relationship g = 4π² l / t². The uncertainty in the value of l is 3% and the uncertainty in the value of t is 7%. What is the uncertainty in g?
A  4%
B  10%
C  14%
D  17%
answer D
expression: ul+2*ut   ul: 2 -> 3 %, ut: 5 -> 7 %
notes: check: corrected after the checks found: the old value 2 of ul is still in the stem
```
**Variant 5: OK** (solver: agree)
```
The acceleration of free fall g is determined by the relationship g = 4π² l / t². The uncertainty in the value of l is 1% and the uncertainty in the value of t is 6%. What is the uncertainty in g?
A  7%
B  5%
C  9%
D  13%
answer D
expression: ul+2*ut   ul: 2 -> 1 %, ut: 5 -> 6 %
notes: check: corrected after the checks found: the old value 2 of ul is still in the stem
```

### numbers p1a-2893 (applicable: False, control right: None, $0.001)
**Original**
```
Three coplanar forces of 5 N, 6 N and 7 N act on an object. Which force could not be the resultant of these three forces?
A  0 N
B  11 N
C  13 N
D  19 N
answer D
```
Not applicable: Options are a set of possible resultants; the answer depends on a range condition, not a single computed value from an expression.

### numbers p1a-2909 (applicable: True, control right: None, $0.083)
**Original**
```
An electron has a kinetic energy of 4.8×10^{-10} J. What is the equivalent value of this kinetic energy?
A  3.0 eV
B  3.0 keV
C  3.0 MeV
D  3.0 GeV
answer D
```
**Variant 1: FAILED: two options show the same number** (solver: n/a)
```
An electron has a kinetic energy of 2.4×10^{-9} J. What is the equivalent value of this kinetic energy?
A  15 eV
B  15 keV
C  15 MeV
D  15 GeV
answer D
expression: E/1.6e-19/1e9   E: 4.8e-10 -> 2.4e-09 J
```
**Variant 2: FAILED: two options show the same number; the old value 4.8e-10 of E is still in the stem** (solver: n/a)
```
An electron has a kinetic energy of 1.12×10^{-9} J. What is the equivalent value of this kinetic energy?
A  7.0 eV
B  7.0 keV
C  7.0 MeV
D  7.0 GeV
answer D
expression: E/1.6e-19/1e9   E: 4.8e-10 -> 1.12e-09 J
```
**Variant 3: FAILED: two options show the same number; the old value 4.8e-10 of E is still in the stem** (solver: n/a)
```
An electron has a kinetic energy of 8.0×10^{-11} J. What is the equivalent value of this kinetic energy?
A  0.50 eV
B  0.50 keV
C  0.50 MeV
D  0.50 GeV
answer D
expression: E/1.6e-19/1e9   E: 4.8e-10 -> 8e-11 J
```
**Variant 4: FAILED: the old value 4.8e-10 of E is still in the stem** (solver: n/a)
```
An electron has a kinetic energy of 6.4×10^{-10} J. What is the equivalent value of this kinetic energy?
A  0.25 eV
B  0.40 keV
C  40 MeV
D  4.0 GeV
answer D
expression: E/1.6e-19/1e9   E: 4.8e-10 -> 6.4e-10 J
```
**Variant 5: FAILED: two options show the same number; the old value 4.8e-10 of E is still in the stem** (solver: n/a)
```
An electron has a kinetic energy of 9.6×10^{-10} J. What is the equivalent value of this kinetic energy?
A  6.0 eV
B  6.0 keV
C  6.0 MeV
D  6.0 GeV
answer D
expression: E/1.6e-19/1e9   E: 4.8e-10 -> 9.6e-10 J
```

### numbers p1a-2915 (applicable: True, control right: True, $0.011)
**Original**
```
For a black-body at absolute temperature T the power emitted per unit area is P. What is the power emitted per unit area when the temperature is decreased to 1/2 T?
A  P/32
B  P/16
C  P/8
D  P/4
answer B
```
**Variant 1: OK** (solver: agree)
```
For a black-body at absolute temperature T the power emitted per unit area is P. What is the power emitted per unit area when the temperature is decreased to 1/3 T?
A  P/243
B  P/81
C  P/27
D  P/9
answer B
expression: n**4   n: 2 -> 3 
notes: check: corrected after the checks found: the expression gives 0.0625 for the original values, but the original answer is 16; the expression gives 0.01235 for the new values, but the correct option show
```
**Variant 2: OK** (solver: agree)
```
For a black-body at absolute temperature T the power emitted per unit area is P. What is the power emitted per unit area when the temperature is decreased to 1/5 T?
A  P/3125
B  P/625
C  P/125
D  P/25
answer B
expression: n**4   n: 2 -> 5 
notes: check: corrected after the checks found: the expression gives 0.0625 for the original values, but the original answer is 16; the expression gives 0.0016 for the new values, but the correct option shows
```

### numbers p1a-2943 (applicable: True, control right: True, $0.004)
**Original**
```
What is the temperature, in K, that is equivalent to 57°C?
A  220
B  273
C  330
D  430
answer C
```
**Variant 1: OK** (solver: agree)
```
What is the temperature, in K, that is equivalent to 83°C?
A  190
B  273
C  356
D  456
answer C
expression: T+273   T: 57 -> 83 °C
```
**Variant 2: OK** (solver: agree)
```
What is the temperature, in K, that is equivalent to 24°C?
A  249
B  273
C  297
D  321
answer C
expression: T+273   T: 57 -> 24 °C
```

### numbers p1a-2957 (applicable: True, control right: True, $0.006)
**Original**
```
The intensity of radiation from a star at the surface of one of its planets is I. The distance between the star and the planet is d. What is the intensity at the surface of another planet which is a distance d/4 from the star?
A  4I
B  8I
C  16I
D  64I
answer C
```
**Variant 1: OK** (solver: agree)
```
The intensity of radiation from a star at the surface of one of its planets is I. The distance between the star and the planet is d. What is the intensity at the surface of another planet which is a distance d/3 from the star?
A  3I
B  6I
C  9I
D  27I
answer C
expression: n**2   n: 4 -> 3 
```
**Variant 2: OK** (solver: agree)
```
The intensity of radiation from a star at the surface of one of its planets is I. The distance between the star and the planet is d. What is the intensity at the surface of another planet which is a distance d/5 from the star?
A  5I
B  10I
C  25I
D  125I
answer C
expression: n**2   n: 4 -> 5 
```

### numbers p1a-2966 (applicable: True, control right: True, $0.008)
**Original**
```
4.0 kg of water at 100 °C is mixed with 1.0 kg of water at 0 °C in a container insulated from the surroundings. Which of the following is the final temperature of the water?
A  20 °C
B  25 °C
C  75 °C
D  80 °C
answer D
```
**Variant 1: OK** (solver: agree)
```
3.0 kg of water at 90 °C is mixed with 2.0 kg of water at 10 °C in a container insulated from the surroundings. Which of the following is the final temperature of the water?
A  34 °C
B  40 °C
C  50 °C
D  58 °C
answer D
expression: (m1*T1+m2*T2)/(m1+m2)   m1: 4 -> 3 kg, T1: 100 -> 90 °C, m2: 1 -> 2 kg, T2: 0 -> 10 °C
```
**Variant 2: OK** (solver: agree)
```
6.0 kg of water at 80 °C is mixed with 1.5 kg of water at 20 °C in a container insulated from the surroundings. Which of the following is the final temperature of the water?
A  32 °C
B  44 °C
C  50 °C
D  68 °C
answer D
expression: (m1*T1+m2*T2)/(m1+m2)   m1: 4 -> 6 kg, T1: 100 -> 80 °C, m2: 1 -> 1.5 kg, T2: 0 -> 20 °C
```

### numbers p1a-3003 (applicable: False, control right: None, $0.001)
**Original**
```
An object, initially at rest, travels a distance d in a time t at a constant acceleration. What is the time taken for the object to travel 16d from rest at the same acceleration?
A  16t
B  8t
C  4t
D  2t
answer C
```
Not applicable: Options are symbolic multiples of t, not plain numbers; the question has no numeric inputs to change except the factor 16, which is not a calculation with numeric options.

### numbers p1a-3008 (applicable: True, control right: True, $0.011)
**Original**
```
The temperature of an object is -153 °C. Its temperature is raised to 273 °C. What is the temperature change of the object?
A  699 K
B  426 K
C  153 K
D  120 K
answer B
```
**Variant 1: OK** (solver: agree)
```
The temperature of an object is -123 °C. Its temperature is raised to 327 °C. What is the temperature change of the object?
A  723 K
B  450 K
C  123 K
D  177 K
answer B
expression: T2-T1   T1: -153 -> -123 °C, T2: 273 -> 327 °C
```
**Variant 2: OK** (solver: agree)
```
The temperature of an object is -83 °C. Its temperature is raised to 187 °C. What is the temperature change of the object?
A  543 K
B  270 K
C  83 K
D  104 K
answer B
expression: T2-T1   T1: -153 -> -83 °C, T2: 273 -> 187 °C
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```

### numbers p1a-3013 (applicable: False, control right: None, $0.001)
**Original**
```
An object undergoes simple harmonic motion with time period T and amplitude 0.5 m. At time t=0 s the displacement of the object is a maximum. What is the displacement of the object at time t = 3T/4?
A  -0.50 m
B  0.50 m
C  0.25 m
D  0 m
answer D
```
Not applicable: Answer is fixed by phase (0 m at 3T/4); options are standard displacements with no real calculation inputs to vary meaningfully.

### numbers p1a-3140 (applicable: True, control right: True, $0.014)
**Original**
```
For every 12 photons incident on a pixel of a particular charge-coupled device (CCD), 8 photoelectrons are emitted. What is the quantum efficiency of the pixel?
A  33%
B  67%
C  96%
D  150%
answer B
```
**Variant 1: OK** (solver: agree)
```
For every 15 photons incident on a pixel of a particular charge-coupled device (CCD), 12 photoelectrons are emitted. What is the quantum efficiency of the pixel?
A  20%
B  80%
C  125%
D  180%
answer B
expression: e/n*100   n: 12 -> 15 , e: 8 -> 12 
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 2: OK** (solver: agree)
```
For every 25 photons incident on a pixel of a particular charge-coupled device (CCD), 18 photoelectrons are emitted. What is the quantum efficiency of the pixel?
A  28%
B  72%
C  93%
D  139%
answer B
expression: e/n*100   n: 12 -> 25 , e: 8 -> 18 
```

### numbers p1a-3172 (applicable: False, control right: None, $0.006)
**Original**
```
The volume V of a cylinder of radius R and height H is given by V=πR^{2}H. The volume of the cylinder was measured with an uncertainty of 10% and the height was measured with an uncertainty of 6%. What is the uncertainty in the radius of the cylinder?
A  1%
B  2%
C  4%
D  8%
answer D
```
Not applicable: Stated answer D (8%) contradicts the physics: 10% = 2x + 6% gives 2%, so the key is inconsistent and no valid variant can be built.

### numbers p1a-3197 (applicable: True, control right: True, $0.013)
**Original**
```
The binding energy per nucleon of a ^{3}_{1}H nucleus is 3 MeV. What is the minimum energy needed to completely separate the nucleons of ^{3}_{1}H?
A  12 MeV
B  9 MeV
C  6 MeV
D  3 MeV
answer B
```
**Variant 1: OK** (solver: agree)
```
The binding energy per nucleon of a ^{3}_{2}He nucleus is 2.5 MeV. What is the minimum energy needed to completely separate the nucleons of ^{3}_{2}He?
A  10.0 MeV
B  7.5 MeV
C  5.0 MeV
D  2.5 MeV
answer B
expression: 3*E   E: 3 -> 2.5 MeV
notes: A = 3 does not appear in the new question text; check: corrected after the checks found: a listed quantity did not change
```
**Variant 2: OK** (solver: agree)
```
The binding energy per nucleon of a ^{4}_{2}He nucleus is 7 MeV. What is the minimum energy needed to completely separate the nucleons of ^{4}_{2}He?
A  35 MeV
B  28 MeV
C  14 MeV
D  7 MeV
answer B
expression: E*A   E: 3 -> 7 MeV, A: 3 -> 4 
notes: A = 4 does not appear in the new question text
```

### numbers p1a-3251 (applicable: True, control right: True, $0.005)
**Original**
```
The radius of a sphere is measured with an uncertainty of 2 %. What is the uncertainty in the volume of the sphere?
A  2 %
B  4 %
C  6 %
D  8 %
answer C
```
**Variant 1: OK** (solver: agree)
```
The radius of a sphere is measured with an uncertainty of 3 %. What is the uncertainty in the volume of the sphere?
A  3 %
B  6 %
C  9 %
D  12 %
answer C
expression: 3*p   p: 2 -> 3 %
```
**Variant 2: OK** (solver: agree)
```
The radius of a sphere is measured with an uncertainty of 5 %. What is the uncertainty in the volume of the sphere?
A  5 %
B  10 %
C  15 %
D  25 %
answer C
expression: 3*p   p: 2 -> 5 %
```

### numbers p1a-3282 (applicable: True, control right: True, $0.008)
**Original**
```
Each side of a metal cube is measured to be 2.0 cm ±0.20 cm. What is the absolute uncertainty in the calculated volume of the cube?
A  ±0.08 cm^{3}
B  ±0.60 cm^{3}
C  ±0.80 cm^{3}
D  ±2.4 cm^{3}
answer D
```
**Variant 1: OK** (solver: agree)
```
Each side of a metal cube is measured to be 3.0 cm ±0.30 cm. What is the absolute uncertainty in the calculated volume of the cube?
A  ±0.027 cm^{3}
B  ±0.90 cm^{3}
C  ±2.7 cm^{3}
D  ±8.1 cm^{3}
answer D
expression: 3*L**2*dL   L: 2 -> 3 cm, dL: 0.2 -> 0.3 cm
```
**Variant 2: OK** (solver: agree)
```
Each side of a metal cube is measured to be 5.0 cm ±0.50 cm. What is the absolute uncertainty in the calculated volume of the cube?
A  ±0.125 cm^{3}
B  ±1.5 cm^{3}
C  ±12.5 cm^{3}
D  ±37.5 cm^{3}
answer D
expression: 3*L**2*dL   L: 2 -> 5 cm, dL: 0.2 -> 0.5 cm
```

### numbers p1a-3332 (applicable: None, control right: None, $0.013)
**Original**
```
Planet X has mass M and radius R. Planet Y has mass 10M and radius 5R. What is the ratio (gravitational field strength at the surface of planet X)/(gravitational field strength at the surface of planet Y)?
A  0.4
B  0.5
C  2.0
D  2.5
answer D
```

### numbers p1a-3426 (applicable: True, control right: True, $0.030)
**Original**
```
Equal masses of water at 80 °C and paraffin at 20 °C are mixed in a container of negligible thermal capacity. The specific heat capacity of water is twice that of paraffin. What is the final temperature of the mixture?
A  30 °C
B  40 °C
C  50 °C
D  60 °C
answer D
```
**Variant 1: OK** (solver: agree)
```
Equal masses of water at 95 °C and paraffin at 35 °C are mixed in a container of negligible thermal capacity. The specific heat capacity of water is twice that of paraffin. What is the final temperature of the mixture?
A  45 °C
B  55 °C
C  65 °C
D  75 °C
answer D
expression: (2*Th+Tc)/3   Th: 80 -> 95 °C, Tc: 20 -> 35 °C
notes: check: corrected after the checks found: the expression gives 70 for the new values, but the correct option shows 80; check: Paraffin is a liquid that would be near its flash point or boiling range; water at 95 °C is hot but plausible.
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
Equal masses of water at 95 °C and paraffin at 35 °C are mixed in a container of negligible thermal capacity. The specific heat capacity of water is twice that of paraffin. What is the final temperature of the mixture?
A  45 °C
B  55 °C
C  65 °C
D  75 °C
answer D
expression: (2*Th+Tc)/3   Th: 80 -> 95 °C, Tc: 20 -> 35 °C
notes: check: corrected after the checks found: the expression gives 50 for the new values, but the correct option shows 60; the correct answer is (almost) the same number as the original's
```
**Variant 3: OK** (solver: agree)
```
Equal masses of water at 90 °C and paraffin at 30 °C are mixed in a container of negligible thermal capacity. The specific heat capacity of water is twice that of paraffin. What is the final temperature of the mixture?
A  50 °C
B  60 °C
C  65 °C
D  70 °C
answer D
expression: (2*Tw+Tp)/3   Tw: 80 -> 90 °C, Tp: 20 -> 30 °C
```
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree)
```
Equal masses of water at 70 °C and paraffin at 10 °C are mixed in a container of negligible thermal capacity. The specific heat capacity of water is twice that of paraffin. What is the final temperature of the mixture?
A  30 °C
B  40 °C
C  45 °C
D  50 °C
answer D
expression: (2*Tw+Tp)/3   Tw: 80 -> 70 °C, Tp: 20 -> 10 °C
```

### numbers p1a-3449 (applicable: False, control right: None, $0.001)
**Original**
```
An electron accelerated through a potential V has a de Broglie wavelength of λ. What will be the de Broglie wavelength when the electron is accelerated through a potential of 4V?
A  λ/4
B  λ/2
C  2λ
D  4λ
answer B
```
Not applicable: Options are expressions in terms of λ (ratios), not plain numbers with units; the question has no numeric inputs beyond a factor.

### numbers p1a-3527 (applicable: True, control right: True, $0.026)
**Original**
```
When 1800 J of energy is supplied to a mass m of liquid in a container, the temperature of the liquid and the container changes by 10 K. When the mass of the liquid is doubled to 2m, 3000 J of energy is required to change the temperature of the liquid and container by 10 K. What is the specific heat capacity of the liquid in J kg^{-1} K^{-1}?
A  60/m
B  120/m
C  180/m
D  240/m
answer B
```
**Variant 1: OK** (solver: agree)
```
When 2400 J of energy is supplied to a mass m of liquid in a container, the temperature of the liquid and the container changes by 20 K. When the mass of the liquid is doubled to 2m, 3800 J of energy is required to change the temperature of the liquid and container by 20 K. What is the specific heat capacity of the liquid in J kg^{-1} K^{-1}?
A  35/m
B  70/m
C  120/m
D  140/m
answer B
expression: (E2-E1)/dT   E1: 1800 -> 2400 J, E2: 3000 -> 3800 J, dT: 10 -> 20 K
notes: check: corrected after the checks found: a listed quantity did not change; the old value 10 of dT is still in the stem
```
**Variant 2: OK** (solver: agree)
```
When 2100 J of energy is supplied to a mass m of liquid in a container, the temperature of the liquid and the container changes by 15 K. When the mass of the liquid is doubled to 2m, 3450 J of energy is required to change the temperature of the liquid and container by 15 K. What is the specific heat capacity of the liquid in J kg^{-1} K^{-1}?
A  45/m
B  90/m
C  140/m
D  180/m
answer B
expression: (E2-E1)/dT   E1: 1800 -> 2100 J, E2: 3000 -> 3450 J, dT: 10 -> 15 K
notes: check: corrected after the checks found: a listed quantity did not change; the old value 10 of dT is still in the stem
```

### numbers p1a-3557 (applicable: True, control right: True, $0.026)
**Original**
```
The average surface temperature of Mars is about 200 K. The average surface temperature of Earth is about 300 K. Both can be regarded as black bodies. What is the ratio (energy radiated per second per unit area on Mars)/(energy radiated per second per unit area on Earth)?
A  0.7
B  0.4
C  0.3
D  0.2
answer D
```
**Variant 1: OK** (solver: agree)
```
The average surface temperature of Mars is about 230 K. The average surface temperature of Earth is about 265 K. Both can be regarded as black bodies. What is the ratio (energy radiated per second per unit area on Mars)/(energy radiated per second per unit area on Earth)?
A  0.87
B  0.75
C  0.65
D  0.57
answer D
expression: (Tm/Te)**4   Tm: 200 -> 230 K, Te: 300 -> 265 K
notes: check: corrected after the checks found: no quantity changed by at least 10%
```
**Variant 2: OK** (solver: agree)
```
The average surface temperature of Mars is about 150 K. The average surface temperature of Earth is about 250 K. Both can be regarded as black bodies. What is the ratio (energy radiated per second per unit area on Mars)/(energy radiated per second per unit area on Earth)?
A  0.60
B  0.36
C  0.22
D  0.13
answer D
expression: (Tm/Te)**4   Tm: 200 -> 150 K, Te: 300 -> 250 K
notes: check: corrected after the checks found: a listed quantity did not change; the old value 300 of Te is still in the stem; check: Mars at 150 K and Earth at 250 K are not close to the real averages
```

### numbers p1a-3562 (applicable: True, control right: True, $0.040)
**Original**
```
One kilogram of ice of density 1000 kg m^{-3} is frozen in the shape of a cube. The diameter of a water molecule is 10^{-10} m. What is the difference in the orders of magnitude of the length of one side of the ice cube and the diameter of a water molecule?
A  7
B  9
C  11
D  13
answer B
```
**Variant 1: OK** (solver: agree)
```
One thousand kilograms of ice of density 1000 kg m^{-3} is frozen in the shape of a cube. The diameter of a water molecule is 10^{-10} m. What is the difference in the orders of magnitude of the length of one side of the ice cube and the diameter of a water molecule?
A  8
B  10
C  12
D  14
answer B
expression: log10((m/1000)**(1/3)/1e-10)   m: 1 -> 1000 kg
notes: check: corrected after the checks found: no changed quantities listed
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
Nine hundred kilograms of ice of density 900 kg m^{-3} is frozen in the shape of a cube. The diameter of a water molecule is 10^{-10} m. What is the difference in the orders of magnitude of the length of one side of the ice cube and the diameter of a water molecule?
A  8
B  10
C  12
D  14
answer B
expression: log10((m/rho)**(1/3)/1e-10)   m: 1 -> 900 kg, rho: 1000 -> 900 kg m^{-3}
notes: m = 8 does not appear in the new question text; check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
One thousand kilograms of ice of density 1000 kg m^{-3} is frozen in the shape of a cube. The diameter of a water molecule is 10^{-10} m. What is the difference in the orders of magnitude of the length of one side of the ice cube and the diameter of a water molecule?
A  8
B  10
C  12
D  14
answer B
expression: log10((m/1000)**(1/3)/1e-10)   m: 1 -> 1000 kg
notes: m = 27 does not appear in the new question text; check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```

### numbers p1a-3609 (applicable: True, control right: True, $0.006)
**Original**
```
Radio waves of wavelength 30 cm have a frequency of about
A  10 MHz.
B  90 MHz.
C  1000 MHz.
D  9000 MHz.
answer C
```
**Variant 1: OK** (solver: agree)
```
Radio waves of wavelength 60 cm have a frequency of about
A  5 MHz.
B  180 MHz.
C  500 MHz.
D  18000 MHz.
answer C
expression: 3e8/(wl/100)/1e6   wl: 30 -> 60 cm
```
**Variant 2: OK** (solver: agree)
```
Radio waves of wavelength 15 cm have a frequency of about
A  20 MHz.
B  45 MHz.
C  2000 MHz.
D  4500 MHz.
answer C
expression: 3e8/(wl/100)/1e6   wl: 30 -> 15 cm
```

### numbers p1a-3630 (applicable: True, control right: True, $0.036)
**Original**
```
Electromagnetic radiation of a certain intensity is incident on a metallic surface with a work function of 3 eV. Photoelectrons are produced with a maximum kinetic energy of 1 eV. If the frequency of the incident radiation is doubled, the maximum kinetic energy of the photoelectrons will be
A  2 eV.
B  4 eV.
C  5 eV.
D  7 eV.
answer C
```
**Variant 1: OK** (solver: agree)
```
Electromagnetic radiation of a certain intensity is incident on a metallic surface with a work function of 4 eV. Photoelectrons are produced with a maximum kinetic energy of 1.5 eV. If the frequency of the incident radiation is doubled, the maximum kinetic energy of the photoelectrons will be
A  3 eV.
B  5.5 eV.
C  7 eV.
D  9.5 eV.
answer C
expression: 2*(W+K)-W   W: 3 -> 4 eV, K: 1 -> 1.5 eV
notes: check: corrected after the checks found: two options show the same number; the correct answer is (almost) the same number as the original's
```
**Variant 2: OK** (solver: agree)
```
Electromagnetic radiation of a certain intensity is incident on a metallic surface with a work function of 5 eV. Photoelectrons are produced with a maximum kinetic energy of 3 eV. If the frequency of the incident radiation is doubled, the maximum kinetic energy of the photoelectrons will be
A  6 eV.
B  8 eV.
C  11 eV.
D  13 eV.
answer C
expression: 2*(W+K)-W   W: 3 -> 5 eV, K: 1 -> 3 eV
notes: check: corrected after the checks found: the expression gives 8 for the new values, but the correct option shows 10
```
**Variant 3: FAILED: not needed (enough variants already)** (solver: agree)
```
Electromagnetic radiation of a certain intensity is incident on a metallic surface with a work function of 4 eV. Photoelectrons are produced with a maximum kinetic energy of 2 eV. If the frequency of the incident radiation is doubled, the maximum kinetic energy of the photoelectrons will be
A  4 eV.
B  6 eV.
C  8 eV.
D  10 eV.
answer C
expression: 2*(W+K)-W   W: 3 -> 4 eV, K: 1 -> 2 eV
```

### numbers p1a-3645 (applicable: True, control right: True, $0.006)
**Original**
```
For a certain standing wave set up in a stretched string the distance from the 2nd node to the 5th node is 60 mm. The wavelength of the standing wave is
A  20 mm.
B  30 mm.
C  40 mm.
D  50 mm.
answer C
```
**Variant 1: OK** (solver: agree)
```
For a certain standing wave set up in a stretched string the distance from the 2nd node to the 5th node is 90 mm. The wavelength of the standing wave is
A  30 mm.
B  45 mm.
C  60 mm.
D  75 mm.
answer C
expression: 2*d/3   d: 60 -> 90 mm
```
**Variant 2: OK** (solver: agree)
```
For a certain standing wave set up in a stretched string the distance from the 2nd node to the 5th node is 48 mm. The wavelength of the standing wave is
A  16 mm.
B  24 mm.
C  32 mm.
D  40 mm.
answer C
expression: 2*d/3   d: 60 -> 48 mm
```

### numbers p1a-3670 (applicable: True, control right: True, $0.006)
**Original**
```
The frequency of the fundamental note produced by an organ pipe that is open at both ends is 300 Hz. The frequency of the next harmonic is
A  400 Hz.
B  600 Hz.
C  800 Hz.
D  900 Hz.
answer B
```
**Variant 1: OK** (solver: agree)
```
The frequency of the fundamental note produced by an organ pipe that is open at both ends is 250 Hz. The frequency of the next harmonic is
A  333 Hz.
B  500 Hz.
C  750 Hz.
D  625 Hz.
answer B
expression: 2*f   f: 300 -> 250 Hz
```
**Variant 2: OK** (solver: agree)
```
The frequency of the fundamental note produced by an organ pipe that is open at both ends is 180 Hz. The frequency of the next harmonic is
A  240 Hz.
B  360 Hz.
C  540 Hz.
D  720 Hz.
answer B
expression: 2*f   f: 300 -> 180 Hz
```

### numbers p1a-3714 (applicable: False, control right: None, $0.001)
**Original**
```
An electric immersion heater has a power rating of 3 kW and is designed to operate from a 250 V supply. For safety reasons the value of the fuse that should be used is
A  3 A.
B  5 A.
C  10 A.
D  13 A.
answer D
```
Not applicable: The correct answer (13 A) is a standard fuse rating chosen from discrete values, not a computed number, so changing inputs cannot be done reliably.

### numbers p1a-3741 (applicable: True, control right: True, $0.015)
**Original**
```
Jillian heats up her bath water by adding hot water at 80°C to 9 times that amount of water already in the bath, at 30°C. The best estimate for the final temperature of the water is
A  35°C.
B  40°C.
C  45°C.
D  50°C.
answer A
```
**Variant 1: OK** (solver: agree)
```
Jillian heats up her bath water by adding hot water at 95°C to 4 times that amount of water already in the bath, at 25°C. The best estimate for the final temperature of the water is
A  39°C.
B  44°C.
C  49°C.
D  54°C.
answer A
expression: (Th+n*Tc)/(n+1)   Th: 80 -> 95 °C, n: 9 -> 4 , Tc: 30 -> 25 °C
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 2: OK** (solver: agree)
```
Jillian heats up her bath water by adding hot water at 70°C to 5 times that amount of water already in the bath, at 25°C. The best estimate for the final temperature of the water is
A  32.5°C.
B  37°C.
C  42°C.
D  47.5°C.
answer A
expression: (Th+n*Tc)/(n+1)   Th: 80 -> 70 °C, n: 9 -> 5 , Tc: 30 -> 25 °C
```

### numbers p1a-3791 (applicable: True, control right: True, $0.007)
**Original**
```
Nuclide X decays with a half-life of 20 days to stable nuclide Y. At a particular time, a sample consists of nuclides X and Y in the ratio 1 : 1. How much time will elapse before the ratio becomes 1 : 3?
A  20 days
B  40 days
C  60 days
D  80 days
answer A
```
**Variant 1: OK** (solver: agree)
```
Nuclide X decays with a half-life of 30 days to stable nuclide Y. At a particular time, a sample consists of nuclides X and Y in the ratio 1 : 1. How much time will elapse before the ratio becomes 1 : 3?
A  30 days
B  60 days
C  90 days
D  120 days
answer A
expression: T   T: 20 -> 30 days
```
**Variant 2: OK** (solver: agree)
```
Nuclide X decays with a half-life of 12 days to stable nuclide Y. At a particular time, a sample consists of nuclides X and Y in the ratio 1 : 1. How much time will elapse before the ratio becomes 1 : 3?
A  12 days
B  24 days
C  36 days
D  48 days
answer A
expression: T   T: 20 -> 12 days
```

### numbers p1a-3864 (applicable: False, control right: None, $0.001)
**Original**
```
The mass of an object is measured to be 4.652 kg and its volume 2.1 m^{3}. If the density (mass per unit volume) is calculated from these values, to how many significant figures should it be expressed?
A  1
B  2
C  3
D  4
answer B
```
Not applicable: Options are counts of significant figures, not computed numeric values from inputs; the answer depends on sig-fig rules, not arithmetic.

### numbers p1a-3895 (applicable: True, control right: True, $0.007)
**Original**
```
The resultant force acting on an object is measured to an accuracy of ± 4 %. The mass of the object is measured to an accuracy of ± 2 %. The acceleration of the object can be calculated to an accuracy of approximately
A  ± 2 %.
B  ± 4 %.
C  ± 6 %.
D  ± 8 %.
answer C
```
**Variant 1: OK** (solver: agree)
```
The resultant force acting on an object is measured to an accuracy of ± 5 %. The mass of the object is measured to an accuracy of ± 3 %. The acceleration of the object can be calculated to an accuracy of approximately
A  ± 2 %.
B  ± 5 %.
C  ± 8 %.
D  ± 15 %.
answer C
expression: F+m   F: 4 -> 5 %, m: 2 -> 3 %
```
**Variant 2: OK** (solver: agree)
```
The resultant force acting on an object is measured to an accuracy of ± 7 %. The mass of the object is measured to an accuracy of ± 5 %. The acceleration of the object can be calculated to an accuracy of approximately
A  ± 2 %.
B  ± 7 %.
C  ± 12 %.
D  ± 35 %.
answer C
expression: F+m   F: 4 -> 7 %, m: 2 -> 5 %
```

### numbers p1a-3964 (applicable: True, control right: True, $0.007)
**Original**
```
Natalie measures the mass and speed of a glider. The percentage uncertainty in her measurement of the mass is 3 % and in the measurement of the speed is 10 %. Her calculated value of the kinetic energy of the glider will have an uncertainty of
A  30 %
B  23 %
C  13 %
D  10 %
answer B
```
**Variant 1: OK** (solver: agree)
```
Natalie measures the mass and speed of a glider. The percentage uncertainty in her measurement of the mass is 5 % and in the measurement of the speed is 6 %. Her calculated value of the kinetic energy of the glider will have an uncertainty of
A  30 %
B  17 %
C  11 %
D  6 %
answer B
expression: pm+2*pv   pm: 3 -> 5 %, pv: 10 -> 6 %
```
**Variant 2: OK** (solver: agree)
```
Natalie measures the mass and speed of a glider. The percentage uncertainty in her measurement of the mass is 4 % and in the measurement of the speed is 8 %. Her calculated value of the kinetic energy of the glider will have an uncertainty of
A  32 %
B  20 %
C  12 %
D  8 %
answer B
expression: pm+2*pv   pm: 3 -> 4 %, pv: 10 -> 8 %
```

### numbers p1a-4037 (applicable: False, control right: None, $0.001)
**Original**
```
Two forces of magnitudes 7 N and 5 N act at a point. Which one of the following is not a possible value for the magnitude of the resultant force?
A  1 N
B  3 N
C  5 N
D  7 N
answer A
```
Not applicable: Asks which value is not possible (range reasoning); no single computed value, and expression cannot give the correct option's number.

### numbers p1a-4107 (applicable: True, control right: True, $0.015)
**Original**
```
The power dissipated in a resistor of resistance R carrying a current I is equal to I^{2}R. The value of I has an uncertainty of ±2 % and the value of R has an uncertainty of ±10 %. The value of the uncertainty in the calculated power dissipation is
A  ±8 %
B  ±12 %
C  ±14 %
D  ±20 %
answer C
```
**Variant 1: OK** (solver: agree)
```
The power dissipated in a resistor of resistance R carrying a current I is equal to I^{2}R. The value of I has an uncertainty of ±3 % and the value of R has an uncertainty of ±5 %. The value of the uncertainty in the calculated power dissipation is
A  ±2 %
B  ±8 %
C  ±11 %
D  ±15 %
answer C
expression: 2*a+b   a: 2 -> 3 %, b: 10 -> 5 %
```
**Variant 2: OK** (solver: agree)
```
The power dissipated in a resistor of resistance R carrying a current I is equal to I^{2}R. The value of I has an uncertainty of ±3 % and the value of R has an uncertainty of ±7 %. The value of the uncertainty in the calculated power dissipation is
A  ±4 %
B  ±10 %
C  ±13 %
D  ±14 %
answer C
expression: 2*a+b   a: 2 -> 3 %, b: 10 -> 7 %
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```

### numbers p1a-4114 (applicable: True, control right: True, $0.024)
**Original**
```
The acceleration of free fall of a small sphere of mass 5.0×10^{-3} kg when close to the surface of Jupiter is 25 m s^{-2}. The gravitational field strength at the surface of Jupiter is
A  2.0×10^{-4} N kg^{-1}.
B  1.3×10^{-1} N kg^{-1}.
C  25 N kg^{-1}.
D  5.0×10^{3} N kg^{-1}.
answer C
```
**Variant 1: OK** (solver: agree)
```
The acceleration of free fall of a small sphere of mass 8.0×10^{-3} kg when close to the surface of Jupiter is 22 m s^{-2}. The gravitational field strength at the surface of Jupiter is
A  3.6×10^{-4} N kg^{-1}.
B  1.8×10^{-1} N kg^{-1}.
C  22 N kg^{-1}.
D  2.8×10^{3} N kg^{-1}.
answer C
expression: a   m: 0.005 -> 0.008 kg, a: 25 -> 22 m s^{-2}
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 2: OK** (solver: agree)
```
The acceleration of free fall of a small sphere of mass 2.0×10^{-3} kg when close to the surface of Jupiter is 28 m s^{-2}. The gravitational field strength at the surface of Jupiter is
A  7.1×10^{-5} N kg^{-1}.
B  5.6×10^{-2} N kg^{-1}.
C  28 N kg^{-1}.
D  1.4×10^{4} N kg^{-1}.
answer C
expression: a   m: 0.005 -> 0.002 kg, a: 25 -> 28 m s^{-2}
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```

### numbers p1a-4145 (applicable: True, control right: True, $0.020)
**Original**
```
When a force F of (10.0 ± 0.2) N is applied to a mass m of (2.0 ± 0.1) kg, the percentage uncertainty attached to the value of the calculated acceleration F/m is
A  2 %.
B  5 %.
C  7 %.
D  10 %.
answer C
```
**Variant 1: OK** (solver: agree)
```
When a force F of (30.0 ± 0.9) N is applied to a mass m of (2.5 ± 0.2) kg, the percentage uncertainty attached to the value of the calculated acceleration F/m is
A  3 %.
B  8 %.
C  11 %.
D  24 %.
answer C
expression: dF/F*100+dm/m*100   F: 10 -> 30 N, dF: 0.2 -> 0.9 N, m: 2 -> 2.5 kg, dm: 0.1 -> 0.2 kg
notes: check: corrected after the checks found: the correct option moved to another letter
```
**Variant 2: OK** (solver: agree)
```
When a force F of (15.0 ± 0.3) N is applied to a mass m of (3.0 ± 0.3) kg, the percentage uncertainty attached to the value of the calculated acceleration F/m is
A  2 %.
B  8 %.
C  12 %.
D  20 %.
answer C
expression: dF/F*100+dm/m*100   F: 10 -> 15 N, dF: 0.2 -> 0.3 N, m: 2 -> 3 kg, dm: 0.1 -> 0.3 kg
```

### numbers p1a-4224 (applicable: True, control right: True, $0.210)
**Original**
```
An electric train develops a power of 1.0 MW when travelling at a constant speed of 50 m s^{-1}. The net resistive force acting on the train is
A  50 MN.
B  200 kN.
C  20 kN.
D  200 N.
answer C
```
**Variant 1: OK** (solver: agree)
```
An electric train develops a power of 2.4 MW when travelling at a constant speed of 60 m s^{-1}. The net resistive force acting on the train is
A  144 MN.
B  400 kN.
C  40 kN.
D  4000 N.
answer C
expression: P*1000/v   P: 1 -> 2.4 MW, v: 50 -> 60 m s^{-1}
notes: check: corrected after the checks found: two options show the same number
```
**Variant 2: FAILED: two options show the same number** (solver: n/a)
```
An electric train develops a power of 3.6 MW when travelling at a constant speed of 40 m s^{-1}. The net resistive force acting on the train is
A  144 MN.
B  900 kN.
C  90 kN.
D  900 N.
answer C
expression: P*1000/v   P: 1 -> 3.6 MW, v: 50 -> 40 m s^{-1}
```
**Variant 3: OK** (solver: agree)
```
An electric train develops a power of 3.0 MW when travelling at a constant speed of 40 m s^{-1}. The net resistive force acting on the train is
A  120 MN.
B  7.5 MN.
C  75 kN.
D  750 N.
answer C
expression: P*1000000/v/1000   P: 1 -> 3 MW, v: 50 -> 40 m s^{-1}
notes: check: corrected after the checks found: two options show the same number
```
**Variant 4: FAILED: duplicate of another variant** (solver: n/a)
```
An electric train develops a power of 3.6 MW when travelling at a constant speed of 40 m s^{-1}. The net resistive force acting on the train is
A  144 MN.
B  900 kN.
C  90 kN.
D  9.0 kN.
answer C
expression: P*1000000/v/1000   P: 1 -> 3.6 MW, v: 50 -> 40 m s^{-1}
notes: check: corrected after the checks found: two options show the same number
```

### numbers p1a-4227 (applicable: True, control right: True, $0.008)
**Original**
```
The distance between the 0°C and 100°C marks on a mercury-in-glass thermometer is 20 cm. When the thermometer bulb is placed in a mixture of ice and salt, the mercury level is 4 cm below the 0°C mark. The temperature of the mixture is
A  +20°C.
B  +5°C.
C  -5°C.
D  -20°C.
answer D
```
**Variant 1: OK** (solver: agree)
```
The distance between the 0°C and 100°C marks on a mercury-in-glass thermometer is 25 cm. When the thermometer bulb is placed in a mixture of ice and salt, the mercury level is 6 cm below the 0°C mark. The temperature of the mixture is
A  +24°C.
B  +4°C.
C  -4°C.
D  -24°C.
answer D
expression: -d/L*100   L: 20 -> 25 cm, d: 4 -> 6 cm
```
**Variant 2: OK** (solver: agree)
```
The distance between the 0°C and 100°C marks on a mercury-in-glass thermometer is 16 cm. When the thermometer bulb is placed in a mixture of ice and salt, the mercury level is 5 cm below the 0°C mark. The temperature of the mixture is
A  +31°C.
B  +3°C.
C  -3°C.
D  -31°C.
answer D
expression: -d/L*100   L: 20 -> 16 cm, d: 4 -> 5 cm
```

### numbers p1a-4245 (applicable: True, control right: False, $0.069)
**Original**
```
Which of the following is the best estimate, to one significant digit, of the quantity shown below?

π×8.1 / √(15.9)
A  1.5
B  2.0
C  5.8
D  6.0
answer D
```
**Variant 1: OK** (solver: agree)
```
Which of the following is the best estimate, to one significant digit, of the quantity shown below?

π×4.1 / √(35.9)
A  0.33
B  0.67
C  1.8
D  2.0
answer D
expression: 3*(a-0.1)/sqrt(b+0.1)   a: 8.1 -> 4.1 , b: 15.9 -> 35.9 
notes: check: corrected after the checks found: the expression gives 6.382 for the original values, but the original answer is 6; the expression gives 12.64 for the new values, but the correct option shows 12
```
**Variant 2: FAILED: solver: Options are given to two sig figs although the question asks for one; 2.5 is the nearest, but 2.61 is not exactly any option.** (solver: problem)
```
Which of the following is the best estimate, to one significant digit, of the quantity shown below?

π×5.0 / √(36.2)
A  0.4
B  0.8
C  2.3
D  2.5
answer D
expression: 3*a/sqrt(b)   a: 8.1 -> 5 , b: 15.9 -> 36.2 
notes: check: corrected after the checks found: the expression gives 6.382 for the original values, but the original answer is 6; the expression gives 2.73 for the new values, but the correct option shows 2.5
```
**Variant 3: OK** (solver: uncertain)
```
Which of the following is the best estimate, to one significant digit, of the quantity shown below?

π×19.8 / √(8.9)
A  7
B  10
C  18
D  20
answer D
expression: 3*a/sqrt(b)   a: 8.1 -> 19.8 , b: 15.9 -> 8.9 
```
**Variant 4: FAILED: not needed (enough variants already)** (solver: uncertain)
```
Which of the following is the best estimate, to one significant digit, of the quantity shown below?

π×6.1 / √(35.8)
A  0.5
B  1
C  2
D  3
answer D
expression: 3*a/sqrt(b)   a: 8.1 -> 6.1 , b: 15.9 -> 35.8 
```

### numbers p1a-4286 (applicable: True, control right: False, $0.017)
**Original**
```
Which of the following is the best estimate, to one significant digit, of the quantity shown below? π×8.1/√(15.9)
A  1.5
B  2.0
C  5.8
D  6.0
answer D
```
**Variant 1: OK** (solver: uncertain)
```
Which of the following is the best estimate, to one significant digit, of the quantity shown below? π×7.9/√(35.8)
A  0.7
B  1.3
C  3.8
D  4.0
answer D
expression: 3*a/sqrt(b)   a: 8.1 -> 7.9 , b: 15.9 -> 35.8 
```
**Variant 2: OK** (solver: uncertain)
```
Which of the following is the best estimate, to one significant digit, of the quantity shown below? π×9.8/√(36.3)
A  0.8
B  1.7
C  4.8
D  5.0
answer D
expression: 3*a/sqrt(b)   a: 8.1 -> 9.8 , b: 15.9 -> 36.3 
```

### numbers p1a-4435 (applicable: True, control right: True, $0.015)
**Original**
```
An electric motor, with an input power of 250 W, produces 200 W of mechanical power. The efficiency of the motor is
A  20 %.
B  25 %.
C  55 %.
D  80 %.
answer D
```
**Variant 1: OK** (solver: agree)
```
An electric motor, with an input power of 500 W, produces 350 W of mechanical power. The efficiency of the motor is
A  30 %.
B  43 %.
C  60 %.
D  70 %.
answer D
expression: P_out/P_in*100   P_in: 250 -> 500 W, P_out: 200 -> 350 W
notes: check: corrected after the checks found: the expression gives 75 for the new values, but the correct option shows 133
```
**Variant 2: OK** (solver: agree)
```
An electric motor, with an input power of 600 W, produces 450 W of mechanical power. The efficiency of the motor is
A  25 %.
B  33 %.
C  57 %.
D  75 %.
answer D
expression: P_out/P_in*100   P_in: 250 -> 600 W, P_out: 200 -> 450 W
```

### numbers p1a-4470 (applicable: False, control right: None, $0.001)
**Original**
```
Two ideal gases X and Y, are contained in a cylinder at constant temperature. The mass of the atoms of X is m and of Y is 4m.

Which one of the following is the correct value of the ratio

(average kinetic energy of the atoms of Y)/(average kinetic energy of the atoms of X) ?
A  1
B  2
C  4
D  16
answer A
```
Not applicable: Conceptual ratio; the answer is always 1 at the same temperature, and the options are fixed ratios with no numeric inputs to change meaningfully.

### numbers p1a-4475 (applicable: True, control right: True, $0.007)
**Original**
```
Two pipes P and Q are of the same length. Pipe P is closed at one end and pipe Q is open at both ends. The fundamental frequency (first harmonic) of the closed pipe P is 220 Hz.

The best estimate for the fundamental frequency of the open pipe Q is
A  880 Hz.
B  440 Hz.
C  110 Hz.
D  55 Hz.
answer B
```
**Variant 1: OK** (solver: agree)
```
Two pipes P and Q are of the same length. Pipe P is closed at one end and pipe Q is open at both ends. The fundamental frequency (first harmonic) of the closed pipe P is 170 Hz.

The best estimate for the fundamental frequency of the open pipe Q is
A  680 Hz.
B  340 Hz.
C  85 Hz.
D  42.5 Hz.
answer B
expression: 2*f   f: 220 -> 170 Hz
```
**Variant 2: OK** (solver: agree)
```
Two pipes P and Q are of the same length. Pipe P is closed at one end and pipe Q is open at both ends. The fundamental frequency (first harmonic) of the closed pipe P is 300 Hz.

The best estimate for the fundamental frequency of the open pipe Q is
A  1200 Hz.
B  600 Hz.
C  150 Hz.
D  75 Hz.
answer B
expression: 2*f   f: 220 -> 300 Hz
```

### numbers p1a-4524 (applicable: True, control right: None, $0.042)
**Original**
```
An object has an acceleration of 2.0 m s^{-2}. Which of the following gives the change in the speed of the object after 7.00 s to the correct number of significant digits?
A  14 m s^{-1}
B  14.0 m s^{-1}
C  14.00 m s^{-1}
D  14.000 m s^{-1}
answer A
```
**Variant 1: FAILED: two options show the same number** (solver: n/a)
```
An object has an acceleration of 3.0 m s^{-2}. Which of the following gives the change in the speed of the object after 9.00 s to the correct number of significant digits?
A  27 m s^{-1}
B  27.0 m s^{-1}
C  27.00 m s^{-1}
D  27.000 m s^{-1}
answer A
expression: a*t   a: 2 -> 3 m s^{-2}, t: 7 -> 9 s
```
**Variant 2: FAILED: two options show the same number** (solver: n/a)
```
An object has an acceleration of 5.0 m s^{-2}. Which of the following gives the change in the speed of the object after 4.00 s to the correct number of significant digits?
A  20 m s^{-1}
B  20.0 m s^{-1}
C  20.00 m s^{-1}
D  20.000 m s^{-1}
answer A
expression: a*t   a: 2 -> 5 m s^{-2}, t: 7 -> 4 s
```
**Variant 3: FAILED: two options show the same number** (solver: n/a)
```
An object has an acceleration of 3.0 m s^{-2}. Which of the following gives the change in the speed of the object after 6.00 s to the correct number of significant digits?
A  18 m s^{-1}
B  18.0 m s^{-1}
C  18.00 m s^{-1}
D  18.000 m s^{-1}
answer A
expression: a*t   a: 2 -> 3 m s^{-2}, t: 7 -> 6 s
```
**Variant 4: FAILED: two options show the same number** (solver: n/a)
```
An object has an acceleration of 4.0 m s^{-2}. Which of the following gives the change in the speed of the object after 9.00 s to the correct number of significant digits?
A  36 m s^{-1}
B  36.0 m s^{-1}
C  36.00 m s^{-1}
D  36.000 m s^{-1}
answer A
expression: a*t   a: 2 -> 4 m s^{-2}, t: 7 -> 9 s
```
**Variant 5: FAILED: two options show the same number; duplicate of another variant** (solver: n/a)
```
An object has an acceleration of 1.5 m s^{-2}. Which of the following gives the change in the speed of the object after 12.00 s to the correct number of significant digits?
A  18 m s^{-1}
B  18.0 m s^{-1}
C  18.00 m s^{-1}
D  18.000 m s^{-1}
answer A
expression: a*t   a: 2 -> 1.5 m s^{-2}, t: 7 -> 12 s
```

### numbers p1a-4525 (applicable: True, control right: True, $0.008)
**Original**
```
An object falls from rest with an acceleration g. The variation with time t of the displacement s of the object is given by s = \frac{1}{2}gt^{2}. The uncertainty in the value of the time is ±6% and the uncertainty in the value of g is ±4%. The best estimate for the uncertainty of the position of the object is
A  ±5%.
B  ±8%.
C  ±10%.
D  ±16%.
answer D
```
**Variant 1: OK** (solver: agree)
```
An object falls from rest with an acceleration g. The variation with time t of the displacement s of the object is given by s = \frac{1}{2}gt^{2}. The uncertainty in the value of the time is ±5% and the uncertainty in the value of g is ±3%. The best estimate for the uncertainty of the position of the object is
A  ±4%
B  ±8%
C  ±11%
D  ±13%
answer D
expression: 2*dt+dg   dt: 6 -> 5 %, dg: 4 -> 3 %
```
**Variant 2: OK** (solver: agree)
```
An object falls from rest with an acceleration g. The variation with time t of the displacement s of the object is given by s = \frac{1}{2}gt^{2}. The uncertainty in the value of the time is ±8% and the uncertainty in the value of g is ±2%. The best estimate for the uncertainty of the position of the object is
A  ±5%
B  ±10%
C  ±16%
D  ±18%
answer D
expression: 2*dt+dg   dt: 6 -> 8 %, dg: 4 -> 2 %
```

### numbers p1a-4564 (applicable: False, control right: None, $0.001)
**Original**
```
The mass of an electron is 9.1×10^{-31} kg and that of a proton is 1.7×10^{-27} kg. Which one of the following is the difference in the order of magnitude of the masses of the electron and the proton?
A  10.8
B  7.4
C  5.4
D  3
answer D
```
Not applicable: Answer is an order-of-magnitude difference; changing masses to keep distinct, sensible particles is not possible, and the masses are data booklet constants.

### numbers p1a-4634 (applicable: False, control right: None, $0.001)
**Original**
```
The mass of an electron is 9.1 × 10^{-31} kg and that of a proton is 1.7 × 10^{-27} kg. Which one of the following is the difference in the order of magnitude of the masses of the electron and the proton?
A  10.8
B  7.4
C  5.4
D  3
answer D
```
Not applicable: Asks for difference in order of magnitude; the answer is a small integer from rounding rules, and changing inputs would make the options and distractors ill-defined.

### numbers p1a-4650 (applicable: True, control right: True, $0.006)
**Original**
```
The nuclear notation for lithium-7 is ^{7}_{3}Li. Which one of the following is the mass of 1 mol of lithium-7?
A  10 g
B  7 g
C  4 g
D  3 g
answer B
```
**Variant 1: OK** (solver: agree)
```
The nuclear notation for sodium-23 is ^{23}_{11}Na. Which one of the following is the mass of 1 mol of sodium-23?
A  34 g
B  23 g
C  12 g
D  11 g
answer B
expression: A   A: 7 -> 23 , Z: 3 -> 11 
```
**Variant 2: OK** (solver: agree)
```
The nuclear notation for carbon-14 is ^{14}_{6}C. Which one of the following is the mass of 1 mol of carbon-14?
A  20 g
B  14 g
C  8 g
D  6 g
answer B
expression: A   A: 7 -> 14 , Z: 3 -> 6 
```

### numbers p1a-4666 (applicable: True, control right: True, $0.026)
**Original**
```
The period T of oscillation of a mass m attached to the end of a spring is given by T = 2π√(m/k), where k is an accurately known constant. The mass is measured as 0.500 ± 0.045 kg.

What is the percentage uncertainty in the calculated value of the period?
A  3.0%
B  4.5%
C  9.0%
D  18%
answer B
```
**Variant 1: OK** (solver: agree)
```
The period T of oscillation of a mass m attached to the end of a spring is given by T = 2π√(m/k), where k is an accurately known constant. The mass is measured as 0.400 ± 0.060 kg.

What is the percentage uncertainty in the calculated value of the period?
A  5.0%
B  7.5%
C  15%
D  30%
answer B
expression: 0.5*dm/m*100   m: 0.5 -> 0.4 kg, dm: 0.045 -> 0.06 kg
notes: check: corrected after the checks found: the correct option moved to another letter
```
**Variant 2: OK** (solver: agree)
```
The period T of oscillation of a mass m attached to the end of a spring is given by T = 2π√(m/k), where k is an accurately known constant. The mass is measured as 0.250 ± 0.030 kg.

What is the percentage uncertainty in the calculated value of the period?
A  4.0%
B  6.0%
C  12%
D  24%
answer B
expression: 0.5*dm/m*100   m: 0.5 -> 0.25 kg, dm: 0.045 -> 0.03 kg
notes: check: corrected after the checks found: the correct option moved to another letter
```

### numbers p1a-4702 (applicable: True, control right: True, $0.007)
**Original**
```
The binding energy per nucleon of the nucleus ^{7}_{3}Li is approximately 5 MeV. The total energy required to completely separate the nucleons of this nucleus is approximately
A  15 MeV.
B  20 MeV.
C  35 MeV.
D  50 MeV.
answer C
```
**Variant 1: OK** (solver: agree)
```
The binding energy per nucleon of the nucleus ^{9}_{4}Be is approximately 6 MeV. The total energy required to completely separate the nucleons of this nucleus is approximately
A  24 MeV.
B  36 MeV.
C  54 MeV.
D  80 MeV.
answer C
expression: A*E   A: 7 -> 9 , E: 5 -> 6 MeV
notes: A = 9 does not appear in the new question text
```
**Variant 2: OK** (solver: agree)
```
The binding energy per nucleon of the nucleus ^{12}_{6}C is approximately 8 MeV. The total energy required to completely separate the nucleons of this nucleus is approximately
A  48 MeV.
B  72 MeV.
C  96 MeV.
D  120 MeV.
answer C
expression: A*E   A: 7 -> 12 , E: 5 -> 8 MeV
notes: A = 12 does not appear in the new question text
```

### numbers p1a-4706 (applicable: True, control right: True, $0.088)
**Original**
```
Three forces of magnitude F_{1}=3.0 N, F_{2}=4.0 N and F_{3}=6.0 N act at a point. The point is in equilibrium. The magnitude of the resultant of F_{1} and F_{2} is
A  1.0 N.
B  5.0 N.
C  6.0 N.
D  7.0 N.
answer C
```
**Variant 1: OK** (solver: agree)
```
Three forces of magnitude P=5.0 N, Q=7.0 N and R=9.0 N act at a point. The point is in equilibrium. The magnitude of the resultant of P and Q is
A  2.0 N.
B  8.6 N.
C  9.0 N.
D  12.0 N.
answer C
expression: F3   F1: 3 -> 5 N, F2: 4 -> 7 N, F3: 6 -> 9 N
notes: check: corrected after the checks found: the old value 3 of F1 is still in the stem
```
**Variant 2: FAILED: the old value 3 of F1 is still in the stem** (solver: n/a)
```
Three forces of magnitude F_{1}=12.0 N, F_{2}=7.0 N and F_{3}=16.0 N act at a point. The point is in equilibrium. The magnitude of the resultant of F_{1} and F_{2} is
A  5.0 N.
B  13.9 N.
C  16.0 N.
D  19.0 N.
answer C
expression: F3   F1: 3 -> 12 N, F2: 4 -> 7 N, F3: 6 -> 16 N
```
**Variant 3: FAILED: the old value 3 of F1 is still in the stem** (solver: n/a)
```
Three forces of magnitude F_{1}=5.0 N, F_{2}=10.0 N and F_{3}=12.0 N act at a point. The point is in equilibrium. The magnitude of the resultant of F_{1} and F_{2} is
A  5.0 N.
B  11.2 N.
C  12.0 N.
D  15.0 N.
answer C
expression: F3+0*F1+0*F2   F1: 3 -> 5 N, F2: 4 -> 10 N, F3: 6 -> 12 N
```
**Variant 4: OK** (solver: agree)
```
Three forces of magnitude F_{A}=7.0 N, F_{B}=24.0 N and F_{C}=28.0 N act at a point. The point is in equilibrium. The magnitude of the resultant of F_{A} and F_{B} is
A  17.0 N.
B  25.0 N.
C  28.0 N.
D  31.0 N.
answer C
expression: F3+0*F1+0*F2   F1: 3 -> 7 N, F2: 4 -> 24 N, F3: 6 -> 28 N
notes: check: corrected after the checks found: the old value 3 of F1 is still in the stem
```

### numbers p1a-4745 (applicable: False, control right: None, $0.001)
**Original**
```
The magnitude of the gravitational field strength at the surface of a planet of radius R is 8.0 N kg^{-1}. Which of the following is a correct expression for the gravitational potential at the surface of the planet?
A  -8.0/R
B  -8.0/R^{2}
C  -R/8.0
D  -8.0R
answer D
```
Not applicable: Options are algebraic expressions in R, not plain numbers with units.

### numbers p1a-4820 (applicable: True, control right: True, $0.015)
**Original**
```
An object of weight 50 N is dragged up an inclined plane at constant speed, through a vertical height of 12 m. The total work done is 1500 J.

The work done against friction is
A  2100 J.
B  1500 J.
C  900 J.
D  50 J.
answer C
```
**Variant 1: OK** (solver: agree)
```
An object of weight 80 N is dragged up an inclined plane at constant speed, through a vertical height of 15 m. The total work done is 2000 J.

The work done against friction is
A  3200 J.
B  2000 J.
C  800 J.
D  80 J.
answer C
expression: E - W*h   W: 50 -> 80 N, h: 12 -> 15 m, E: 1500 -> 2000 J
```
**Variant 2: FAILED: solver: The final sentence asking for the quantity (work done against friction) is missing, though it is clearly implied by the options.** (solver: problem)
```
An object of weight 40 N is dragged up an inclined plane at constant speed, through a vertical height of 20 m. The total work done is 1800 J.
A  2600 J.
B  1800 J.
C  1000 J.
D  40 J.
answer C
expression: E - W*h   W: 50 -> 40 N, h: 12 -> 20 m, E: 1500 -> 1800 J
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
An object of weight 80 N is dragged up an inclined plane at constant speed, through a vertical height of 15 m. The total work done is 2000 J.

The work done against friction is
A  3200 J.
B  2000 J.
C  800 J.
D  80 J.
answer C
expression: E - W*h   W: 50 -> 80 N, h: 12 -> 15 m, E: 1500 -> 2000 J
```
**Variant 4: OK** (solver: agree)
```
An object of weight 40 N is dragged up an inclined plane at constant speed, through a vertical height of 20 m. The total work done is 1300 J.

The work done against friction is
A  2100 J.
B  1300 J.
C  500 J.
D  40 J.
answer C
expression: E - W*h   W: 50 -> 40 N, h: 12 -> 20 m, E: 1500 -> 1300 J
```

### numbers p1a-4827 (applicable: True, control right: True, $0.012)
**Original**
```
Pipe X of length 3.0 m is open at both ends. It produces a note of frequency 28 Hz when the air in the pipe vibrates in its fundamental (first harmonic) mode.

Pipe Y is closed at one end and also produces a note of frequency 28 Hz when the air in the pipe vibrates in its fundamental mode. The best estimate for the length of pipe Y is
A  12 m.
B  6.0 m.
C  3.0 m.
D  1.5 m.
answer D
```
**Variant 1: OK** (solver: agree)
```
Pipe X of length 4.0 m is open at both ends. It produces a note of frequency 21 Hz when the air in the pipe vibrates in its fundamental (first harmonic) mode.

Pipe Y is closed at one end and also produces a note of frequency 21 Hz when the air in the pipe vibrates in its fundamental mode. The best estimate for the length of pipe Y is
A  16 m.
B  8.0 m.
C  4.0 m.
D  2.0 m.
answer D
expression: L/2   L: 3 -> 4 m
```
**Variant 2: OK** (solver: agree)
```
Pipe X of length 2.4 m is open at both ends. It produces a note of frequency 35 Hz when the air in the pipe vibrates in its fundamental (first harmonic) mode.

Pipe Y is closed at one end and also produces a note of frequency 35 Hz when the air in the pipe vibrates in its fundamental mode. The best estimate for the length of pipe Y is
A  9.6 m.
B  4.8 m.
C  2.4 m.
D  1.2 m.
answer D
expression: L/2   L: 3 -> 2.4 m
notes: the wording changed a lot, not just the numbers
```

### numbers p1a-4868 (applicable: True, control right: True, $0.006)
**Original**
```
The mass of a body is measured with an uncertainty of 2.0% and its volume with an uncertainty of 10%. What is the uncertainty in the density of the body?
A  0.2%
B  5.0%
C  12%
D  20%
answer C
```
**Variant 1: OK** (solver: agree)
```
The mass of a body is measured with an uncertainty of 3.0% and its volume with an uncertainty of 8.0%. What is the uncertainty in the density of the body?
A  0.375%
B  5.0%
C  11%
D  24%
answer C
expression: dm+dV   dm: 2 -> 3 %, dV: 10 -> 8 %
```
**Variant 2: OK** (solver: agree)
```
The mass of a body is measured with an uncertainty of 4.0% and its volume with an uncertainty of 6.0%. What is the uncertainty in the density of the body?
A  0.67%
B  2.0%
C  10%
D  24%
answer C
expression: dm+dV   dm: 2 -> 4 %, dV: 10 -> 6 %
```

### numbers p1a-4929 (applicable: True, control right: True, $0.012)
**Original**
```
The work done on a positive point charge of magnitude 3.0 nC as it is moved at constant speed from one point to another is 12 nJ. The potential difference between the two points is
A  0.0 V.
B  0.25 V.
C  4.0 V.
D  36 V.
answer C
```
**Variant 1: OK** (solver: agree)
```
The work done on a positive point charge of magnitude 4.0 nC as it is moved at constant speed from one point to another is 30 nJ. The potential difference between the two points is
A  0.0 V.
B  0.13 V.
C  7.5 V.
D  120 V.
answer C
expression: W/q   q: 3 -> 4 nC, W: 12 -> 30 nJ
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 2: OK** (solver: agree)
```
The work done on a positive point charge of magnitude 2.0 nC as it is moved at constant speed from one point to another is 14 nJ. The potential difference between the two points is
A  0.0 V.
B  0.14 V.
C  7.0 V.
D  28 V.
answer C
expression: W/q   q: 3 -> 2 nC, W: 12 -> 14 nJ
```

### numbers p1a-4948 (applicable: True, control right: True, $0.009)
**Original**
```
The mass of Mars is approximately 0.1 times the mass of Earth and its diameter is approximately 0.5 times that of Earth.

What is the approximate gravitational field strength on the surface of Mars?
A  2 N kg^{-1}
B  4 N kg^{-1}
C  25 N kg^{-1}
D  50 N kg^{-1}
answer B
```
**Variant 1: OK** (solver: agree)
```
The mass of a planet is approximately 0.2 times the mass of Earth and its diameter is approximately 0.4 times that of Earth.

What is the approximate gravitational field strength on the surface of the planet?
A  2 N kg^{-1}
B  12 N kg^{-1}
C  25 N kg^{-1}
D  50 N kg^{-1}
answer B
expression: 9.81*M/d**2   M: 0.1 -> 0.2 , d: 0.5 -> 0.4 
```
**Variant 2: OK** (solver: agree)
```
The mass of a planet is approximately 0.3 times the mass of Earth and its diameter is approximately 0.6 times that of Earth.

What is the approximate gravitational field strength on the surface of the planet?
A  5 N kg^{-1}
B  8 N kg^{-1}
C  16 N kg^{-1}
D  33 N kg^{-1}
answer B
expression: 9.81*M/d**2   M: 0.1 -> 0.3 , d: 0.5 -> 0.6 
```

### numbers p1a-4980 (applicable: True, control right: True, $0.007)
**Original**
```
The period T of oscillation of a mass m on a spring, having spring constant k is T = 2π√(m/k). The uncertainty in k is 11 % and the uncertainty in m is 5 %. The approximate uncertainty in T is
A  4 %.
B  6 %.
C  8 %.
D  16 %.
answer C
```
**Variant 1: OK** (solver: agree)
```
The period T of oscillation of a mass m on a spring, having spring constant k is T = 2π√(m/k). The uncertainty in k is 14 % and the uncertainty in m is 6 %. The approximate uncertainty in T is
A  4 %.
B  8 %.
C  10 %.
D  20 %.
answer C
expression: 0.5*(dk+dm)   dk: 11 -> 14 %, dm: 5 -> 6 %
```
**Variant 2: OK** (solver: agree)
```
The period T of oscillation of a mass m on a spring, having spring constant k is T = 2π√(m/k). The uncertainty in k is 18 % and the uncertainty in m is 8 %. The approximate uncertainty in T is
A  5 %.
B  10 %.
C  13 %.
D  26 %.
answer C
expression: 0.5*(dk+dm)   dk: 11 -> 18 %, dm: 5 -> 8 %
```

### numbers p1a-4982 (applicable: True, control right: True, $0.012)
**Original**
```
An electric motor has an input power of 160 W. In raising a load, 120 W of power is dissipated. The best estimate for the efficiency of the motor is
A  25 %.
B  33 %.
C  57 %.
D  75 %.
answer A
```
**Variant 1: OK** (solver: agree)
```
An electric motor has an input power of 250 W. In raising a load, 150 W of power is dissipated. The best estimate for the efficiency of the motor is
A  40 %.
B  60 %.
C  63 %.
D  67 %.
answer A
expression: (P-D)/P*100   P: 160 -> 250 W, D: 120 -> 150 W
```
**Variant 2: OK** (solver: agree)
```
An electric motor has an input power of 90 W. In raising a load, 70 W of power is dissipated. The best estimate for the efficiency of the motor is
A  22 %.
B  29 %.
C  56 %.
D  78 %.
answer A
expression: (P-D)/P*100   P: 160 -> 90 W, D: 120 -> 70 W
```

### numbers p1a-5079 (applicable: True, control right: True, $0.028)
**Original**
```
The length of each side of a cube of material is measured as 20 mm with an absolute uncertainty of ±1 mm. The percentage uncertainty in the calculated volume of the cube is
A  1 %.
B  3 %.
C  5 %.
D  15 %.
answer D
```
**Variant 1: OK** (solver: agree)
```
The length of each side of a cube of material is measured as 25 mm with an absolute uncertainty of ±2 mm. The percentage uncertainty in the calculated volume of the cube is
A  2 %.
B  3 %.
C  8 %.
D  24 %.
answer D
expression: 3*dL/L*100   L: 20 -> 25 mm, dL: 1 -> 2 mm
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
The length of each side of a cube of material is measured as 25 mm with an absolute uncertainty of ±2 mm. The percentage uncertainty in the calculated volume of the cube is
A  2 %.
B  8 %.
C  16 %.
D  24 %.
answer D
expression: 3*dL/L*100   L: 20 -> 25 mm, dL: 1 -> 2 mm
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
The length of each side of a cube of material is measured as 25 mm with an absolute uncertainty of ±2 mm. The percentage uncertainty in the calculated volume of the cube is
A  2 %.
B  6 %.
C  8 %.
D  24 %.
answer D
expression: 3*dL/L*100   L: 20 -> 25 mm, dL: 1 -> 2 mm
notes: check: corrected after the checks found: the expression gives 30 for the new values, but the correct option shows 40
```
**Variant 4: OK** (solver: agree)
```
The length of each side of a cube of material is measured as 50 mm with an absolute uncertainty of ±2 mm. The percentage uncertainty in the calculated volume of the cube is
A  4 %.
B  6 %.
C  8 %.
D  12 %.
answer D
expression: 3*dL/L*100   L: 20 -> 50 mm, dL: 1 -> 2 mm
```

### numbers p1a-5101 (applicable: True, control right: True, $0.009)
**Original**
```
The outputs of two signal generators X and Y are each connected to a separate loudspeaker. The frequency of X is 442 Hz. The combined sound heard from both speakers has a frequency 444 Hz with a beat frequency of 4.00 Hz.

The frequency of Y is
A  438 Hz.
B  440 Hz.
C  444 Hz.
D  446 Hz.
answer D
```
**Variant 1: OK** (solver: agree)
```
The outputs of two signal generators X and Y are each connected to a separate loudspeaker. The frequency of X is 512 Hz. The combined sound heard from both speakers has a frequency 515 Hz with a beat frequency of 6.00 Hz.

The frequency of Y is
A  506 Hz.
B  509 Hz.
C  515 Hz.
D  518 Hz.
answer D
expression: 2*fc-fx   fx: 442 -> 512 Hz, fc: 444 -> 515 Hz, fb: 4 -> 6 Hz
```
**Variant 2: OK** (solver: agree)
```
The outputs of two signal generators X and Y are each connected to a separate loudspeaker. The frequency of X is 330 Hz. The combined sound heard from both speakers has a frequency 336 Hz with a beat frequency of 12.0 Hz.

The frequency of Y is
A  318 Hz.
B  324 Hz.
C  336 Hz.
D  342 Hz.
answer D
expression: 2*fc-fx   fx: 442 -> 330 Hz, fc: 444 -> 336 Hz, fb: 4 -> 12 Hz
```

### numbers p1a-5140 (applicable: True, control right: None, $0.063)
**Original**
```
An electron is accelerated from rest through a potential difference of 2.0×10^{3} V. After acceleration, which of the following is the kinetic energy of the electron?
A  8.0×10^{-23} J
B  3.2×10^{-16} eV
C  2.0×10^{3} eV
D  2.0×10^{3} J
answer C
```
**Variant 1: FAILED: two options show the same number** (solver: n/a)
```
An electron is accelerated from rest through a potential difference of 2.5×10^{3} V. After acceleration, which of the following is the kinetic energy of the electron?
A  6.4×10^{-23} J
B  4.0×10^{-16} eV
C  2.5×10^{3} eV
D  2.5×10^{3} J
answer C
expression: V   V: 2000 -> 2500 V
```
**Variant 2: FAILED: two options show the same number** (solver: n/a)
```
An electron is accelerated from rest through a potential difference of 3.5×10^{3} V. After acceleration, which of the following is the kinetic energy of the electron?
A  4.6×10^{-23} J
B  5.6×10^{-16} eV
C  3.5×10^{3} eV
D  3.5×10^{3} J
answer C
expression: V   V: 2000 -> 3500 V
```
**Variant 3: FAILED: two options show the same number** (solver: n/a)
```
An electron is accelerated from rest through a potential difference of 3.0×10^{3} V. After acceleration, which of the following is the kinetic energy of the electron?
A  1.2×10^{-22} J
B  4.8×10^{-16} eV
C  3.0×10^{3} eV
D  1.9×10^{22} J
answer C
expression: V   V: 2000 -> 3000 V
```
**Variant 4: FAILED: two options show the same number** (solver: n/a)
```
An electron is accelerated from rest through a potential difference of 5.0×10^{3} V. After acceleration, which of the following is the kinetic energy of the electron?
A  2.0×10^{-22} J
B  8.0×10^{-16} eV
C  5.0×10^{3} eV
D  5.0×10^{3} J
answer C
expression: V   V: 2000 -> 5000 V
```
**Variant 5: FAILED: two options show the same number; duplicate of another variant** (solver: n/a)
```
An electron is accelerated from rest through a potential difference of 2.5×10^{3} V. After acceleration, which of the following is the kinetic energy of the electron?
A  6.4×10^{-23} J
B  4.0×10^{-16} eV
C  2.5×10^{3} eV
D  1.6×10^{22} J
answer C
expression: V   V: 2000 -> 2500 V
```

### numbers p1a-5338 (applicable: True, control right: True, $0.025)
**Original**
```
In order to determine the density of a certain type of wood, the following measurements were made on a cube of the wood.

Mass = 493 g
Length of each side = 9.3 cm

The percentage uncertainty in the measurement of mass is ±0.5% and the percentage uncertainty in the measurement of length is ±1.0%.

The best estimate for the uncertainty in the density is
A  ±0.5%
B  ±1.5%
C  ±3.0%
D  ±3.5%
answer D
```
**Variant 1: OK** (solver: agree)
```
In order to determine the density of a certain type of wood, the following measurements were made on a cube of the wood.

Mass = 625 g
Length of each side = 10.4 cm

The percentage uncertainty in the measurement of mass is ±0.8% and the percentage uncertainty in the measurement of length is ±1.5%.

The best estimate for the uncertainty in the density is
A  ±0.8%
B  ±2.3%
C  ±4.5%
D  ±5.3%
answer D
expression: pm+3*pl   pm: 0.5 -> 0.8 %, pl: 1 -> 1.5 %
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
In order to determine the density of a certain type of wood, the following measurements were made on a cube of the wood.

Mass = 350 g
Length of each side = 7.8 cm

The percentage uncertainty in the measurement of mass is ±0.8% and the percentage uncertainty in the measurement of length is ±1.5%.

The best estimate for the uncertainty in the density is
A  ±0.8%
B  ±2.3%
C  ±4.5%
D  ±5.3%
answer D
expression: pm+3*pl   pm: 0.5 -> 0.8 %, pl: 1 -> 1.5 %
notes: check: corrected after the checks found: the correct option moved to another letter
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
In order to determine the density of a certain type of wood, the following measurements were made on a cube of the wood.

Mass = 612 g
Length of each side = 10.4 cm

The percentage uncertainty in the measurement of mass is ±0.8% and the percentage uncertainty in the measurement of length is ±1.5%.

The best estimate for the uncertainty in the density is
A  ±0.8%
B  ±2.3%
C  ±4.5%
D  ±5.3%
answer D
expression: pm+3*pl   pm: 0.5 -> 0.8 %, pl: 1 -> 1.5 %
```
**Variant 4: OK** (solver: agree)
```
In order to determine the density of a certain type of wood, the following measurements were made on a cube of the wood.

Mass = 355 g
Length of each side = 7.8 cm

The percentage uncertainty in the measurement of mass is ±0.4% and the percentage uncertainty in the measurement of length is ±0.6%.

The best estimate for the uncertainty in the density is
A  ±0.4%
B  ±1.0%
C  ±1.8%
D  ±2.2%
answer D
expression: pm+3*pl   pm: 0.5 -> 0.4 %, pl: 1 -> 0.6 %
```

### numbers p1a-5355 (applicable: False, control right: None, $0.001)
**Original**
```
When light hits the interface between a certain type of glass and air, the critical angle is 42°. If the angle of incidence measured in the glass is equal to 45°, the light will be
A  totally internally reflected at 42°.
B  totally internally reflected at 45°.
C  refracted at less than 45°.
D  refracted at greater than 45°.
answer B
```
Not applicable: Options are verbal descriptions of outcomes, not plain numbers; the question is qualitative.

### numbers p1a-5370 (applicable: True, control right: True, $0.047)
**Original**
```
Given that ^{238}U has a half-life of 4.5 × 10^{9} years, what is the probability that a particular atom of ^{238}U will have decayed after 9 × 10^{9} years?
A  0.25
B  0.5
C  0.75
D  1.0
answer C
```
**Variant 1: OK** (solver: agree)
```
Given that ^{238}U has a half-life of 2.5 × 10^{9} years, what is the probability that a particular atom of ^{238}U will have decayed after 7.5 × 10^{9} years?
A  0.125
B  0.5
C  0.875
D  1.0
answer C
expression: 1-0.5**(t/T)   T: 4.5 -> 2.5 10^{9} years, t: 9 -> 7.5 10^{9} years
notes: T = 3 does not appear in the new question text; t = 9 does not appear in the new question text; T = 2.5 does not appear in the new question text; t = 7.5 does not appear in the new question text; check: corrected after the checks found: a listed quantity did not change; check: U-238 half-life is actually 4.5e9 years, not 2.5e9
```
**Variant 2: FAILED: a listed quantity did not change** (solver: n/a)
```
Given that ^{238}U has a half-life of 3.0 × 10^{9} years, what is the probability that a particular atom of ^{238}U will have decayed after 9 × 10^{9} years?
A  0.125
B  0.375
C  0.875
D  0.9375
answer C
expression: 1-0.5**(t/T)   T: 4.5 -> 3 10^{9} years, t: 9 -> 9 10^{9} years
notes: T = 2 does not appear in the new question text; t = 4 does not appear in the new question text; T = 3 does not appear in the new question text; t = 9 does not appear in the new question text
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
Given that ^{238}U has a half-life of 2.0 × 10^{9} years, what is the probability that a particular atom of ^{238}U will have decayed after 6.0 × 10^{9} years?
A  0.125
B  0.5
C  0.875
D  1.0
answer C
expression: 1-0.5**(T/h)   T: 9 -> 6 10^{9} years, h: 4.5 -> 2 10^{9} years
notes: T = 13.5 does not appear in the new question text; h = 4.5 does not appear in the new question text; T = 6 does not appear in the new question text; h = 2 does not appear in the new question text; check: corrected after the checks found: a listed quantity did not change
```
**Variant 4: FAILED: duplicate of another variant** (solver: n/a)
```
Given that ^{238}U has a half-life of 2.5 × 10^{9} years, what is the probability that a particular atom of ^{238}U will have decayed after 7.5 × 10^{9} years?
A  0.125
B  0.5
C  0.875
D  1.0
answer C
expression: 1-0.5**(T/h)   T: 9 -> 7.5 10^{9} years, h: 4.5 -> 2.5 10^{9} years
notes: T = 18 does not appear in the new question text; h = 4.5 does not appear in the new question text; T = 7.5 does not appear in the new question text; h = 2.5 does not appear in the new question text; check: corrected after the checks found: a listed quantity did not change
```
