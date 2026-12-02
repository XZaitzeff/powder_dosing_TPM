# powder_dosing_TPM
Parameter Learning for Powder Dosing Robots. Files include trials for 5 different powders, working code for learning, and datafiles for Relevon tool.

Robotic powder dosing increases efficiency of experimental runs, ensures data provenance, and finds the feed factor and tap dose rate, parameters useful for Discrete Element Method (DEM) simulations. However, every doser is different with its own model which changes the potential noise. This project aims to find the best model for the doser, the distribution of learnable parameters like the feed factor across powders and time, how noisy are its parameters, and what powder characteristics are identifiable based on quantitative analysis.

Powders tested: NaCl, Xanthan Gum, Calcium Lactate, AlSi10Mg, Sodium Sulfate

Input data: 
 1. Auger tilt - φ
 2. Auger rotations between scale readings - R
 3. Number of taps between scale readings - t.

Data was collected through a three stage process: 
 1. bulk (high R and φ with tapping) to dose the most powder
 2. fine (low R and φ with tapping) to get near target amount
 3. tap (only tapping, no R and lowest φ) for highest fidelity dose.

Output: scale readings at set intervals – m

