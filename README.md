# ComfyUI-MotionReFit-Deps

A **no-op** ComfyUI pack that registers no nodes. It exists only to carry the
`requirements.txt` for **ComfyUI-MotionReFit** so ComfyUI Manager will pip-install
those deps when added via **Install via Git URL**.

## Why this exists

A node pack uploaded/placed manually under `custom_nodes/` does **not** get its
`requirements.txt` auto-installed — only Manager-driven Git installs do. So the
real pack import-fails on missing deps. Installing this Deps repo via Git URL runs
the pip step; then the real `ComfyUI-MotionReFit` pack loads.

## Use

In ComfyUI Manager → *Install via Git URL* → paste this repo's URL → restart.
Keep `requirements.txt` byte-for-byte in sync with the real pack's.
