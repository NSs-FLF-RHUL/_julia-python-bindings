# Experimenting with Python Bindings for Julia Packages

:alert: This repository is a testing ground for providing a wrapper for a Julia package in Python.
It is not intended to be used for production or analysis.
The package API, configurations, and other organisational aspects may change suddenly and without warning.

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

## Inconvenient Truths

Updating `JuliaPkg` does not seem to force it to be re-compiled when re-installing `python_pkg`.
This could likely be fixed by forcing a particular version of `JuliaPkg` to be installed with `python_pkg`, but that would require the versions to be kept in sync.
Though it's not the worst option, and likely is the only one that is going to consistently work.

- Another option is to recommend updating through [`JuliaPkg`](https://github.com/JuliaPy/PyJuliaPkg), which gets bundled with `JuliaCall`.
- Any yet another option would be to implement a method in the Python package like "check julia install" which can be called in Python and then just reaches out to `JuliaCall` to perform these updates. It would only have to be done once after each `pip install`.

QSpin can be fetched from github too! Though will note that the current version in the `Project.toml` is an invalid specifier! So just left it out - can add the `"rev"` field to the `juliapkg.json` entry to specify `main` or a particular `SHA` / `tag` too.

The `juliapkg.json` file needs to be marked as package data, so it is provided at install and thus an appropriate version of Julia can be installed for it.

The `juliacall.ModuleValue` class is created at runtime... so typehinting is going to be fun...
