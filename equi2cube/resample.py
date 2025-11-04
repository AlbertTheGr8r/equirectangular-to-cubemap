import math
from .utils import clamp

def copy_pixel_nearest(read, write):
    width, height = read.size
    read_data = read.load()
    write_data = write.load()

    def fn(x_from, y_from, to_xy):
        x, y = to_xy
        nearest_x = clamp(round(x_from), 0, width - 1)
        nearest_y = clamp(round(y_from), 0, height - 1)
        write_data[x, y] = read_data[nearest_x, nearest_y]

    return fn


def copy_pixel_bilinear(read, write):
    width, height = read.size
    read_data = read.load()
    write_data = write.load()

    def fn(x_from, y_from, to_xy):
        x, y = to_xy
        xl = clamp(math.floor(x_from), 0, width - 1)
        xr = clamp(math.ceil(x_from), 0, width - 1)
        xf = x_from - xl

        yl = clamp(math.floor(y_from), 0, height - 1)
        yr = clamp(math.ceil(y_from), 0, height - 1)
        yf = y_from - yl

        def blend(a, b, f): return a * (1 - f) + b * f

        p00 = read_data[xl, yl]
        p10 = read_data[xr, yl]
        p01 = read_data[xl, yr]
        p11 = read_data[xr, yr]

        blended = tuple(
            round(blend(blend(p00[c], p10[c], xf),
                        blend(p01[c], p11[c], xf), yf))
            for c in range(3)
        )

        write_data[x, y] = blended
    return fn


def kernel_resample(read, write, filter_size, kernel):
    width, height = read.size
    read_data = read.load()
    write_data = write.load()
    two_f = 2 * filter_size
    x_max = width - 1
    y_max = height - 1

    def fn(x_from, y_from, to_xy):
        x, y = to_xy
        xl = math.floor(x_from)
        yl = math.floor(y_from)
        x_start = xl - filter_size + 1
        y_start = yl - filter_size + 1

        x_kernel = [kernel(x_from - (x_start + i)) for i in range(two_f)]
        y_kernel = [kernel(y_from - (y_start + i)) for i in range(two_f)]

        rgb = [0, 0, 0]
        for channel in range(3):
            q = 0
            for i in range(two_f):
                y_clamped = clamp(y_start + i, 0, y_max)
                p = 0
                for j in range(two_f):
                    x_clamped = clamp(x_start + j, 0, x_max)
                    p += read_data[x_clamped, y_clamped][channel] * x_kernel[j]
                q += p * y_kernel[i]
            rgb[channel] = round(q)
        write_data[x, y] = tuple(rgb)

    return fn


def copy_pixel_bicubic(read, write):
    b = -0.5
    def kernel(x):
        x = abs(x)
        x2, x3 = x*x, x*x*x
        if x <= 1:
            return (b + 2)*x3 - (b + 3)*x2 + 1
        else:
            return b*x3 - 5*b*x2 + 8*b*x - 4*b
    return kernel_resample(read, write, 2, kernel)


def copy_pixel_lanczos(read, write):
    filter_size = 5
    def kernel(x):
        if x == 0:
            return 1
        xp = math.pi * x
        return filter_size * math.sin(xp) * math.sin(xp / filter_size) / (xp * xp)
    return kernel_resample(read, write, filter_size, kernel)
