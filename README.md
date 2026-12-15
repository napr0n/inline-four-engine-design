# 2.0 L Inline-Four Engine: Bottom-End Design (Onshape)

![Section through the cylinder centerline](images/assembly-section.png)

Block, crankshaft, pistons, connecting rods, bearings and fasteners for a naturally aspirated 2.0 L passenger-sedan engine, designed from a set of vehicle requirements. Four of us each owned a component package. I designed the **engine block, main bearing caps and main-bolt joint**, and coordinated the team and the final assembly.

The finished model has 90 component instances, a mass of 57.0 kg and one degree of freedom: turn the crank and all four pistons follow.

**Live CAD:** [Onshape assembly](https://cad.onshape.com/documents/a850d82d87851106c5b4daa5/w/3d9856d34cb6fa1a5d1ae3ff/e/49dd2cd10dcb44ce657944ca) · [Engine block](https://cad.onshape.com/documents/a850d82d87851106c5b4daa5/w/3d9856d34cb6fa1a5d1ae3ff/e/9a6525b0bfb74afb49b77bd6) · [Main bearing cap](https://cad.onshape.com/documents/a850d82d87851106c5b4daa5/w/3d9856d34cb6fa1a5d1ae3ff/e/e8a8e0c58e6094c5a4125df0)  
**Course:** EML4535 Mechanical Computer Aided Design, Florida International University (Dec 2026)

---

## Who did what

| Package | Designer | Scope |
|---|---|---|
| **A** | **Ronaldo Napoles (me)** | Engine block, main bearing caps, main bolts |
| B | Nicole Derivet | Piston, wrist pin, compression rings, retaining clips |
| C | Abdullah Mahmud | Connecting rod, rod cap, bush, rod bearings, rod bolts |
| D | Junior Calderon | Crankshaft, main bearings, thrust washers |

My part:

- **CAD:** the block and main bearing cap, modeled in Onshape
- **Analysis:** cylinder wall, cap bending, bolted joint and thread stripping ([13 handwritten pages](calculations/handwritten/))
- **Coordination:** shared dimensions between packages, assembly integration, and the team report and presentation

Each teammate designed and analyzed their own components. Performance figures and the assembly are team results.

## Requirements and results

| Requirement | Target | Result | Basis |
|---|---|---|---|
| Displacement | 1.95–2.05 L | 2.007 L | 88 mm bore × 82.5 mm stroke |
| Rated power | ≥ 110 kW at 6,200 rpm | 114.1 kW (153 hp) | Assumes 1.1 MPa BMEP |
| Peak torque | ≥ 190 N·m | 191.7 N·m | Assumes 1.2 MPa BMEP |
| Mean piston speed | ≤ 20 m/s at 6,500 rpm | 17.88 m/s | Calculated |
| Block length | ≤ 450 mm | 448 mm | CAD |
| Deck height | ≤ 225 mm | 219.25 mm | CAD |
| Static safety factor | ≥ 2.0 | 2.03 minimum | Nominal hand calculations |
| Reciprocating mass | Below the 1.4 kg starting assumption | 0.776 kg per cylinder | CAD masses |

Power and torque follow from the assumed BMEP. They are not test or simulation results.

## Engine block

<p>
<img src="images/block-deck-side.png" width="48%">
<img src="images/block-crankcase-side.png" width="46%">
</p>

The block had to fit four 88 mm bores and five main bearings into 450 mm. A 104 mm cylinder pitch gives a 448 × 244 × 314.25 mm envelope and 23.4 kg in A356 aluminum.

It starts as a solid envelope and is cut down in the order the features depend on each other: bores, open-deck jacket, crankcase, crank chambers, main saddles, skirt relief, cap bolt holes, then head-bolt bosses.

### Why a 9 mm cylinder wall

I treated the barrel as a thick-walled cylinder at 8 MPa peak pressure, with a 123.75 MPa design yield (75% of 165 MPa, as a casting allowance).

| Wall | Hoop stress | Safety factor | Between barrels at 104 mm pitch |
|---|---|---|---|
| 6 mm | 62.92 MPa | 1.97 | 4 mm gap, misses the target |
| 7 mm | 54.58 MPa | 2.27 | 2 mm gap |
| 8 mm | 48.33 MPa | 2.56 | Barrels just touch |
| **9 mm** | **43.48 MPa** | **2.85** | **2 mm overlap, barrels joined** |

On stress alone, 7 mm is enough. I chose 9 mm because it ties neighboring barrels together without making the block longer. The cost is extra mass and no coolant path between the bores.

## Main bearing caps

<p>
<img src="images/main-bearing-cap.png" width="44%">
<img src="calculations/handwritten/page-05.png" width="38%">
</p>

Each cap is 110 × 60 × 28 mm with 30 mm of material under the bearing seat. I modeled it as a simply supported beam across the 80 mm bolt spacing, with the full 48.66 kN gas force on one cap. That is conservative, because neighboring bearings share the load in practice.

The bending stress is 231.7 MPa. At that size the material decides the design:

| Cap material | Design yield | Safety factor |
|---|---|---|
| A356 aluminum | 123.75 MPa | 0.53 |
| Ductile iron | 310 MPa | 1.34 |
| **42CrMo4+QT steel** | **650 MPa** | **2.81** |

Aluminum or iron would need a deeper cap. Steel keeps it compact.

## Main bolts and thread engagement

<p>
<img src="images/main-joint-section.png" width="42%">
<img src="images/package-a-exploded.png" width="44%">
</p>

Two M12 × 1.75 × 120 class 10.9 flange bolts hold each cap, threaded directly into the aluminum bulkhead.

- Preload: 52.5 kN per bolt (75% of proof)
- Share of the external load carried by the bolt: C = 0.108
- Maximum bolt force: 55.1 kN
- Joint separation factor: **2.42**

The bolts are strong enough. The aluminum threads are the weak point:

| Thread engagement | Shear area | Shear stress | Safety factor |
|---|---|---|---|
| 40 mm | 1,045 mm² | 52.74 MPa | 1.35 |
| **60 mm** | **1,567 mm²** | **35.16 MPa** | **2.03** |

Going from 40 to 60 mm fixed the stripping problem without a bigger bolt or cap. At 2.03 it is the lowest structural safety factor in the engine.

## Fitting the packages together

Most of the coordination was about dimensions that cross package boundaries. Three examples:

- **Rod through the bore.** The big end has to pass through an 88 mm cylinder. The starting layout had 108 mm rod lugs. Dropping the crankpin from 60 to 48 mm and the rod bolts from M12 to M8 brought them to 82 mm.
- **Deck height.** The block height depends on three packages: 41.25 mm crank radius + 145 mm rod + 33 mm piston compression height = 219.25 mm. At top dead center the piston crown sits flush with the deck.
- **Moving mass.** A 25/13 mm wrist pin replaced the 38/16 mm starting size (0.54 to 0.20 kg). Reciprocating mass came out at 0.776 kg per cylinder, which puts the inertia force at 6,500 rpm at 19.0 kN instead of the 34.5 kN first assumed.

![Crankshaft, connecting rods and pistons](images/crank-train.png)

<p>
<img src="images/piston-group.png" width="52%">
<img src="images/rod-group.png" width="17%">
</p>

*Crank train in the assembled position, then the Package B piston group and Package C rod group exploded. Colored views are rendered from the exported assembly geometry; blue views are direct from Onshape.*

## Assembly checks

<p>
<img src="images/assembly-crankcase-side.png" width="50%">
<img src="images/assembly-exploded.png" width="27%">
</p>

| Check | Result |
|---|---|
| Instances | 90: 72 modeled parts and 18 standard bolts |
| Mass | 57.02 kg, fasteners included |
| Mates | 10 rigid groups and 13 mates, all regenerating |
| Piston travel | 82.5 mm, equal to the stroke |
| Wrist-pin position at 0°, 90°, 180°, 270° | Matches the slider-crank equation |
| Interference at the same four angles | None unintended |

We assembled the four packages in Onshape, then checked the result at four crank angles. Interference was found by intersecting every pair of solids. The only overlaps are the 18 bolts in their tapped holes, which are modeled at drill diameter. Four positions are spot checks, not a full swept-volume check.

## Reproducing the numbers

```bash
python calculations/engine_checks.py
```

This script was written after the course to recompute the hand calculations. It prints each value beside the one in the submitted report. One set differs: the report's connecting-rod cap check used an earlier rod mass. With the final CAD mass the safety factor is 2.26 instead of 2.33, still above target.

The full parts list, team analyses and references are in [docs/engineering-details.md](docs/engineering-details.md).

## Limitations and next steps

- **Nominal static stress only.** There is no fatigue, thermal, vibration or finite element analysis. The crank has no journal fillets, so its local stresses are higher than calculated.
- **Rod bearings are below a ratio of 2 at peak gas load.** The small-end bush is at 1.85 and the rod bearing at 1.97 of rated capacity. Both rise above 2 at 4,500 rpm, where inertia offsets part of the gas force.
- **The crankshaft is a CAD assembly of 15 pieces.** The main bearings and thrust washers are full rings. A real one-piece crank would need split versions.
- **The thread-strip margin is narrow** and depends on the assumed preload and casting strength. Next step: compare steel thread inserts with deeper engagement.
- **The block is not ready to cast.** It has no draft, fillets, oil galleries or coolant ports. With the barrels joined, cooling between the bores needs its own study.

## Tools

Onshape (Part Studios, Hole, Derived, Standard Content, Assemblies, mass properties) and Python for the calculation checks.
