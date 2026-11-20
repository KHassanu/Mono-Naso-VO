import os

# Enables rendering without opening an interactive window.
os.environ.setdefault("PYVISTA_OFF_SCREEN", "true")

import argparse
from pathlib import Path

import numpy as np
import pyvista as pv


def find_mesh_colors(mesh):
    """
    Find an RGB or RGBA color array in the PLY file.

    Returns
    -------
    tuple or None
        (array_name, "point" or "cell")
    """
    preferred_names = {
        "rgb",
        "rgba",
        "color",
        "colors",
        "vertex_color",
        "vertex_colors",
    }

    for data, location in (
        (mesh.point_data, "point"),
        (mesh.cell_data, "cell"),
    ):
        # First look for arrays with familiar color names.
        for name in data.keys():
            array = np.asarray(data[name])

            if (
                name.lower() in preferred_names
                and array.ndim == 2
                and array.shape[1] in (3, 4)
            ):
                return name, location

        # Otherwise use any three- or four-channel array.
        for name in data.keys():
            array = np.asarray(data[name])

            if array.ndim == 2 and array.shape[1] in (3, 4):
                return name, location

        # Some PLY files store red, green and blue separately.
        names = {name.lower(): name for name in data.keys()}

        if all(channel in names for channel in ("red", "green", "blue")):
            rgb = np.column_stack(
                [
                    data[names["red"]],
                    data[names["green"]],
                    data[names["blue"]],
                ]
            )

            # Convert normalized floating-point colors to uint8 if necessary.
            if np.issubdtype(rgb.dtype, np.floating) and rgb.max() <= 1.0:
                rgb = rgb * 255.0

            rgb = np.clip(rgb, 0, 255).astype(np.uint8)
            data["_PLY_RGB"] = rgb

            return "_PLY_RGB", location

    return None


def ply_to_gif(
    ply_path,
    output_path=None,
    n_frames=72,
    fps=12,
    width=800,
    height=800,
    elevation=10.0,
    roll=0.0,
    zoom=1.15,
    background="#111827",
    background_top="#374151",
):
    """
    Render a PLY mesh as a rotating 360-degree GIF.
    """
    ply_path = Path(ply_path)

    if not ply_path.exists():
        raise FileNotFoundError(f"PLY file not found: {ply_path}")

    if output_path is None:
        output_path = ply_path.with_name(
            f"{ply_path.stem}_turntable.gif"
        )
    else:
        output_path = Path(output_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    mesh = pv.read(str(ply_path))

    if mesh.n_points == 0:
        raise ValueError(f"The PLY file contains no vertices: {ply_path}")

    # Work on a copy so the original coordinates are unchanged.
    mesh = mesh.copy()

    # Move the centre of the reconstruction to the rotation centre.
    centre = np.asarray(mesh.center)
    mesh.translate(-centre, inplace=True)

    plotter = pv.Plotter(
        off_screen=True,
        window_size=(width, height),
    )

    plotter.set_background(
        background,
        top=background_top,
    )

    color_information = find_mesh_colors(mesh)

    if color_information is not None:
        color_name, color_location = color_information

        plotter.add_mesh(
            mesh,
            scalars=color_name,
            rgb=True,
            preference=color_location,
            smooth_shading=True,
            show_edges=False,
            culling=False,
            ambient=0.35,
            diffuse=0.75,
            specular=0.15,
            specular_power=15,
        )
    else:
        # Used if the PLY file does not contain vertex or face colors.
        plotter.add_mesh(
            mesh,
            color="#d5a0cc",
            smooth_shading=True,
            show_edges=False,
            culling=False,
            ambient=0.35,
            diffuse=0.75,
            specular=0.15,
            specular_power=15,
        )

    # Set the initial camera position.
    plotter.view_isometric()
    plotter.reset_camera()

    plotter.camera.elevation = elevation
    plotter.camera.roll = roll
    plotter.camera.zoom(zoom)

    # Prepare the GIF writer.
    plotter.open_gif(
        str(output_path),
        fps=fps,
    )

    rotation_per_frame = 360.0 / n_frames

    for _ in range(n_frames):
        plotter.write_frame()
        plotter.camera.azimuth += rotation_per_frame

    plotter.close()

    print(f"GIF saved to: {output_path}")


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Create a rotating GIF from a PLY mesh."
    )

    parser.add_argument(
        "input",
        type=str,
        help="Path to the input PLY file.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=str,
        default=None,
        help="Output GIF path. Default: <mesh>_turntable.gif",
    )
    parser.add_argument(
        "--frames",
        type=int,
        default=72,
        help="Number of GIF frames.",
    )
    parser.add_argument(
        "--fps",
        type=int,
        default=12,
        help="GIF playback frame rate.",
    )
    parser.add_argument(
        "--width",
        type=int,
        default=800,
        help="Output width in pixels.",
    )
    parser.add_argument(
        "--height",
        type=int,
        default=800,
        help="Output height in pixels.",
    )
    parser.add_argument(
        "--elevation",
        type=float,
        default=10.0,
        help="Initial vertical camera angle in degrees.",
    )
    parser.add_argument(
        "--roll",
        type=float,
        default=0.0,
        help="Camera roll in degrees.",
    )
    parser.add_argument(
        "--zoom",
        type=float,
        default=1.15,
        help="Camera zoom factor.",
    )

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_arguments()

    ply_to_gif(
        ply_path=args.input,
        output_path=args.output,
        n_frames=args.frames,
        fps=args.fps,
        width=args.width,
        height=args.height,
        elevation=args.elevation,
        roll=args.roll,
        zoom=args.zoom,
    )