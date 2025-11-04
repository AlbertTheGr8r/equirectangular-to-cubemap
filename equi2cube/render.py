import math
from PIL import Image
from .utils import mod
from .resample import (
    copy_pixel_nearest,
    copy_pixel_bilinear,
    copy_pixel_bicubic,
    copy_pixel_lanczos,
)
from .orientation import orientations

def render_face(read_img, face, rotation=0, interpolation='nearest', max_width=None):
    width, height = read_img.size
    face_width = min(max_width or width // 4, width // 4)
    face_height = face_width

    orientation = orientations(face)
    write_img = Image.new('RGB', (face_width, face_height))
    copy_func = {
        'nearest': copy_pixel_nearest,
        'linear': copy_pixel_bilinear,
        'cubic': copy_pixel_bicubic,
        'lanczos': copy_pixel_lanczos
    }.get(interpolation, copy_pixel_nearest)(read_img, write_img)

    for x in range(face_width):
        for y in range(face_height):
            cube = {}
            orientation(cube, (2 * (x + 0.5) / face_width - 1),
                        (2 * (y + 0.5) / face_height - 1))
            r = math.sqrt(cube['x']**2 + cube['y']**2 + cube['z']**2)
            lon = mod(math.atan2(cube['y'], cube['x']) + rotation, 2 * math.pi)
            lat = math.acos(cube['z'] / r)
            copy_func(width * lon / math.pi / 2 - 0.5,
                      height * lat / math.pi - 0.5,
                      (x, y))

    return write_img
