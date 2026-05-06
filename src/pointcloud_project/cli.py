import argparse
from pointcloud_project.config import load_config
from pointcloud_project.pipeline import run_from_config


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/default.yaml")
    args = parser.parse_args()

    cfg = load_config(args.config)
    run_from_config(cfg)


if __name__ == "__main__":
    main()