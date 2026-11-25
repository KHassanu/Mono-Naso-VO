# Mono-Naso-VO
Monocular visual odometry for nasal endoscopic purposes based on the Endo-Depth-and-Motion framework from Recasens et al. and optimized using SOTA depth estimators. This repository shows the deliverables for the MSc assignment "Visual Odometry on Nasal-Endoscopic Videos from Head and Neck Oncology" at the RAM department of the University of Twente. It contains notebooks and scripts used to analyse depth estimation, tracking, reconstruction, and evaluation.

## Contents

- `notebooks/preprocessing/`: preparation of images and intrinsics
- `notebooks/depth_estimation/`: depth map preprocessing, inference and postprocessing
- `notebooks/tracking/`: trajectory analysis and postprocessing
- `notebooks/reconstruction/`: 3D rendering and postprocessing
- `notebooks/evaluation/`: depth and rendering metrics
- `notebooks/miscellaneous/`: auxiliary functions
- `scripts/`: supporting scripts

# Step-by-step guide

The baseline depth-assisted VO framework used is Endo-Depth-and-Motion (https://github.com/UZ-SLAMLab/Endo-Depth-and-Motion). 

## Data

The SCARED and FEES datasets, model weights, and generated results are stored separately in OneDrive (add link) and are not included in this repository.
