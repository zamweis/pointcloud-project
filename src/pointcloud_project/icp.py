import open3d as o3d
import numpy as np

def icp_registration(source, target, max_iterations=50):
    threshold = 0.02  # stabiler fixer Wert

    reg = o3d.pipelines.registration.registration_icp(
        source,
        target,
        threshold,
        np.eye(4),
        o3d.pipelines.registration.TransformationEstimationPointToPoint(),
        o3d.pipelines.registration.ICPConvergenceCriteria(max_iteration=max_iterations)
    )

    aligned = source.transform(reg.transformation.copy())
    return reg.transformation, aligned