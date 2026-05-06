import open3d as o3d
import argparse
import os


def load_pointcloud(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    return o3d.io.read_point_cloud(path)


def downsample(pcd, voxel_size=0.01):
    return pcd.voxel_down_sample(voxel_size)


def denoise(pcd, nb_neighbors=20, std_ratio=2.0):
    cl, ind = pcd.remove_statistical_outlier(nb_neighbors, std_ratio)
    return pcd.select_by_index(ind)


def show(pcd, title):
    print(title)
    print("Points:", len(pcd.points))

    vis = o3d.visualization.Visualizer()
    vis.create_window(window_name=title)

    vis.add_geometry(pcd)
    vis.run()
    vis.destroy_window()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()

    path = args.input

    pcd = load_pointcloud(path)
    show(pcd, "Original")

    pcd = downsample(pcd)
    show(pcd, "Downsampled")

    pcd = denoise(pcd)
    show(pcd, "Denoised")


if __name__ == "__main__":
    main()