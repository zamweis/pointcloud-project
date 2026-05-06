import open3d as o3d
import numpy as np
import math
import os
import subprocess


# ----------------------------
# Cluster Coloring
# ----------------------------
def plt_color(label, max_label):
    t = label / max_label if max_label > 0 else 0
    return [
        math.sin(t * 6.28) * 0.5 + 0.5,
        math.sin(t * 6.28 + 2) * 0.5 + 0.5,
        math.sin(t * 6.28 + 4) * 0.5 + 0.5,
    ]


def colorize_clusters(pcd, labels):
    max_label = max(labels)
    colors = np.zeros((len(labels), 3))

    for i, label in enumerate(labels):
        if label == -1:
            colors[i] = [0, 0, 0]
        else:
            colors[i] = plt_color(label, max_label)

    pcd.colors = o3d.utility.Vector3dVector(colors)
    return pcd


# ----------------------------
# MAIN VISUALIZER
# ----------------------------
def show(pcd, title="pointcloud", auto_open=True):
    print(title)
    print("Points:", len(pcd.points))

    # safe filename
    safe_title = title.replace(" ", "_").replace("(", "").replace(")", "")

    # project tmp folder (WSL-safe)
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    out_dir = os.path.join(project_root, "tmp")
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, f"{safe_title}.ply")

    # write file
    o3d.io.write_point_cloud(out_path, pcd)
    print(f"[INFO] Saved to: {out_path}")

    if not auto_open:
        return

    # ----------------------------
    # Windows compatibility
    # ----------------------------

    # convert WSL path → Windows path
    win_path = subprocess.check_output(["wslpath", "-w", out_path]).decode().strip()

    # find view script dynamically
    view_script = os.path.join(project_root, "src", "pointcloud_project", "view.py")
    win_view_script = subprocess.check_output(["wslpath", "-w", view_script]).decode().strip()

    print(f"[INFO] Opening in Open3D (Windows): {win_path}")

    # launch Windows Open3D via system python
    subprocess.Popen([
        "cmd.exe",
        "/c",
        "python",
        win_view_script,
        win_path
    ])