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
# MAIN VISUALIZER (Windows ONLY)
# ----------------------------
def show(pcd, title="pointcloud", auto_open=True):
    print(title)
    print("Points:", len(pcd.points))

    safe_title = title.replace(" ", "_").replace("(", "").replace(")", "")

    # Windows temp folder (robust & simple)
    out_dir = os.path.join(os.getcwd(), "tmp")
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, f"{safe_title}.ply")

    # save file
    o3d.io.write_point_cloud(out_path, pcd)
    print(f"[INFO] Saved to: {out_path}")

    if not auto_open:
        return

    # ----------------------------
    # Öffne direkt Open3D GUI
    # ----------------------------
    try:
        # Einfach die GUI direkt starten, kein externes Script
        o3d.visualization.draw_geometries([pcd], window_name=title)
    except Exception as e:
        print(f"[ERROR] Konnte Open3D GUI nicht starten: {e}")