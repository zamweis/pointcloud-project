import open3d as o3d

mesh = o3d.data.BunnyMesh()
pcd = o3d.io.read_triangle_mesh(mesh.path).sample_points_poisson_disk(5000)

# Original anzeigen
print("Original")
o3d.visualization.draw_geometries([pcd])

# Downsampling
down = pcd.voxel_down_sample(voxel_size=0.01)

print("Downsampled")
o3d.visualization.draw_geometries([down])