def downsample(pcd, voxel_size=0.01):
    return pcd.voxel_down_sample(voxel_size)


def denoise(pcd, nb_neighbors=20, std_ratio=2.0):
    cl, ind = pcd.remove_statistical_outlier(nb_neighbors, std_ratio)
    return pcd.select_by_index(ind)