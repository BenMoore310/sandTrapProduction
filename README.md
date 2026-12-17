## sandTrapProduction

 - This repository contains the OpenFOAM case files and minimal scripts for running instances of the Sand Trap design benchmark for optimisation purposes
 - This case was originally developed to test optimisation methods on an expensive, multi-objective real-world optimisation case with noisy function evaluations and infeasible areas of the design space. 


## Software Requirements
 - OpenFOAM ESI: required for running fluid dynamics simulations of the sand trap. Tested with OpenFOAM v2312, v2412, and v2506. These versions include open-source versions of cfMesh, used to generate the volumetric meshes of the sand trap.
 - Salome: required for building surface meshes of sand trap geometries. Tested with v9.13.0 for Ubuntu 24. Please note that Salome configuration can require additional user-specific steps for correct interaction with OpenFOAM and python environments.
 - Python environment for running auxilliary scripts. Tested with python3.11.


## Usage
 - /sandTrapBuilder contains an example run directory for the sand trap design, with an auxilliary python script for calculating final efficiency. With correct pathing and configuration, the allrun file will carry out one sand trap simulation: geometry creation --> meshing --> OpenFOAM simulation --> post-processing. An example geometry file, fullGeo.fms, is provided.
 - /flowRateDirectories contains initial conditions for running the sand trap under different flow conditions.
 - /cuttingFiles contains .step files to be used in the geometry creation process to shape the sand trap correctly, and identify the inlet and outlet locations.
 - sandTrapCatmull.py contains auxilliary functions for generating new splines for the sand trap tank bottom, which are saved as 'spline.txt'. An example 'spline.txt' is provided. Changing the number of Catmull-Clark controll points supplied to sandTrapCatmull.py changes the complexity of the created design. 
