# Make alternatives, phase 2 pilot (physics-p1a, 30 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.26** (106,600 tokens in, 20,863 out, 60 calls) in 3.2 minutes.

## numbers

- Questions tried: 20; the AI judged 17 applicable (not applicable: {'Options are not computed from a single expression; the question asks which value': 1, 'Options are binary strings, not plain numeric values; the answer is a number-bas': 1, 'Options are small integer neutron counts fixed by nuclear conservation laws; cha': 1}).
- Variants written (excluding spares): 35; passed every check: **34**; solver agreed: 34; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 17 of 17.
- Cost: US$0.218 (about US$0.011 per question).
- Reasons variants failed:
  - 1 x solver: R0 = 1.2 fm is not given in the question text; it must come from the data booklet. 198 vs 199 is borde

## context

- Questions tried: 10; the AI judged 5 applicable (not applicable: {'The question tests recall of a specific physical size (helium nucleus diameter);': 1, 'The question tests factual knowledge about energy sources; changing the context ': 1, 'The question tests the field of a parallel-plate capacitor, including edge effec': 1, 'The question tests a unit for a specific quantity, surface heat capacity; changi': 1, 'The question tests specific recall of how X-rays are produced (electrons hitting': 1}).
- Variants written (excluding spares): 10; passed every check: **10**; solver agreed: 10; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 5 of 5.
- Cost: US$0.042 (about US$0.004 per question).
- Reasons variants failed:

## Every question

### numbers p1a-81 (applicable: True, control right: True, $0.014)
**Original**
```
An object of mass 5.0 kg is initially at rest. An impulse of 2.0 N s acts on the object.

What is the final kinetic energy of the object?
A  0.40 J
B  10 J
C  20 J
D  40 J
answer A
```
**Variant 1: OK** (solver: agree)
```
An object of mass 4.0 kg is initially at rest. An impulse of 6.0 N s acts on the object.

What is the final kinetic energy of the object?
A  4.5 J
B  24 J
C  72 J
D  144 J
answer A
expression: J**2/(2*m)   m: 5 -> 4 kg, J: 2 -> 6 N s
```
**Variant 2: OK** (solver: agree)
```
An object of mass 8.0 kg is initially at rest. An impulse of 12 N s acts on the object.

What is the final kinetic energy of the object?
A  9.0 J
B  48 J
C  72 J
D  144 J
answer A
expression: J**2/(2*m)   m: 5 -> 8 kg, J: 2 -> 12 N s
```

### numbers p1a-290 (applicable: True, control right: True, $0.007)
**Original**
```
Monochromatic light of wavelength λ is incident normally on a diffraction grating. The adjacent lines of the diffraction grating are separated by a distance of 2.8 λ. How many diffraction maxima are present in the transmitted light?
A  2
B  3
C  5
D  7
answer C
```
**Variant 1: OK** (solver: agree)
```
Monochromatic light of wavelength λ is incident normally on a diffraction grating. The adjacent lines of the diffraction grating are separated by a distance of 3.6 λ. How many diffraction maxima are present in the transmitted light?
A  3
B  5
C  7
D  9
answer C
expression: 2*floor(r)+1   r: 2.8 -> 3.6 λ
```
**Variant 2: OK** (solver: agree)
```
Monochromatic light of wavelength λ is incident normally on a diffraction grating. The adjacent lines of the diffraction grating are separated by a distance of 4.5 λ. How many diffraction maxima are present in the transmitted light?
A  4
B  7
C  9
D  11
answer C
expression: 2*floor(r)+1   r: 2.8 -> 4.5 λ
```

### numbers p1a-590 (applicable: True, control right: True, $0.010)
**Original**
```
An ideal gas has a volume of 15 ml, a temperature of 20 °C and a pressure of 100 kPa. The volume of the gas is reduced to 5 ml and the temperature is raised to 40 °C. What is the new pressure of the gas?
A  600 kPa
B  320 kPa
C  200 kPa
D  35 kPa
answer B
```
**Variant 1: OK** (solver: agree)
```
An ideal gas has a volume of 24 ml, a temperature of 27 °C and a pressure of 120 kPa. The volume of the gas is reduced to 8 ml and the temperature is raised to 57 °C. What is the new pressure of the gas?
A  360 kPa
B  400 kPa
C  240 kPa
D  43 kPa
answer B
expression: p1*(V1/V2)*(T2+273)/(T1+273)   V1: 15 -> 24 ml, T1: 20 -> 27 °C, p1: 100 -> 120 kPa, V2: 5 -> 8 ml, T2: 40 -> 57 °C
notes: the wording changed a lot, not just the numbers
```
**Variant 2: OK** (solver: agree)
```
An ideal gas has a volume of 18 ml, a temperature of 17 °C and a pressure of 150 kPa. The volume of the gas is reduced to 6 ml and the temperature is raised to 87 °C. What is the new pressure of the gas?
A  450 kPa
B  560 kPa
C  900 kPa
D  36 kPa
answer B
expression: p1*(V1/V2)*(T2+273)/(T1+273)   V1: 15 -> 18 ml, T1: 20 -> 17 °C, p1: 100 -> 150 kPa, V2: 5 -> 6 ml, T2: 40 -> 87 °C
notes: the wording changed a lot, not just the numbers
```

### numbers p1a-752 (applicable: True, control right: True, $0.021)
**Original**
```
An object is projected vertically upwards at time t = 0. Air resistance is negligible. The object passes the same point above its starting position at times 2s and 8s. If g = 10 m s^{-2}, what is the initial speed of the object?
A  50
B  30
C  25
D  4
answer A
```
**Variant 1: OK** (solver: agree)
```
An object is projected vertically upwards at time t = 0. Air resistance is negligible. The object passes the same point above its starting position at times 3s and 11s. If g = 10 m s^{-2}, what is the initial speed of the object?
A  70
B  40
C  35
D  3.7
answer A
expression: 10*(t1+t2)/2   t1: 2 -> 3 s, t2: 8 -> 11 s
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 2: OK** (solver: agree)
```
An object is projected vertically upwards at time t = 0. Air resistance is negligible. The object passes the same point above its starting position at times 1s and 5s. If g = 10 m s^{-2}, what is the initial speed of the object?
A  30
B  18
C  15
D  4
answer A
expression: 10*(t1+t2)/2   t1: 2 -> 1 s, t2: 8 -> 5 s
```

### numbers p1a-1074 (applicable: False, control right: None, $0.001)
**Original**
```
Two forces of magnitude 12 N and 24 N act at the same point. Which force cannot be the resultant of these forces?
A  10 N
B  16 N
C  19 N
D  36 N
answer A
```
Not applicable: Options are not computed from a single expression; the question asks which value lies outside a range, so the answer is not a single calculated number.

### numbers p1a-1208 (applicable: True, control right: True, $0.016)
**Original**
```
The diameter of a nucleus of a particular nuclide X is 12 fm. What is the nucleon number of X?
A  5
B  10
C  125
D  155
answer C
```
**Variant 1: OK** (solver: agree)
```
The diameter of a nucleus of a particular nuclide X is 10 fm. What is the nucleon number of X?
A  4
B  8
C  72
D  90
answer C
expression: (d/2/1.2)**3   d: 12 -> 10 fm
```
**Variant 2: FAILED: solver: R0 = 1.2 fm is not given in the question text; it must come from the data booklet. 198 vs 199 is borderline but C is the closest option.** (solver: problem)
```
The diameter of a nucleus of a particular nuclide X is 14 fm. What is the nucleon number of X?
A  6
B  12
C  198
D  247
answer C
expression: (d/2/1.2)**3   d: 12 -> 14 fm
```
**Variant 3: OK** (solver: agree)
```
The diameter of a nucleus of a particular nuclide X is 14.4 fm. What is the nucleon number of X?
A  6
B  12
C  216
D  246
answer C
expression: (d/(2*1.2))**3   d: 12 -> 14.4 fm
```
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree)
```
The diameter of a nucleus of a particular nuclide X is 9.6 fm. What is the nucleon number of X?
A  4
B  8
C  64
D  94
answer C
expression: (d/(2*1.2))**3   d: 12 -> 9.6 fm
```

### numbers p1a-1327 (applicable: True, control right: True, $0.015)
**Original**
```
Two forces act on an object in different directions. The magnitudes of the forces are 18 N and 27 N. The mass of the object is 9.0 kg. What is a possible value for the acceleration of the object?
A  0 m s^{-2}
B  0.5 m s^{-2}
C  2.0 m s^{-2}
D  6.0 m s^{-2}
answer C
```
**Variant 1: OK** (solver: agree)
```
Two forces act on an object in different directions. The magnitudes of the forces are 12 N and 20 N. The mass of the object is 4.0 kg. What is a possible value for the acceleration of the object?
A  0 m s^{-2}
B  1.0 m s^{-2}
C  3.0 m s^{-2}
D  10.0 m s^{-2}
answer C
expression: F1/m   F1: 18 -> 12 N, F2: 27 -> 20 N, m: 9 -> 4 kg
```
**Variant 2: OK** (solver: agree)
```
Two forces act on an object in different directions. The magnitudes of the forces are 24 N and 40 N. The mass of the object is 6.0 kg. What is a possible value for the acceleration of the object?
A  0 m s^{-2}
B  2.0 m s^{-2}
C  4.0 m s^{-2}
D  12.0 m s^{-2}
answer C
expression: F1/m   F1: 18 -> 24 N, F2: 27 -> 40 N, m: 9 -> 6 kg
```

### numbers p1a-1668 (applicable: True, control right: True, $0.008)
**Original**
```
The input power of an electric motor is 200 W. It is used to raise a mass of 10 kg at constant speed. If the efficiency of the motor is 40 %, through what height will the mass be raised in 1 second?
A  0.5 m
B  0.8 m
C  1.2 m
D  2.0 m
answer B
```
**Variant 1: OK** (solver: agree)
```
The input power of an electric motor is 300 W. It is used to raise a mass of 15 kg at constant speed. If the efficiency of the motor is 60 %, through what height will the mass be raised in 1 second?
A  0.8 m
B  1.2 m
C  1.8 m
D  2.5 m
answer B
expression: P*eff/100/(m*10)   P: 200 -> 300 W, m: 10 -> 15 kg, eff: 40 -> 60 %
```
**Variant 2: OK** (solver: agree)
```
The input power of an electric motor is 500 W. It is used to raise a mass of 20 kg at constant speed. If the efficiency of the motor is 80 %, through what height will the mass be raised in 1 second?
A  1.0 m
B  2.0 m
C  2.5 m
D  3.2 m
answer B
expression: P*eff/100/(m*10)   P: 200 -> 500 W, m: 10 -> 20 kg, eff: 40 -> 80 %
```

### numbers p1a-1967 (applicable: True, control right: True, $0.036)
**Original**
```
Light of wavelength 400 nm is incident normally on a diffraction grating. The slit separation of the diffraction grating is 1.0 μm.

What is the greatest number of maxima that can be observed ?
A  2
B  3
C  5
D  7
answer C
```
**Variant 1: OK** (solver: agree)
```
Light of wavelength 600 nm is incident normally on a diffraction grating. The slit separation of the diffraction grating is 3.3 μm.

What is the greatest number of maxima that can be observed ?
A  5
B  6
C  11
D  13
answer C
expression: 2*d*1000/lam   lam: 400 -> 600 nm, d: 1 -> 3.3 μm
notes: check: corrected after the checks found: expression: only arithmetic is allowed
```
**Variant 2: OK** (solver: agree)
```
Light of wavelength 600 nm is incident normally on a diffraction grating. The slit separation of the diffraction grating is 2.0 μm.

What is the greatest number of maxima that can be observed ?
A  3
B  5
C  7
D  9
answer C
expression: 2*((d*1000/lam-0.5) - atan(tan(pi*(d*1000/lam-0.5)))/pi)+1   lam: 400 -> 600 nm, d: 1 -> 2 μm
notes: check: corrected after the checks found: expression: only arithmetic is allowed
```

### numbers p1a-2158 (applicable: False, control right: None, $0.001)
**Original**
```
In binary, the decimal number 20 is represented as
A  11101
B  11000
C  10100
D  00010
answer C
```
Not applicable: Options are binary strings, not plain numeric values; the answer is a number-base conversion, not a physics calculation with arithmetic expression.

### numbers p1a-2408 (applicable: True, control right: True, $0.008)
**Original**
```
To retrieve information stored on a CD, light of wavelength 800 nm is used. To retrieve information stored on a DVD, light of wavelength 400 nm is used.

Which of the following gives the ratio (pit height of the CD)/(pit height of the DVD) ?
A  8
B  2
C  1
D  0.5
answer B
```
**Variant 1: OK** (solver: agree)
```
To retrieve information stored on a CD, light of wavelength 780 nm is used. To retrieve information stored on a DVD, light of wavelength 260 nm is used.

Which of the following gives the ratio (pit height of the CD)/(pit height of the DVD) ?
A  9
B  3
C  1
D  0.33
answer B
expression: l1/l2   l1: 800 -> 780 nm, l2: 400 -> 260 nm
notes: check: 260 nm is ultraviolet; real DVD lasers use about 650 nm
```
**Variant 2: OK** (solver: agree)
```
To retrieve information stored on a CD, light of wavelength 900 nm is used. To retrieve information stored on a DVD, light of wavelength 300 nm is used.

Which of the following gives the ratio (pit height of the CD)/(pit height of the DVD) ?
A  27
B  3
C  1
D  0.33
answer B
expression: l1/l2   l1: 800 -> 900 nm, l2: 400 -> 300 nm
notes: check: 900 nm and 300 nm are not real CD/DVD laser wavelengths; 300 nm is UV
```

### numbers p1a-2573 (applicable: True, control right: True, $0.022)
**Original**
```
The half-life of a radioactive isotope is 10 days. What is the percentage of the sample remaining after 25 days?
A  0%
B  18%
C  25%
D  40%
answer B
```
**Variant 1: OK** (solver: agree)
```
The half-life of a radioactive isotope is 14 days. What is the percentage of the sample remaining after 21 days?
A  0%
B  35%
C  50%
D  65%
answer B
expression: 100*0.5**(t/T)   T: 10 -> 14 days, t: 25 -> 21 days
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 2: OK** (solver: agree)
```
The half-life of a radioactive isotope is 8 days. What is the percentage of the sample remaining after 28 days?
A  0%
B  9%
C  13%
D  35%
answer B
expression: 100*0.5**(t/T)   T: 10 -> 8 days, t: 25 -> 28 days
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```

### numbers p1a-2774 (applicable: True, control right: True, $0.005)
**Original**
```
The rms voltage of a sinusoidal electricity supply is 110 V. The maximum potential difference during one cycle is
A  220 V.
B  156 V.
C  110 V.
D  55 V.
answer B
```
**Variant 1: OK** (solver: agree)
```
The rms voltage of a sinusoidal electricity supply is 230 V. The maximum potential difference during one cycle is
A  460 V.
B  325 V.
C  230 V.
D  115 V.
answer B
expression: V*sqrt(2)   V: 110 -> 230 V
```
**Variant 2: OK** (solver: agree)
```
The rms voltage of a sinusoidal electricity supply is 80 V. The maximum potential difference during one cycle is
A  160 V.
B  113 V.
C  80 V.
D  40 V.
answer B
expression: V*sqrt(2)   V: 110 -> 80 V
```

### numbers p1a-2919 (applicable: True, control right: True, $0.007)
**Original**
```
The acceleration of free fall of a mass of 2.0 kg close to the surface of Mars is 3.6 m s^{-2}. What is the gravitational field strength at the surface of Mars in N kg^{-1}?
A  1.8
B  3.6
C  7.2
D  9.8
answer B
```
**Variant 1: OK** (solver: agree)
```
The acceleration of free fall of a mass of 3.5 kg close to the surface of Mars is 3.9 m s^{-2}. What is the gravitational field strength at the surface of Mars in N kg^{-1}?
A  1.1
B  3.9
C  13.7
D  9.8
answer B
expression: a   m: 2 -> 3.5 kg, a: 3.6 -> 3.9 m s^{-2}
```
**Variant 2: OK** (solver: agree)
```
The acceleration of free fall of a mass of 5.0 kg close to the surface of Mars is 3.3 m s^{-2}. What is the gravitational field strength at the surface of Mars in N kg^{-1}?
A  0.66
B  3.3
C  16.5
D  9.8
answer B
expression: a   m: 2 -> 5 kg, a: 3.6 -> 3.3 m s^{-2}
```

### numbers p1a-3071 (applicable: True, control right: True, $0.017)
**Original**
```
The length of the side of a cube is 10.0 ±0.3 cm. What is the uncertainty in the volume of the cube?
A  ±0.027 cm^{3}
B  ±2.7 cm^{3}
C  ±9.0 cm^{3}
D  ±90 cm^{3}
answer D
```
**Variant 1: OK** (solver: agree)
```
The length of the side of a cube is 20.0 ±0.4 cm. What is the uncertainty in the volume of the cube?
A  ±0.064 cm^{3}
B  ±6.4 cm^{3}
C  ±24 cm^{3}
D  ±480 cm^{3}
answer D
expression: 3*dL*L**2   L: 10 -> 20 cm, dL: 0.3 -> 0.4 cm
notes: check: corrected after the checks found: the expression gives 480 for the new values, but the correct option shows 240
```
**Variant 2: OK** (solver: agree)
```
The length of the side of a cube is 5.0 ±0.2 cm. What is the uncertainty in the volume of the cube?
A  ±0.008 cm^{3}
B  ±0.6 cm^{3}
C  ±3.0 cm^{3}
D  ±15 cm^{3}
answer D
expression: 3*dL/L*L**3   L: 10 -> 5 cm, dL: 0.3 -> 0.2 cm
```

### numbers p1a-3498 (applicable: True, control right: True, $0.005)
**Original**
```
Which of the following is equivalent to a temperature of -100 °C?
A  -373 K
B  -173 K
C  173 K
D  373 K
answer C
```
**Variant 1: OK** (solver: agree)
```
Which of the following is equivalent to a temperature of -60 °C?
A  -333 K
B  -213 K
C  213 K
D  333 K
answer C
expression: T+273   T: -100 -> -60 °C
```
**Variant 2: OK** (solver: agree)
```
Which of the following is equivalent to a temperature of -150 °C?
A  -423 K
B  -123 K
C  123 K
D  423 K
answer C
expression: T+273   T: -100 -> -150 °C
```

### numbers p1a-3629 (applicable: False, control right: None, $0.001)
**Original**
```
When ^{235}_{92}U is bombarded by neutrons, nuclear fission can occur. In one possible fission reaction, the two nuclides ^{141}_{56}Ba and ^{92}_{36}Kr are produced. How many additional neutrons are produced?
A  3
B  2
C  1
D  0
answer B
```
Not applicable: Options are small integer neutron counts fixed by nuclear conservation laws; changing nuclides would yield a different, not purely numeric-variant, problem with limited distinct options.

### numbers p1a-3899 (applicable: True, control right: True, $0.007)
**Original**
```
An object accelerates uniformly from rest in a straight line. During the first 10 seconds it travels a total of 25 m. Its velocity at 10 s is
A  5.0 m s^{-1}.
B  2.5 m s^{-1}.
C  0.5 m s^{-1}.
D  0.0 m s^{-1}.
answer A
```
**Variant 1: OK** (solver: agree)
```
An object accelerates uniformly from rest in a straight line. During the first 8.0 seconds it travels a total of 36 m. Its velocity at 8.0 s is
A  9.0 m s^{-1}.
B  4.5 m s^{-1}.
C  0.5 m s^{-1}.
D  0.0 m s^{-1}.
answer A
expression: 2*s/t   t: 10 -> 8 s, s: 25 -> 36 m
```
**Variant 2: OK** (solver: agree)
```
An object accelerates uniformly from rest in a straight line. During the first 6.0 seconds it travels a total of 21 m. Its velocity at 6.0 s is
A  7.0 m s^{-1}.
B  3.5 m s^{-1}.
C  0.3 m s^{-1}.
D  0.0 m s^{-1}.
answer A
expression: 2*s/t   t: 10 -> 6 s, s: 25 -> 21 m
```

### numbers p1a-4357 (applicable: True, control right: True, $0.007)
**Original**
```
The radius of a loop is measured to be (10.0±0.5) cm. Which of the following is the best estimate of the uncertainty in the calculated area of the loop?
A  0.25 %
B  5 %
C  10 %
D  25 %
answer C
```
**Variant 1: OK** (solver: agree)
```
The radius of a loop is measured to be (20.0±0.8) cm. Which of the following is the best estimate of the uncertainty in the calculated area of the loop?
A  0.16 %
B  4 %
C  8 %
D  16 %
answer C
expression: 2*dr/r*100   r: 10 -> 20 cm, dr: 0.5 -> 0.8 cm
```
**Variant 2: OK** (solver: agree)
```
The radius of a loop is measured to be (8.0±0.6) cm. Which of the following is the best estimate of the uncertainty in the calculated area of the loop?
A  0.56 %
B  7.5 %
C  15 %
D  56 %
answer C
expression: 2*dr/r*100   r: 10 -> 8 cm, dr: 0.5 -> 0.6 cm
```

### numbers p1a-4881 (applicable: True, control right: True, $0.009)
**Original**
```
An ideal gas is kept in a container of fixed volume at a temperature of 30 °C and a pressure of 6.0 atm. The gas is heated at constant volume to a temperature of 330 °C. The new pressure of the gas is about
A  0.60 atm.
B  3.0 atm.
C  12 atm.
D  66 atm.
answer C
```
**Variant 1: OK** (solver: agree)
```
An ideal gas is kept in a container of fixed volume at a temperature of 20 °C and a pressure of 4.0 atm. The gas is heated at constant volume to a temperature of 440 °C. The new pressure of the gas is about
A  0.19 atm.
B  2.0 atm.
C  9.8 atm.
D  88 atm.
answer C
expression: P1*(T2+273)/(T1+273)   T1: 30 -> 20 °C, P1: 6 -> 4 atm, T2: 330 -> 440 °C
```
**Variant 2: OK** (solver: agree)
```
An ideal gas is kept in a container of fixed volume at a temperature of 50 °C and a pressure of 3.0 atm. The gas is heated at constant volume to a temperature of 250 °C. The new pressure of the gas is about
A  0.65 atm.
B  1.9 atm.
C  4.8 atm.
D  15 atm.
answer C
expression: P1*(T2+273)/(T1+273)   T1: 30 -> 50 °C, P1: 6 -> 3 atm, T2: 330 -> 250 °C
```

### context p1a-103 (applicable: True, control right: True, $0.011)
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
**Variant 1: OK** (solver: agree, Copper rod between magnet poles in a lab)
```
A straight copper rod in a laboratory demonstration carries a current and is placed at right angles to a uniform magnetic field between the poles of a large magnet.

The length of the rod in the field is 0.32 m.

When the current in the rod is increased by 5.0 A, the magnetic force on the rod increases by 4.0 mN.

What is the strength of the magnetic field?
A  2.5 mT
B  25 mT
C  40 T
D  40 kT
answer A
```
**Variant 2: OK** (solver: agree, Cable section near magnets in a model train)
```
A straight section of cable inside a model electric train track system carries current at right angles to a uniform magnetic field produced by a long row of magnets.

The length of the cable section in the field is 0.32 m.

The current in the cable is raised by 5.0 A, and the force on this section of cable increases by 4.0 mN.

What is the strength of the magnetic field?
A  2.5 mT
B  25 mT
C  40 T
D  40 kT
answer A
```

### context p1a-2158 (applicable: True, control right: True, $0.004)
**Original**
```
In binary, the decimal number 20 is represented as
A  11101
B  11000
C  10100
D  00010
answer C
```
**Variant 1: OK** (solver: agree, School locker numbering in binary)
```
A school locker system stores the number of a locker in binary. The decimal locker number 20 is stored as
A  11101
B  11000
C  10100
D  00010
answer C
```
**Variant 2: OK** (solver: agree, Basketball scoreboard binary code)
```
A digital scoreboard at a basketball game sends the score to its display as a binary code. When the team has 20 points, the code sent is
A  11101
B  11000
C  10100
D  00010
answer C
```

### context p1a-4227 (applicable: True, control right: True, $0.007)
**Original**
```
The distance between the 0°C and 100°C marks on a mercury-in-glass thermometer is 20 cm. When the thermometer bulb is placed in a mixture of ice and salt, the mercury level is 4 cm below the 0°C mark. The temperature of the mixture is
A  +20°C.
B  +5°C.
C  -5°C.
D  -20°C.
answer D
```
**Variant 1: OK** (solver: agree, Alcohol thermometer in a freezer)
```
The distance between the 0°C and 100°C marks on an alcohol-in-glass thermometer is 20 cm. The thermometer bulb is placed in a freezer compartment, and the alcohol level is 4 cm below the 0°C mark. The temperature inside the freezer is
A  +20°C.
B  +5°C.
C  -5°C.
D  -20°C.
answer D
```
**Variant 2: OK** (solver: agree, Homemade thermometer in salted snow)
```
A student marks the 0°C and 100°C points on a homemade liquid thermometer and finds they are 20 cm apart. The scale is evenly spaced. The student places the bulb in a bucket of snow mixed with road salt, and the liquid level falls to 4 cm below the 0°C mark. The temperature of the snow and salt mixture is
A  +20°C.
B  +5°C.
C  -5°C.
D  -20°C.
answer D
```

### context p1a-791 (applicable: False, control right: None, $0.001)
**Original**
```
What is the best estimate for the diameter of a helium nucleus?
A  10^{-21} m
B  10^{-18} m
C  10^{-15} m
D  10^{-10} m
answer C
```
Not applicable: The question tests recall of a specific physical size (helium nucleus diameter); changing the object would change the physics and the answer.

### context p1a-1474 (applicable: True, control right: True, $0.008)
**Original**
```
P and Q are two moons of equal densities orbiting a planet. The orbital radius of P is twice the orbital radius of Q. The volume of P is half that of Q. The force exerted by the planet on P is F. What is the force exerted by the planet on Q?
A  F
B  2F
C  4F
D  8F
answer D
```
**Variant 1: OK** (solver: agree, Asteroids orbiting a star)
```
X and Y are two asteroids of equal densities orbiting a star. The orbital radius of X is twice the orbital radius of Y. The volume of X is half that of Y. The force exerted by the star on X is F. What is the force exerted by the star on Y?
A  F
B  2F
C  4F
D  8F
answer D
notes: check: Asteroids with volumes this large relative to a star's orbit is fine; none unrealistic.
```
**Variant 2: OK** (solver: agree, Satellites of equal density orbiting a planet)
```
Two artificial satellites, M and N, are made of the same material so their densities are equal. They orbit the same Earth-like planet. The orbital radius of M is twice the orbital radius of N, and the volume of M is half the volume of N. The gravitational force exerted by the planet on M is F. What is the gravitational force exerted by the planet on N?
A  F
B  2F
C  4F
D  8F
answer D
notes: check: M being twice the orbital radius with the same-material satellite is fine; nothing unrealistic.
```

### context p1a-2294 (applicable: False, control right: None, $0.001)
**Original**
```
Which of the following energy sources results from the solar energy incident on Earth?
A  Nuclear fission
B  Wind energy
C  Nuclear fusion
D  Geothermal energy
answer B
```
Not applicable: The question tests factual knowledge about energy sources; changing the context would not preserve the physics being tested.

### context p1a-2850 (applicable: False, control right: None, $0.001)
**Original**
```
The electric field strength between two oppositely charged parallel plates
A  has the same value everywhere between the two plates.
B  decreases from the positive plate to the negative plate.
C  is larger at the edges than in the centre.
D  is smaller at the edges than in the centre.
answer D
```
Not applicable: The question tests the field of a parallel-plate capacitor, including edge effects; any new context would still be the same plates, so only a trivial rewording is possible.

### context p1a-3379 (applicable: False, control right: None, $0.001)
**Original**
```
What is the unit for surface heat capacity?
A  N m^{-2} K^{-1}
B  kg m s^{-2} K^{-1}
C  kg s^{-2} K^{-1}
D  N m^{-3} K^{-1}
answer C
```
Not applicable: The question tests a unit for a specific quantity, surface heat capacity; changing the context would not change the physics, but there is no scenario to vary.

### context p1a-3999 (applicable: False, control right: None, $0.001)
**Original**
```
X-rays can be produced by the collision of high energy electrons with
A  a metal.
B  a gas.
C  photons.
D  neutrinos.
answer A
```
Not applicable: The question tests specific recall of how X-rays are produced (electrons hitting a metal target); a different context would change the physics.

### context p1a-4542 (applicable: True, control right: True, $0.006)
**Original**
```
Monochromatic light crosses the boundary between two media. Which of the following quantities is always the same for the light in both media?
A  Amplitude
B  Frequency
C  Speed
D  Wavelength
answer B
```
**Variant 1: OK** (solver: agree, Pure sound note passing from air into water)
```
A sound wave of a single pure note travels from air into a swimming pool of water. Which of the following quantities is always the same for the wave in both media?
A  Amplitude
B  Frequency
C  Speed
D  Wavelength
answer B
```
**Variant 2: OK** (solver: agree, Water waves moving from deep to shallow water)
```
A series of water waves of one steady frequency moves from deep water onto a shallow sandbank in a bay. Which of the following quantities is always the same for the waves in the deep and shallow regions?
A  Height of the wave crests
B  Number of waves passing a fixed point each second
C  Speed of the waves
D  Distance between neighbouring crests
answer B
```
