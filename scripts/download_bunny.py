import open3d as o3d

mesh = o3d.data.BunnyMesh()
pcd = o3d.io.read_triangle_mesh(mesh.path).sample_points_poisson_disk(5000)

o3d.io.write_point_cloud("data/raw/bunny.ply", pcd)