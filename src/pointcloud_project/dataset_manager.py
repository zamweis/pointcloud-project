import os
from pointcloud_project.downloader import download_bunny, ensure_dir


def get_dataset_path(name):
    ensure_dir()

    path = f"data/raw/{name}.ply"

    if os.path.exists(path):
        return path

    print(f"[INFO] Dataset '{name}' not found. Downloading...")

    if name == "bunny":
        return download_bunny(path)

    raise ValueError(f"Unknown dataset: {name}")