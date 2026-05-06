def cluster(pcd, eps=0.02, min_points=10):
    return pcd.cluster_dbscan(eps=eps, min_points=min_points, print_progress=True)