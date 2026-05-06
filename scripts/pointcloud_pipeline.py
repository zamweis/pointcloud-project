import open3d as o3d


# 1. Laden
def load_pointcloud(path):
    return o3d.io.read_point_cloud(path)


# 2. Downsampling
def downsample(pcd, voxel_size=0.01):
    return pcd.voxel_down_sample(voxel_size)


# 3. Noise Removal
def denoise(pcd, nb_neighbors=20, std_ratio=2.0):
    cl, ind = pcd.remove_statistical_outlier(nb_neighbors, std_ratio)
    return pcd.select_by_index(ind)


# 4. Visualisierung
def show(pcd, title="PointCloud"):
    print(title)
    o3d.visualization.draw_geometries([pcd])


# 5. Pipeline
def main():
    path = "data/bunny.ply"

    pcd = load_pointcloud(path)
    show(pcd, "Original")

    pcd = downsample(pcd)
    show(pcd, "Downsampled")

    pcd = denoise(pcd)
    show(pcd, "Denoised")


if __name__ == "__main__":
    main()