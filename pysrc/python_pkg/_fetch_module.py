import juliacall

jl = juliacall.newmodule("loader")


def fetch_module(name: str):
    jl.seval(f"using {name}")
    return getattr(jl, name)
