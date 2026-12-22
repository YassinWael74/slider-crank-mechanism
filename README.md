# Slider-Crank Mechanism

**Designed on paper, solved in closed form, checked in SAM 7.0, modelled in Inventor, then laser-cut and measured.**

![Mechanism running](images/slider_crank.gif)

An in-line slider-crank with a 40 mm crank and a 120 mm rod turns full rotation into an 80 mm stroke.

**MDP214 Theory of Machines · Fall 2026 major assessment · Ain Shams University, Faculty of Engineering**

| Built model | Inventor model |
|---|---|
| ![Laser-cut model](images/built_model.jpg) | ![CAD model](images/cad_model.png) |

## Results

| | |
|---|---|
| Stroke | 80 mm, equal time each way |
| Peak slider speed | 421.9 mm/s at 73° and 287° |
| Peak acceleration | 5.33 m/s² at the outer dead centre |
| Minimum transmission angle | 70.5° (usual limit 40°) |
| SAM 7.0 against the equations | Within 0.01% over 16 steps |
| Built model against the equations | 1.13 mm RMS, 2.1 mm worst case, over 12 positions |

Speeds are for a crank turning at a constant 10 rad/s.

![Measured against predicted](images/measured_vs_predicted.png)

## Analysis

With the slider line through the crank pivot, the vector loop gives:

- Rod angle: `sin θ3 = −(R2/R3) sin θ2`
- Slider position: `R1 = R2 cos θ2 + R3 cos θ3`
- Slider velocity: `V = −ω2 R2 sin(θ2 − θ3) / cos θ3`
- Slider acceleration: `A = −[ω2² R2 cos(θ2 − θ3) + ω3² R3] / cos θ3`

![Kinematics curves](images/kinematics_curves.png)

The slider is fastest at 73°, not 90°, because the rod is short: only three times the crank. The same effect makes the acceleration at one dead centre twice that at the other.

![SAM against the equations](images/sam_vs_analytical.png)

## Why in-line

The first version had the slider path 20 mm above the crank pivot. Removing that offset gave equal strokes and raised the minimum transmission angle from 60° to 70.5°, with the same parts.

## Making it

The parts were laser-cut from 3 mm wood and joined with M3 bolts. A protractor and a scale are engraved on the model, so crank angle and slider position can be read directly.

| Frame sheet | Moving parts sheet |
|---|---|
| ![Sheet A](images/laser_sheet_A.png) | ![Sheet B](images/laser_sheet_B.png) |

## Files

| Path | Content |
|---|---|
| [analysis/slider_crank_kinematics.xlsx](analysis/slider_crank_kinematics.xlsx) | Kinematics workbook with live formulas |
| [analysis/slider_crank.py](analysis/slider_crank.py) | The same equations in Python; `--gif` redraws the animation |
| [cad/slider_crank_mechanism.dxf](cad/slider_crank_mechanism.dxf) | Mechanism drawing, 1:1 mm |
| [cad/slider_crank_mechanism_annotated.dxf](cad/slider_crank_mechanism_annotated.dxf) | Annotated sketch at 60° |

## Team

Yassin Wael Adel · Hamza Tamer Nazmy · [Adham Waleid Elgharabawy](https://github.com/Adham-Elgharabawy) · Seif Eldin Ashraf · Aly Mohamed Abdelhamid · Carlos Malak Fakhry

Section 3, Group 2. Instructor: Asst. Prof. Mohammed M. Hedaya.
