"""Export paired LIBERO observations for the homepage (requires h5py, pillow, imageio, imageio-ffmpeg).

Usage: python tools/export_context_videos.py KETCHUP_HDF5 DRAWER_HDF5
Only compressed media and provenance belong in Git, not the source HDF5 datasets.
"""
import argparse
import json
from pathlib import Path

import h5py
import imageio.v2 as imageio
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "static" / "videos"
SOURCE = "https://huggingface.co/datasets/yifengzhu-hf/LIBERO-datasets"
REVISION = "f13aa24a3da8c43c7225569f28c562979fa0e35a"


def export(source, task_path, count, prefix):
    records = []
    with h5py.File(source, "r") as data:
        for i in range(count):
            obs = data[f"data/demo_{i}/obs"]
            for label, key in [("top", "agentview_rgb"), ("wrist", "eye_in_hand_rgb")]:
                name = f"{prefix}-{i + 1}-{label}"
                # LIBERO's stored OpenGL observations have their vertical axis inverted.
                frames = obs[key][::2][:, ::-1, :, :].copy()
                Image.fromarray(frames[0]).save(OUT / f"{name}.jpg", quality=90)
                with imageio.get_writer(OUT / f"{name}.mp4", fps=20, codec="libx264",
                                        pixelformat="yuv420p", quality=7,
                                        ffmpeg_params=["-movflags", "+faststart"]) as writer:
                    for frame in frames:
                        writer.append_data(frame)
                records.append({"file": f"{name}.mp4", "source": f"{SOURCE}/blob/{REVISION}/{task_path}",
                                "episode": f"demo_{i}", "observation": key, "frames": len(frames),
                                "fps": 20, "source_frame_stride": 2, "vertical_flip": True})
                print(name, len(frames), flush=True)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ketchup_hdf5")
    parser.add_argument("drawer_hdf5")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    records = export(args.ketchup_hdf5,
                     "libero_object/pick_up_the_ketchup_and_place_it_in_the_basket_demo.hdf5", 5, "ketchup")
    records += export(args.drawer_hdf5,
                      "libero_goal/open_the_top_drawer_and_put_the_bowl_inside_demo.hdf5", 4, "drawer")
    (OUT / "sources.json").write_text(json.dumps({"license": "Apache-2.0", "clips": records}, indent=2) + "\n")


if __name__ == "__main__":
    main()
