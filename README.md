# Mono-Naso-VO
Monocular visual odometry for nasal endoscopic purposes based on the Endo-Depth-and-Motion framework from Recasens et al. and optimized using SOTA depth estimators. This repository shows the deliverables for the MSc assignment "Visual Odometry on Nasal-Endoscopic Videos from Head and Neck Oncology" at the RAM department of the University of Twente. It contains notebooks and scripts used to analyse depth estimation, tracking, reconstruction, and evaluation.

## Contents

- `notebooks/preprocessing/`: preparation of images and intrinsics
- `notebooks/depth_estimation/`: depth map preprocessing, inference and postprocessing
- `notebooks/tracking/`: trajectory analysis and postprocessing
- `notebooks/reconstruction/`: 3D rendering and postprocessing
- `notebooks/evaluation/`: depth and 3D reconstruction metrics
- `notebooks/miscellaneous/`: auxiliary functions for data transferral
- `scripts/`: supporting Py scripts

# Step-by-step guide

The depth-assisted VO framework used is Endo-Depth-and-Motion (https://github.com/UZ-SLAMLab/Endo-Depth-and-Motion). Its baseline depth estimator Endo-Depth was successively replaced with Depth-Anything-V2 (https://github.com/DepthAnything/Depth-Anything-V2) and Depth Anything 3 (https://github.com/ByteDance-Seed/Depth-Anything-3) to evaluate the performance of depth foundation models on endoscopic data and its downstream influence on visual odometry. 

- `preprocessing`: Preprocessing.ipynb lays out the steps to be followed, namely metadata extraction, sequencing and cropping. Then, intrinsics can be estimated with either OpenCV or COLMAP (https://github.com/colmap/colmap) for later use in Endo-Motion.
- `depth_estimation/Endo-Depth`: ...
- ...
- `evaluation`: The tracking was evaluated using evo (https://github.com/MichaelGrupp/evo).
- ...

## Data

The datasets used, model weights (Endo-Depth), and generated results are stored separately in a OneDrive (https://universiteittwente-my.sharepoint.com/:f:/r/personal/k_hassanu_student_utwente_nl/Documents/Visual%20odometry%20naso-endoscopy?d=w3ffaf36ad89f469691da8d7f2fc42e45&csf=1&web=1&e=HtixLE) and are not included in this repository.
