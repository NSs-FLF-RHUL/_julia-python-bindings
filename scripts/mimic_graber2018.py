"""Very basic script that attempts to mimic https://github.com/NSs-FLF-RHUL/QSpin/blob/main/scripts/glitch_raiser_solid_graber2018.jl, only from Python.

Designed to run in an environment in which the ``python_pkg`` has been installed. This should, in turn,
mean that Julia has been installed and QSpin is available, along with it's dependencies.
"""

import numpy as np
import matplotlib.pyplot as plt

import juliacall

from python_pkg import QSpin

STATIC_TYPING_ISSUES_SOLVED = False

Mtx = np.array([[-2, 1], [1, -2]], dtype=float)
psi_0 = np.array([0.1, 0.2]).reshape((2, 1))
dt = 1.0e-3
Dt = 1.0e-1
t_end = 1.0

if STATIC_TYPING_ISSUES_SOLVED:
    # IDEALLY we would pass the EoM as a Python function, and the Mtx and psi_0
    # as numpy arrays, directly to Julia.
    # But current static typing within QSpin for these arguments to evolve_rk4 is incompatible.
    # https://discourse.julialang.org/t/juliacall-pass-numpy-array-to-julia-function-as-vector-float64/87728/5
    # NOTE: Would need to relax the type specification to allow for `Py` objects,
    # which are generic Python objects. Since EoM needs to be passed as a callable function but will be
    # converted to Py type on handover to Julia.
    def eom(psi: np.ndarray, time: float) -> np.ndarray:
        """
        Setting the equation of motion for the target problem

            :param ψ: variable/vector/array associated with the problem.
            "param time: the time of the problem
        """
        return Mtx * psi
else:
    Mtx = juliacall.convert(QSpin.Array[QSpin.Float64], Mtx)
    psi_0 = juliacall.convert(QSpin.Array[QSpin.Float64], psi_0)
    # This is also not ideal, since we can't pass Mtx into the julia interpreter,
    # and have had to define it directly...
    eom = QSpin.seval("(psi,t)-> [-2 1; 1 -2]*psi")

# Relevant discussion regarding typing here, since we want to call from Python.
# We should use more abstract typehints in the base QSpin package to ensure compatibility.
ut, t = QSpin.OdeSolve.evolve_rk4(psi_0, dt, Dt, t_end, eom)
ut = np.squeeze(ut)
t = np.squeeze(t)

fig, ax = plt.subplots(nrows=1, ncols=1)

ax.plot(t, ut[0, :])
ax.plot(t, ut[1, :])
ax.set_xlabel(r"Time (A.U.)")
ax.set_ylabel(r"Rotating Frequency (A.U.)")
ax.set_title(r"Solving a set of coupled ODEs")

fig.tight_layout()
fig.savefig("../outputs/output-plot.png")
