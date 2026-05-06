import os
import open3d as o3d


DATA_DIR = "data/raw"


def ensure_dir():
    os.makedirs(DATA_DIR, exist_ok=True)


def download_bunny(path):
    mesh = o3d.data.BunnyMesh()
    pcd = o3d.io.read_triangle_mesh(mesh.path).sample_points_poisson_disk(5000)

    o3d.io.write_point_cloud(path, pcd)
    return path