"""
ComfyUI-MotionReFit-Deps — a no-op "deps carrier" pack.

It registers ZERO nodes. Its only job is to ship a requirements.txt that ComfyUI
Manager installs when you add this repo via *Install via Git URL*. This is the
workaround for: a manual node-pack upload does NOT auto-pip its requirements, so
the real pack imports-fail until its deps are present. Point Manager at THIS repo
first (it pip-installs), then the real ComfyUI-MotionReFit pack imports cleanly.

See docs/ERROR_PATTERNS.md — "manual upload doesn't auto-pip".
"""
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
