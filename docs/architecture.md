# Project Architecture

## Overview

The **Point Cloud Project** is designed for experimenting with 3D point cloud processing using Python and Open3D.  
It follows a modular architecture with clear separation between:

- **Data Handling**: loading, saving, and preprocessing point clouds.
- **Processing Pipeline**: filtering, downsampling, denoising, clustering, and registration.
- **Visualization**: displaying point clouds in Open3D.
- **AI Assistance**: code generation, architecture review, and documentation.

## Folder Structure

pointcloud-project/
├── configs/
│ └── default.yaml
├── data/
│ └── raw/
│ └── bunny.ply
├── docs/
│ ├── ai_usage.md
│ ├── architecture.md
│ ├── coding_rules.md
│ ├── pipeline.md
│ ├── tasks.md
│ └── workflow.md
├── scripts/
├── src/
│ └── pointcloud_project/
│ ├── **init**.py
│ ├── cli.py
│ ├── clustering.py
│ ├── config.py
│ ├── dataset_manager.py
│ ├── datasets.py
│ ├── downloader.py
│ ├── filters.py
│ ├── io.py
│ ├── pipeline.py
│ ├── view.py
│ └── visualization.py
├── tmp/
│ ├── RAW_bunny.ply
│ ├── Downsampled.ply
│ ├── Denoised.ply
│ └── Clustered.ply
├── tools/
│ └── ai_cli.py
├── .gitignore
├── pyproject.toml
├── README.md
└── requirements.txt

## Key Components

- **Pipeline**: Central logic for preprocessing, clustering, and registering point clouds.
- **Visualization**: Open3D-based, supports Windows and cross-platform usage.
- **AI CLI**: Integrates Qwen2.5-Coder and Llama3 for automated coding, documentation, and architecture improvements.
