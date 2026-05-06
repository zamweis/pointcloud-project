# Pointcloud Project

A modular **3D point cloud processing pipeline** built with Python and Open3D.

The project focuses on experimenting with:
- Point cloud preprocessing
- Clustering
- Visualization
- Dataset workflows

Runs fully **native on Windows (no WSL required)**.

---

## 🎯 Goals

- Load and visualize point clouds
- Apply preprocessing (downsampling, denoising)
- Cluster points (e.g. DBSCAN)
- Inspect intermediate pipeline steps
- Simple CLI-based experimentation

---

## 🧱 Project Structure
pointcloud-project/
│
├── src/
│ └── pointcloud_project/
│ ├── cli.py # entry point
│ ├── pipeline.py # processing pipeline
│ ├── config.py # YAML config loader
│ ├── io.py # file I/O
│ ├── filters.py # preprocessing
│ ├── clustering.py # clustering logic
│ ├── visualization.py # Open3D visualization
│ └── downloader.py # dataset handling
│
├── configs/
│ └── default.yaml
│
├── data/
├── tmp/ # intermediate results
├── notebooks/
├── pyproject.toml
└── README.md


---

## ⚙️ Setup

### 1. Create environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows

2. Install project
pip install -e .

If dependencies are missing:

pip install open3d numpy pyyaml
```

▶️ Run
CLI execution
python -m pointcloud_project.cli --config configs/default.yaml

or (if installed properly):

pointcloud --config configs/default.yaml
⚙️ Configuration

Example configs/default.yaml:

dataset: bunny

preprocessing:
  downsample: 0.05
  denoise: true

clustering:
  method: dbscan
  eps: 0.02
  min_points: 10
🧠 Pipeline
Load dataset
Preprocess:
Downsampling
Denoising
Build spatial structure
Cluster points
Color clusters
Visualize with Open3D
🖥 Visualization
Uses Open3D native viewer
Runs directly on Windows
Interactive 3D navigation
No external viewer scripts required
📂 Output

All intermediate results are saved in:

tmp/

Each pipeline stage writes a .ply file for debugging and inspection.

🧪 Development

Run directly:

python -m pointcloud_project.cli

Editable install:

pip install -e .
🧩 Dependencies
Python ≥ 3.10
open3d
numpy
pyyaml
⚠️ Notes
Designed for Windows native execution
WSL is not supported anymore
Open3D runs directly via Python API
🚧 Planned Features
 ICP registration
 Photogrammetry pipeline (COLMAP integration)
 Better dataset manager
 GUI for pipeline inspection
 Benchmarking / experiment tracking
💡 Legacy (old version)

Previously the project used:

python scripts/view_pointcloud.py

This has been replaced by a full CLI + pipeline architecture.
