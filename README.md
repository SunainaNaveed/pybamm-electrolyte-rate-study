# Electrolyte Limits at Higher C-rates (PyBaMM)

A small PyBaMM project that looks at how electrolyte transport properties
limit a Li-ion cell when it is discharged faster.

## Question
How much of the capacity loss at higher C-rates comes from the electrolyte
(slower ion diffusion and lower ionic conductivity)?

## What I did
- Used the DFN (Doyle-Fuller-Newman) model with the Chen2020 parameter set
- Scaled the electrolyte diffusivity and conductivity together to 100%, 50%,
  25% and 10% of the baseline values
- Simulated a full discharge from 100% SOC down to 2.5 V at 0.5C, 1C and 2C
- Recorded the discharge capacity and the lowest electrolyte concentration
  reached during discharge

![Rate study](results/rate_study.png)

## Results
With the baseline electrolyte, the discharge capacity decreased only slightly
with C-rate, from 5.07 Ah at 0.5C to 4.78 Ah at 2C. When the electrolyte
diffusivity and conductivity were reduced, the capacity stayed almost
unchanged until a certain point and then dropped sharply. At 0.5C the
capacity was nearly the same down to 0.25x baseline (5.03 Ah) and fell to
1.03 Ah at 0.1x. At 1C the sharp drop appeared earlier, at 0.25x baseline
(1.50 Ah), and at 2C it appeared already at 0.5x baseline (1.12 Ah). At 2C,
the 0.25x and 0.1x cases gave almost no capacity (0.30 and 0.19 Ah). In
every case where the capacity collapsed, the minimum electrolyte
concentration reached 0 mol/m3, so the drop is consistent with electrolyte
depletion in the cell. This means that the higher the C-rate, the better the
electrolyte transport needs to be.

The numbers are saved in results/results.csv.

## How to run
1. Install the packages: pip install -r requirements.txt
2. Run the script: python rate_study.py
3. The figure and the CSV file are saved in the results folder.

The script runs 12 simulations, so it can take a few minutes.

## Limitations
- Diffusivity and conductivity are scaled together by the same factor, so
  this study cannot say which of the two matters more
- The Chen2020 parameters come from the literature and the results are not
  compared with my own experimental data
- Isothermal conditions only (no thermal model)

## Next steps
- Scale diffusivity and conductivity separately
- Try other parameter sets and cell designs
- Compare with experimental discharge curves

## Background
I come from an experimental background in electrochemical energy storage
(supercapacitors, with CV, GCD and EIS). This is my first PyBaMM project,
made to learn battery modelling. My other repository shows my Python
analysis of supercapacitor data.

## Author
Sunaina Naveed, MS Nanoscience and Engineering