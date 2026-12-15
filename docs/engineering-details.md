# Engineering details

Supporting data for the [main README](../README.md). Dimensions are in mm unless noted. Geometry, masses and materials were read from the final Onshape model on 15 December 2026.

## Design basis

| Parameter | Value |
|---|---|
| Bore × stroke | 88 × 82.5 |
| Crank radius / rod length | 41.25 / 145 (ratio 0.2845) |
| Piston compression height | 33 |
| Cylinder pitch | 104 |
| Main journals / crankpins | Ø56 / Ø48 |
| Crank phasing | Cylinders 1 and 4 at 0°, 2 and 3 at 180° |
| Peak cylinder pressure (assumed) | 8 MPa |
| BMEP (assumed) | 1.1 MPa at rated power, 1.2 MPa at peak torque |
| Rated / maximum speed | 6,200 / 6,500 rpm |

Two load cases size the parts, and they are checked separately because they act in opposite directions:

- **Combustion:** peak gas force Fg = p·πB²/4 = 48.66 kN, with inertia ignored
- **Overspeed:** reciprocating inertia Fi = m·r·ω²·(1 + r/l) = 19.05 kN at 6,500 rpm

The reciprocating mass is the 0.605 kg piston group plus 0.171 kg of the rod, from a two-mass rod model.

## Bill of materials

| Pkg | Component | Qty | Key geometry | Material | Unit mass (kg) |
|---|---|---:|---|---|---:|
| A | Engine block | 1 | 448 × 244 × 314.25; Ø106 barrels; 28 wide bulkheads | Aluminum 356 | 23.405 |
| A | Main bearing cap | 5 | 110 × 60 × 28; Ø60 seat; bolts at ±40 | 42CrMo4+QT | 1.014 |
| A | Main bolt | 10 | M12 × 1.75 × 120 hex flange | Class 10.9 | 0.131 |
| B | Piston | 4 | Ø87.9 × 56; 11 crown; 3.5 skirt | AA4032-T6 | 0.380 |
| B | Wrist pin | 4 | Ø25 / Ø13 × 72 | 42CrMo4+QT | 0.202 |
| B | Compression ring | 8 | Ø88 / Ø81.4 × 1.5 | 54SiCr6 | 0.010 |
| B | Retaining clip | 8 | 1.2 wire, Ø27.2 | Spring steel | 0.001 |
| C | Connecting rod | 4 | 22 × 18 I-section; 82 wide lugs | 42CrMo4+QT | 0.409 |
| C | Rod cap | 4 | 22 wide; 20 under the bore | 42CrMo4+QT | 0.272 |
| C | Small-end bush | 4 | Ø25 / Ø28 × 24 | CuZn31Si1 brass | 0.025 |
| C | Rod bearing half-shell | 8 | Ø48 / Ø51.6 × 20 | Steel-backed CuPb23Sn1.5 | 0.021 |
| C | Rod bolt | 8 | M8 × 1.25 × 25 hex flange | Class 10.9 | 0.018 |
| D | Crank end web | 2 | 22 web; Ø56 × 31.5 journal; Ø40 × 35 stub | 42CrMo4+QT | 2.946 |
| D | Crank web | 6 | 22 thick; R72 counterweight | 42CrMo4+QT | 1.990 |
| D | Main journal | 3 | Ø56 × 34 | 42CrMo4+QT | 0.657 |
| D | Crankpin | 4 | Ø48 × 26 | 42CrMo4+QT | 0.369 |
| D | Main bearing | 5 | Ø56 / Ø60 × 22, full ring | Steel-backed CuPb23Sn1.5 | 0.059 |
| D | Thrust washer | 2 | Ø60 / Ø78 × 2.9, full ring | Cu15Pb7Sn bronze | 0.050 |
| | **Assembly** | **90** | | | **57.02 total** |

## Design values used

| Material | Value | Note |
|---|---|---|
| A356-T6 | 123.75 MPa yield | 0.75 × 165 MPa casting allowance |
| 42CrMo4+QT | 650 MPa yield | 750 MPa for the thinner wrist pin. Actual yield depends on section size and heat treatment |
| AA4032-T6 | 294 MPa yield | |
| 54SiCr6 | 1,300 MPa yield | Quenched and tempered |
| Class 10.9 | 830 MPa proof | |
| CuPb23Sn1.5 tri-metal | 100 MPa bearing capacity | Low end of a 100–120 MPa range |
| CuZn31Si1 | 150 MPa bearing capacity | Oscillating motion |

Shear yield is taken as 0.577 × tensile yield.

## Team analyses

Safety factors compare yield to nominal stress. Bearing ratios compare rated capacity to projected-area pressure and are not yield safety factors.

| Package | Check | Method | Stress or load | SF or ratio |
|---|---|---|---:|---:|
| A (Napoles) | Cylinder wall | Thick-walled cylinder | 43.5 MPa | 2.85 |
| A (Napoles) | Main cap bending | Simply supported beam | 231.7 MPa | 2.81 |
| A (Napoles) | Main-joint separation | Preloaded joint | n/a | 2.42 |
| A (Napoles) | Aluminum thread stripping | Thread shear area | 35.2 MPa | 2.03 |
| B (Derivet) | Piston crown | Simply supported circular plate | 135.1 MPa | 2.18 |
| B (Derivet) | Wrist pin bending | Distributed load on two bosses | 318.3 MPa | 2.36 |
| B (Derivet) | Pin-boss shear-out | Average shear | 74.9 MPa | 2.27 |
| B (Derivet) | Ring installation | Change in curvature | 583 MPa | 2.23 |
| C (Mahmud) | Shank compression | Direct stress | 227.4 MPa | 2.86 |
| C (Mahmud) | Shank buckling | Johnson column | 135.3 kN critical | 2.78 |
| C (Mahmud) | Rod cap bending | Simply supported beam | 278.6 MPa | 2.33 (2.26 recomputed) |
| C (Mahmud) | Rod-joint separation | Preloaded joint | n/a | 2.29 (2.22 recomputed) |
| C (Mahmud) | Small-end bush | Projected area, gas load only | 81.1 MPa | 1.85 ratio |
| C (Mahmud) | Rod bearing | Projected area, gas load only | 50.7 MPa | 1.97 ratio |
| D (Calderon) | Crankpin | Combined bending and torsion | 135.0 MPa | 4.82 |
| D (Calderon) | Main journal | Combined bending and torsion | 49.2 MPa | 13.2 |
| D (Calderon) | Main bearing | Projected area | 39.5 MPa | 2.53 ratio |

At 4,500 rpm, where inertia offsets part of the gas force, the bush and rod-bearing ratios rise to 2.17 and 2.43.

## Starting candidates and final values

The team started from a reference layout and changed it as the packages were checked. These are the changes recorded in the project report.

| Variable | Starting candidate | Final | Reason |
|---|---|---|---|
| Main thread engagement | 40 mm | 60 mm | Thread-strip SF 1.35 to 2.03 |
| Wrist pin OD / ID | 38 / 16 mm | 25 / 13 mm | 0.54 to 0.20 kg |
| Piston crown | 14 mm | 11 mm | Lower mass |
| Compression height | 40 mm | 33 mm | Lower deck |
| Ring radial width | 3.5 mm | 3.3 mm | Installation SF 1.98 to 2.23 |
| Rod length | 142 mm | 145 mm | Smaller rod angle |
| Rod shank | 26 × 24 mm | 22 × 18 mm | Lower mass |
| Crankpin | Ø60 mm | Ø48 mm | Smaller big end |
| Rod lug width | 108 mm | 82 mm | Passes through the 88 mm bore |
| Rod bolts | M12 | M8 | Narrower lugs |

The wall-thickness and cap-material comparisons in the README are calculations, not separate CAD versions.

## Assembly verification

<img src="../images/assembly-deck-side.png" width="45%">

The block is fixed. The crank is one rigid group on a revolute mate. Each cylinder has three more mates: rod to crankpin, piston to rod, and piston to bore.

Distance from the crank axis to the wrist pin, against y = r·cosθ + √(l² − r²·sin²θ):

| Crank angle | Cylinders 1 and 4 | Cylinders 2 and 3 | Unintended overlaps |
|---|---:|---:|---|
| 0° | 186.25 | 103.75 | None |
| 90° | 139.01 | 139.01 | None |
| 180° | 103.75 | 186.25 | None |
| 270° | 139.01 | 139.01 | None |

The solved CAD positions match the equation at all four angles. A later reading with the crank left at 65.8° also matches (156.92 and 123.14 mm); interference was not run there. Overlaps under 1 mm³ were ignored.

## Differences from the submitted report

| Item | Submitted | Recomputed | Cause |
|---|---|---|---|
| Rod-cap load | 24,764 N | 25,558 N | The report used the rotating mass of an earlier rod |
| Rod-cap bending | 278.6 MPa, SF 2.33 | 287.5 MPa, SF 2.26 | Follows from the load |
| Rod-joint separation | 2.29 | 2.22 | Follows from the load |
| Pin-boss shear-out SF | 2.27 | 2.26 | Rounding |

No pass or fail result changes.

## Comparison with production engines

| | This design (calculated) | 2024 Nissan Sentra | 2022 Mazda3 2.0 |
|---|---|---|---|
| Engine | 2.0 L I4 | 2.0 L I4 | 2.0 L I4 |
| Power | 153 hp | 149 hp | 155 hp |
| Torque | 141 lb-ft | 146 lb-ft | 150 lb-ft |

This is a check that the targets are realistic, not a performance claim. The production figures are rated outputs. Ours depend on the BMEP we assumed.

## Not evaluated

- Fatigue, fillet stress concentration, thermal load and vibration
- Bearing oil film, wrist-pin ovalization, ring tension in the bore
- Thrust-washer and retaining-clip loads
- Manufacturing tolerances
- Cylinder head, valvetrain, cooling, lubrication, intake, exhaust and fuel systems (outside the project scope)

## References

1. J. B. Heywood, *Internal Combustion Engine Fundamentals*, McGraw-Hill.
2. R. G. Budynas and J. K. Nisbett, *Shigley's Mechanical Engineering Design*, McGraw-Hill.
3. W. C. Young and R. G. Budynas, *Roark's Formulas for Stress and Strain*, McGraw-Hill.
4. FED-STD-H28/2, ISO 965-1, ISO 965-3 and ISO 898-1 for thread geometry and fastener properties.
5. Saarstahl, [42CrMo4 / 42CrMoS4 data sheet](https://en.saarstahl.com/app/uploads/2024/03/20160323013851-42CrMo4-42CrMoS4.pdf).
6. ASTM B26/B26M, aluminum-alloy sand castings.
7. Lucefin, [54SiCr6 technical card](https://www.lucefin.com/wp-content/files_mf/1.710254sicr6.pdf).
8. Wieland, [S31 (CuZn31Si1) data sheet](https://www.wieland.com/en/products/data-sheets/data-sheet-wieland-s31).
9. Nissan, [2024 Sentra press kit](https://usa.nissannews.com/en-US/releases/2024-nissan-sentra-press-kit).
10. Mazda, [2022 Mazda3 Pricing and Packaging](https://news.mazdausa.com/2021-12-2-2022-Mazda3-Pricing-and-Packaging).
