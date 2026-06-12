# Beam Load Calculator

A Python-based structural analysis tool for calculating and visualizing simply supported beam behavior under different loading conditions.

## Description

This project performs structural analysis of simply supported beams subjected to:
- Point loads
- Uniformly Distributed Loads (UDL)

It computes:
- Support reactions at both ends
- Shear Force Diagram (SFD)
- Bending Moment Diagram (BMD)
- Load distribution visualization

The tool is useful to understand beam behavior and internal force distribution.

## Features

- Handles multiple point loads
- Supports UDL input
- Calculates reactions at supports
- Generates:
  - Shear Force Diagram (SFD)
  - Bending Moment Diagram (BMD)
  - Load distribution plot

## Technologies Used

- Python
- Matplotlib (for plotting)
- NumPy

## Project Files

- `beam_calculator.py` → Main program
- `SFD_BMD.png` → Shear Force & Bending Moment diagram
- `Load distribution.png` → Load visualization

## How to Run

```bash
python beam_calculator.py