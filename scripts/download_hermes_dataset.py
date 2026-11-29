#!/usr/bin/env python3
"""Compatibility entrypoint; implementation is owned by hermes-training."""
from hermes_pipeline.download_hermes_dataset import *  # noqa: F401,F403
from hermes_pipeline.download_hermes_dataset import main as _main
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = REPO_DIR / "data/raw"

def main():
    return _main(repo_dir=REPO_DIR)


if __name__ == "__main__":
    main()
