# from python_pkg import _JULIA

import juliacall

jl = juliacall.newmodule("math")
jl.seval("using JuliaPkg")
module = jl.JuliaPkg


def double(a):
    """"""
    return module.double(a)


def triple(a):
    return module.triple(a)
