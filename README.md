# Mono-Naso-VO
Monocular visual odometry for nasal endoscopic purposes based on the Endo-Depth-and-Motion framework from Recasens et al. and optimized using SOTA depth estimators. This repository shows the deliverables for the MSc assignment "Visual Odometry on Nasal-Endoscopic Videos from Head and Neck Oncology" at the RAM department of the University of Twente. It contains notebooks and scripts used to analyse depth estimation, tracking, reconstruction, and evaluation.

## Contents

- `notebooks/preprocessing/`: preparation of images and intrinsics
- `notebooks/depth_estimation/`: depth map preprocessing, inference and postprocessing
- `notebooks/tracking/`: trajectory analysis and postprocessing
- `notebooks/reconstruction/`: 3D rendering and postprocessing
- `notebooks/evaluation/`: depth and 3D reconstruction metrics
- `notebooks/miscellaneous/`: auxiliary functions for data transferral and frames-to-video
- `scripts/`: supporting Py scripts
- `terminal_commands/`: CLI commands for EDAM, DAV2 and evo

# Step-by-step guide

The depth-assisted VO framework used is Endo-Depth-and-Motion (https://github.com/UZ-SLAMLab/Endo-Depth-and-Motion). Its baseline depth estimator Endo-Depth was successively replaced with Depth-Anything-V2 (https://github.com/DepthAnything/Depth-Anything-V2) and Depth Anything 3 (https://github.com/ByteDance-Seed/Depth-Anything-3) to evaluate the performance of depth foundation models on endoscopic data and its downstream influence on visual odometry. Examples of specific CLI commands used are stored in 'terminal_commands.txt'. The datasets used were SCARED and a private nasal endoscopic FEES one (see OneDrive).

- `preprocessing`: Preprocessing.ipynb lays out the steps to be followed, namely metadata extraction, sequencing and cropping. Then, intrinsics can be estimated with either OpenCV or COLMAP (https://github.com/colmap/colmap) for later use in Endo-Motion.
- `depth_estimation/Endo-Depth`: Prepare the frames with EndoDepth_preprocessing.ipynb, then run EDAM’s apps/depth_estimate/__main__.py to generate one depth map per frame. To reproduce the baseline, use monocular test model 6 for SCARED and 26 for FEES.
- `depth_estimation/Depth-Anything-V2`: Run the Small (vits) model checkpoint on the same frames. Convert its positive raw disparity values to relative depth with 1 / disparity and change the datatype to .png with Depthmap_datatype_postprocessing.ipynb before exporting the maps for tracking.
- `depth_estimation/Depth-Anything-3`: Run Mono-Large with DA3-inference+postprocessing.ipynb. This model predicts relative depth directly. Also convert datatype to .png.
- `depth_estimation`: Use Depthmap_visualization_postprocessing.ipynb to inspect all generated depth maps. This inspection is important to check if the scale-invariant depth alignment produces out-of-focus or detailed depth maps.
- `tracking`: Run Endo-Motion once per depth estimator using the sequence’s color/ (original frames), depth/ and intrinsics.txt. Save each run’s .pkl file for reconstruction. Use Trajectory.ipynb to inspect the estimated camera path.
- `reconstruction`: Pass the tracking .pkl, color/ and depth/ to Endo-Fusion. It combines the keyframe depth maps at their estimated camera poses into a 3D mesh. Open the resulting .ply mesh with 3D_rendering.ipynb for a static mesh or with MeshLab to inspect it in 3D (https://github.com/cnr-isti-vclab/meshlab).
- `evaluation/SCARED`: SCARED has ground truth. Match the median predicted depth to the ground-truth median before computing errors in Depth_map_metrics.ipynb. Use evo (https://github.com/MichaelGrupp/evo) to align the trajectory to ground truth with scale correction and report absolute trajectory error and translational relative pose error as RMSE. Compare aligned meshes with 3D_reconstruction_metrics.ipynb.
- `evaluation/FEES`: FEES has no ground truth. Compare consecutive depth maps using structural similarity (SSIM) and absolute pixel differences in Depth_map_metrics.ipynb. Assess tracking using the modified Endo-Motion tracker’s mean initial photometric cost and residual maps. For reconstruction, count how many frames retain recognizable anatomical landmarks.

## Data

The datasets used, model weights (Endo-Depth), and generated results are stored separately in a OneDrive (https://universiteittwente-my.sharepoint.com/:f:/r/personal/k_hassanu_student_utwente_nl/Documents/Visual%20odometry%20naso-endoscopy?d=w3ffaf36ad89f469691da8d7f2fc42e45&csf=1&web=1&e=HtixLE) and are not included in this repository. The ppt presentations in the OneDrive serve as guides for the generated results.
