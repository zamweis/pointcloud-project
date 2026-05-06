# Pointcloud Project

A modular **3D point cloud processing pipeline** built with Python and
Open3D.

The project focuses on experimenting with: - Point cloud preprocessing -
Clustering - Visualization - Dataset workflows

Runs fully **native on Windows (no WSL required)**.

------------------------------------------------------------------------

## 🎯 Goals

-   Load and visualize point clouds
-   Apply preprocessing (downsampling, denoising)
-   Cluster points (e.g. DBSCAN)
-   Inspect intermediate pipeline steps
-   Simple CLI-based experimentation

------------------------------------------------------------------------

## 🧱 Project Structure

    pointcloud-project/
    │
    ├── src/
    │   └── pointcloud_project/
    │       ├── cli.py
    │       ├── pipeline.py
    │       ├── config.py
    │       ├── io.py
    │       ├── filters.py
    │       ├── clustering.py
    │       ├── visualization.py
    │       └── downloader.py
    │
    ├── configs/
    │   └── default.yaml
    │
    ├── data/
    ├── tmp/
    ├── notebooks/
    ├── pyproject.toml
    └── README.md

------------------------------------------------------------------------

## ⚙️ Setup

### 1. Create environment

``` bash
python -m venv venv
venv\Scripts\activate
```

------------------------------------------------------------------------

### 2. Install project

``` bash
pip install -e .
```

If dependencies are missing:

``` bash
pip install open3d numpy pyyaml
```

------------------------------------------------------------------------

## ▶️ Run

### CLI execution

``` bash
python -m pointcloud_project.cli --config configs/default.yaml
```

or (if installed properly):

``` bash
pointcloud --config configs/default.yaml
```

------------------------------------------------------------------------

## ⚙️ Configuration

Example `configs/default.yaml`:

``` yaml
dataset: bunny

preprocessing:
  downsample: 0.05
  denoise: true

clustering:
  method: dbscan
  eps: 0.02
  min_points: 10
```

------------------------------------------------------------------------

## 🧠 Pipeline

1.  Load dataset
2.  Preprocess:
    -   Downsampling
    -   Denoising
3.  Build spatial structure
4.  Cluster points
5.  Color clusters
6.  Visualize with Open3D

------------------------------------------------------------------------

## 🖥 Visualization

-   Uses Open3D native viewer
-   Runs directly on Windows
-   Interactive 3D navigation
-   No external viewer scripts required

------------------------------------------------------------------------

## 📂 Output

All intermediate results are saved in:

    tmp/

Each pipeline stage writes a `.ply` file for debugging and inspection.

------------------------------------------------------------------------

## 🧪 Development

Run directly:

``` bash
python -m pointcloud_project.cli
```

Editable install:

``` bash
pip install -e .
```

------------------------------------------------------------------------

## 🧩 Dependencies

-   Python ≥ 3.10
-   open3d
-   numpy
-   pyyaml

------------------------------------------------------------------------

## ⚠️ Notes

-   Designed for Windows native execution
-   WSL is not supported anymore
-   Open3D runs directly via Python API

------------------------------------------------------------------------

## 🚧 Planned Features

-   ICP registration
-   Photogrammetry pipeline (COLMAP integration)
-   Better dataset manager
-   GUI for pipeline inspection
-   Benchmarking / experiment tracking
