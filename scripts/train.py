#!/usr/bin/env python3
"""Compatibility entrypoint; implementation is owned by hermes-training."""
from hermes_pipeline.train import *  # noqa: F401,F403
from hermes_pipeline.train import main

if __name__ == "__main__":
    raise SystemExit(main())
