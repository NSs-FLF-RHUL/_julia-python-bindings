# Experimenting with Python Bindings for Julia Packages

<https://github.com/JuliaPy/PythonCall.jl>
<https://juliapy.github.io/PythonCall.jl/stable/juliacall/>

## Julia Package

The (local) Julia package is called `JuliaPkg`.

## Python Package

The (local) Python package is called `python_pkg`.
The intention is that this package, when installed, provides bindings / wrappers for the functions in `JuliaPkg`.

NB: `juliapkg.json` current has relative path to the source for the non-registered package.
Not sure how this will operate through `pip install`, so would need to register the Julia package first if wanting to allow a `pip install` from PyPI.
However, a clone installation should work with the current installation, if my intuitions are correct:

```bash
pip install -e .
```

**should** install `python_pkg`, and also install an appropriate version of Julia with `JuliaPkg` also installed.
Doing

```python
from juliacall import Main as jl

jl.seval("using JuliaPkg")
jl.JuliaPkg.greet()
```

would be the litmus test.
