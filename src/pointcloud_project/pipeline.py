from pointcloud_project.dataset_manager import get_dataset_path
from pointcloud_project.io import load_pointcloud
from pointcloud_project.filters import downsample, denoise
from pointcloud_project.clustering import cluster
from pointcloud_project.visualization import show, colorize_clusters


def run_from_config(cfg):
    path = get_dataset_path(cfg["dataset"])
    pcd = load_pointcloud(path)

    show(pcd, f"RAW ({cfg['dataset']})")

    pcd = downsample(pcd, cfg["filters"]["voxel"])
    show(pcd, "Downsampled")

    if cfg["filters"]["denoise"]:
        pcd = denoise(pcd)
        show(pcd, "Denoised")

    labels = cluster(
        pcd,
        eps=cfg["clustering"]["eps"],
        min_points=cfg["clustering"]["min_points"]
    )

    pcd = colorize_clusters(pcd, labels)
    show(pcd, "Clustered")
'''
    if cfg["registration"]:
        source_path = get_dataset_path(cfg["source"])
        target_path = get_dataset_path(cfg["target"])
        source_pcd = pcd
        target_pcd = load_pointcloud(target_path)

        transformation, _ = icp_registration(source_pcd, target_pcd)
        pcd.transform(transformation)
        show(pcd, "Registered")
'''