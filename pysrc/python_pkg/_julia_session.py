_JULIA_PKGS = ("JuliaPkg",)


def spin_up(load_pkgs: tuple[str] = _JULIA_PKGS):
    from juliacall import Main as jl

    for pkg in load_pkgs:
        jl.seval(f"using {pkg}")

    return jl
