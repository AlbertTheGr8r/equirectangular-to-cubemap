def orientations(face):
    return {
        'pz': lambda out, x, y: out.update(x=-1, y=-x, z=-y),
        'nz': lambda out, x, y: out.update(x=1, y=x, z=-y),
        'px': lambda out, x, y: out.update(x=x, y=-1, z=-y),
        'nx': lambda out, x, y: out.update(x=-x, y=1, z=-y),
        'py': lambda out, x, y: out.update(x=-y, y=-x, z=1),
        'ny': lambda out, x, y: out.update(x=y, y=-x, z=-1)
    }[face]
