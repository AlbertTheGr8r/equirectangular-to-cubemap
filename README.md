# Equirectangular to Cubemap

Convert **equirectangular (360°)** images into **cubemap faces** using Python.

This project is a faithful Python port of a JavaScript cubemap renderer, implementing multiple interpolation methods (nearest, bilinear, bicubic, and Lanczos) and an optional face-merging feature.

---

## Features

* Converts an equirectangular panorama into 6 cube faces:

  * `px`, `nx`, `py`, `ny`, `pz`, `nz`
* Supports interpolation modes:

  * **nearest**, **linear**, **cubic**, **lanczos**
* CLI-based with configurable folders
* Optional `--merge` flag to combine faces into a single grid image
* Follows clean modular package structure

---

## Requirements

### Python

* Python 3.9+
* [Pillow](https://pillow.readthedocs.io/en/stable/)

Install dependencies:

```bash
uv sync
```

---

## Usage

### 1️. Place input images

Put your equirectangular `.jpg` or `.png` images into the `input/` folder.
Each image should be in a standard 2:1 equirectangular format (e.g., 4000×2000).

### 2️. Run the script

#### Basic conversion

```bash
uv run main.py
```

* Reads all `.jpg` / `.png` images from `input/`
* Outputs six cubemap face images per input file into `output/`

Example output filenames:

```
output/
├─ panorama_px.png
├─ panorama_nx.png
├─ panorama_py.png
├─ panorama_ny.png
├─ panorama_pz.png
├─ panorama_nz.png
```

#### Specify input/output folders

```bash
uv run main.py --input path/to/panoramas --output path/to/faces
```

#### Merge all cube faces into one grid

```bash
uv run main.py --merge
```

This produces one merged cubemap per image, arranged as:

```
     +----+----+
     | py |    |
+----+----+----+----+
| nx | pz | px | nz |
+----+----+----+----+
     | ny |
     +----+
```

Example output:

```
output/panorama_cubemap.png
```

---

## Interpolation Methods

| Mode      | Description                                  |
| --------- | -------------------------------------------- |
| `nearest` | Fastest; blocky edges                        |
| `linear`  | Smooth linear interpolation                  |
| `cubic`   | Smooth bicubic interpolation                 |
| `lanczos` | High-quality resampling using Lanczos kernel |

You can easily change the interpolation method in `cube/render.py` by setting:

```python
render_face(img, face, interpolation='lanczos')
```

---

## CLI Options Summary

| Option     | Default  | Description                     |
| :--------- | :------- | :------------------------------ |
| `--input`  | `input`  | Path to input folder            |
| `--output` | `output` | Path to output folder           |
| `--merge`  | `False`  | Merge cube faces into one image |

---

## Example Workflow

```bash
mkdir input output
cp my_360photo.jpg input/
uv run main.py --merge
```

Result:

```
output/my_360photo_cubemap.png
```

---

## Developer Notes

* You can extend this to multiprocessing by running each `render_face()` in a separate process for speed.
* The math and sampling logic match the original JavaScript code nearly 1:1.
* This tool is designed for readability, not raw performance — ideal for research, small pipelines, or preprocessing steps.

---

## License

MIT License.
You may freely use, modify, and distribute this code with attribution.

## Acknowledgments

This project was inspired by [jaxry/panorama-to-cubemap](https://github.com/jaxry/panorama-to-cubemap) by Jaxry, which is licensed under the GNU Lesser General Public License v3.0.  
While this implementation was written independently in Python and does not include code from the original repository, it follows similar projection concepts and workflow design.

---

_Parts of this project were developed with the assistance of AI tools (e.g., ChatGPT) for code generation, documentation, and optimization._
_All outputs were reviewed and verified by the author._
