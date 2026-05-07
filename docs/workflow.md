# AI-Enhanced Workflow

This document outlines the workflow for developing and running the Point Cloud Project with AI assistance.

## Step 1: Adjust Configuration

- Edit the YAML configuration file:

  ```bash
  configs/default.yaml
  ```

- Set parameters such as dataset, preprocessing options, and clustering settings.

## Step 2: Run the Pipeline

- Execute the CLI to run the pipeline:

  ```bash
  python -m pointcloud_project.cli --config configs/default.yaml
  ```

- This runs all stages: loading, downsampling, denoising, clustering, and visualization.

## Step 3: Inspect Results

- Check generated `.ply` files in the `tmp/` folder.
- Verify point cloud quality, number of points, and clustering output.

## Step 4: Visualization

- Open point clouds using Open3D:
  - Interactive navigation
  - Zoom, rotate, inspect clusters

## Step 5: Code Changes

- Modify pipeline, filters, or visualization logic as needed.
- Run unit tests in `tests/`.
- Commit changes with clear messages (see coding rules).

## Step 6: Optional AI Assistance

- Use `tools/ai_cli.py` to get AI suggestions:
  - Refactor code
  - Improve architecture
  - Update documentation

- Example:

  ```bash
  python tools/ai_cli.py --task code --file src/pointcloud_project/pipeline.py --prompt "Refactor downsampling for performance"
  python tools/ai_cli.py --task architecture --prompt "Review project structure and suggest improvements"
  python tools/ai_cli.py --task docs --file docs/workflow.md --prompt "Update workflow steps for AI-enhanced pipeline"
  ```
