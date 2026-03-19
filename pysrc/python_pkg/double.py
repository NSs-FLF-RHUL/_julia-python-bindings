# from python_pkg import _JULIA

import juliacall

jl = juliacall.newmodule("double")
jl.seval("using JuliaPkg")
module = jl.JuliaPkg


def double(a):
    """"""
    return module.double(a)
