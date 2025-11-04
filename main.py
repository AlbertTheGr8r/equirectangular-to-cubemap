import argparse
import os
from PIL import Image
from equi2cube.render import render_face

def main():
    parser = argparse.ArgumentParser(description="Cubemap renderer")
    parser.add_argument("--input", default="input", help="Input folder")
    parser.add_argument("--output", default="output", help="Output folder")
    parser.add_argument("--merge", action="store_true", help="Merge faces into one image")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    for file in os.listdir(args.input):
        if not file.lower().endswith((".jpg", ".png")):
            continue

        img = Image.open(os.path.join(args.input, file))
        faces = ['pz', 'nz', 'px', 'nx', 'py', 'ny']
        rendered = {f: render_face(img, f) for f in faces}

        if args.merge:
            w, h = rendered['pz'].size
            merged = Image.new('RGB', (w * 4, h * 3))
            positions = {
                'pz': (w, h),
                'nz': (3*w, h),
                'px': (2*w, h),
                'nx': (0, h),
                'py': (w, 0),
                'ny': (w, 2*h)
            }
            for f, pos in positions.items():
                merged.paste(rendered[f], pos)
            merged.save(os.path.join(args.output, f"{os.path.splitext(file)[0]}_cubemap.png"))
        else:
            for f, imgf in rendered.items():
                imgf.save(os.path.join(args.output, f"{os.path.splitext(file)[0]}_{f}.png"))

if __name__ == "__main__":
    main()
