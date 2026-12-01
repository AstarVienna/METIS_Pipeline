"""
This file is part of the METIS Pipeline.
Copyright (C) 2025 European Southern Observatory

This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program; if not, write to the Free Software
Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA

Continuous model of the trace position across a long slit, y = f(x, s).

The traces of point sources placed along the slit (the LSS pinhole frame) are each
fitted as a 1D polynomial y = sum_i c_i x^i. This module
fits every coefficient c_i as a polynomial in the slit position s, so that

    y(x, s) = sum_i c_i(s) x^i,    c_i(s) = sum_j C[i, j] s^j,

and stores the result as a 2D `cpl.core.Polynomial` (dimension 0 = x, dimension 1 = s).
A trace can then be evaluated at any position along the slit, not only at the sources.

The approach is the one of the MICADO pipeline (`mcd_trace_get_subtrace` in
`mcd_spec_trace.c`), which interpolates the trace coefficients across the slit with a
quadratic in s, here applied to all point-source traces rather than to the three edges
of one trace. Outlying traces are removed by iterative kappa-sigma clipping on their
RMS distance from the model, so that a single badly traced source does not drag it.

Coordinates follow `pymetis.drl.trace`: x is the column (dispersion) index, y the row
(cross-dispersion) index, both 0-based pixels of the image that was traced.
"""

import math
import statistics
from dataclasses import dataclass, field

import cpl
from cpl.core import Msg
import numpy as np

from pymetis.drl.trace_model import Trace

@dataclass
class SlitModel:
    """
    Trace position across a long slit, y = f(x, s).

    Attributes
    ----------
    polynomial : cpl.core.Polynomial
        2D polynomial, dimension 0 = x (column), dimension 1 = s (slit position).
        Evaluate with `polynomial.eval_2d(x, s)`.
    degree_x, degree_s : int
        Degrees of the model in x and in s.
    column_range : tuple[int, int]
        Columns `[start, end)` covered by every trace used in the fit; the model is an
        extrapolation outside them.
    s_range : tuple[float, float]
        Smallest and largest slit position of the traces used in the fit.
    rejected : list[int]
        Indices (into the traces passed to `fit_slit_model`, after dropping `None`s) of
        the traces removed by kappa-sigma clipping.
    """

    polynomial: cpl.core.Polynomial
    degree_x: int
    degree_s: int
    column_range: tuple[int, int]
    s_range: tuple[float, float]
    n_points: int = 0
    rms: float = float("nan")
    redchisq: float = float("nan")
    rejected: list[int] = field(default_factory=list)

    def y_at(self, x: float, s: float) -> float:
        """ Cross-dispersion position of slit position `s` at column `x`. """
        value, _gradient = self.polynomial.eval_2d(float(x), float(s))
        return value

    def polynomial_at(self, s: float) -> cpl.core.Polynomial:
        """ The trace at slit position `s` as a 1D CPL polynomial in x. """
        constant = cpl.core.Polynomial(1)
        constant.set_coeff([0], float(s))
        return self.polynomial.extract(1, constant)

    def coefficients_at(self, s: float) -> list[float]:
        """ Coefficients c_i(s) of the trace at slit position `s`, low-order first. """
        poly = self.polynomial_at(s)
        return [poly.get_coeff([i]) for i in range(self.degree_x + 1)]

    def trace_at(self, s: float, half_height: float | None = None, m: int | None = None) -> Trace:
        """
        A `Trace` at slit position `s`, like `mcd_trace_get_subtrace`.

        With `half_height` (in units of s), the trace also gets `bottom` and `top` edges
        at `s - half_height` and `s + half_height`.
        """
        def polyval_order(at: float) -> np.ndarray:
            # `Trace` stores np.polyval order, highest power first
            return np.array(self.coefficients_at(at)[::-1])

        t = Trace(m=m, pos=polyval_order(s), column_range=self.column_range)
        if half_height is not None:
            t.bottom = polyval_order(s - half_height)
            t.top = polyval_order(s + half_height)
        return t


def _columns(column_range: tuple[int, int]) -> tuple[int, float, float]:
    """ Every column of `[start, end)`, as fill_polynomial() arguments
    (count, first column, increment 1). """
    start, end = column_range
    return end - start, float(start), 1.0

def _points(traces: list[Trace], polys: list[cpl.core.Polynomial],
            s: list[float]) -> tuple[list[float], list[float], list[float],
                                     list[float] | None]:
    """
    The points (x, y, s) of the kept traces, one per column of each trace's
    column range, plus their uncertainties (the trace's own fit RMS,
    `Trace.residual`) if `weighted`.
    """
    ident = cpl.core.Polynomial(1)
    ident.set_coeff([1], 1.0)
    xs, ys, ss, sig = [], [], [], []
    for (t, poly, slit_pos) in zip(traces, polys, s):
        
        n, x0, dx = _columns(t.column_range)
        xs += list(ident.fill_polynomial(n, x0, dx)) # Each column in the traces' range
        ys += list(poly.fill_polynomial(n, x0, dx)) # Evaluate trace at each column
        ss += [slit_pos] * n

    return xs, ys, ss


def _fit_2d(x: list[float], y: list[float], s: list[float],
            degree_x: int, degree_s: int) -> tuple[cpl.core.Polynomial, int, float, float]:
    """
    One 2D fit y = sum b_kj u^k s^j, u = (x - x0) / xs in -1..1, returned as
    a polynomial in raw x. Returns (polynomial, s degree used, rms, redchisq).
    The pixel coordinates are scaled between -1 and 1, which should help the fitting
    and also (I think) matches the MICADO method.
    """
    n_uniq = len({round(v, 6) for v in s})
    sdeg = min(degree_s, n_uniq - 1)
    if sdeg < degree_s:
        Msg.warning('trace', f"Slit degree {degree_s} needs at least {degree_s + 1} slit "
                            f"positions, only {n_uniq} measured: using degree {sdeg}.")
        
    if len(x) <= (degree_x + 1) * (sdeg + 1):
        raise ValueError(f"Too few points ({len(x)}) for degrees "
                         f"({degree_x}, {sdeg})")

    # Rescaling x from pixel coords to  -1 < u < 1
    x0 = 0.5 * (min(x) + max(x))
    xs = 0.5 * (max(x) - min(x))
    samppos = cpl.core.Matrix([[(v - x0) / xs for v in x], s])
    fitvals = cpl.core.Vector(y)

    # All u^k s^j with k <= degree_x, j <= sdeg
    poly_u = cpl.core.Polynomial(2)
    poly_u.fit(samppos, fitvals, True, [degree_x, sdeg])
    resid, redchisq = poly_u.fit_residual(fitvals, samppos, None)

    # compute the RMS
    resid.power(2)
    rms = math.sqrt(resid.mean())

    # Back to raw x: q(t, s) = p_u(t / xs, s), then p(x, s) = q(x - x0, s)
    model = cpl.core.Polynomial(2)
    for k in range(degree_x + 1):
        for j in range(sdeg + 1):
            model.set_coeff([k, j], poly_u.get_coeff([k, j]) / xs ** k)
    model.shift_1d(0, -x0)
    return model, sdeg, rms, redchisq


def _trace_rms(trace_poly: cpl.core.Polynomial, model: SlitModel, s: float,
               column_range: tuple[int, int]) -> float:
    """ RMS difference in pixels between one trace and the model at its slit
    position, over every column of the trace. """
    n, x0, dx = _columns(column_range)
    diff = trace_poly.fill_polynomial(n, x0, dx)
    diff.subtract(model.polynomial_at(s).fill_polynomial(n, x0, dx))
    diff.power(2)
    return math.sqrt(diff.mean())


def fit_slit_model(traces: list[Trace | None],
                   s_values: list[float],
                   degree_x: int,
                   degree_s: int) -> tuple[SlitModel, cpl.core.Vector]:
    """
    Fit y = f(x, s) to the mid-lines of point-source traces along a long slit.

    Parameters
    ----------
    traces : list[Trace | None]
        One measured trace per point source; `None` entries are skipped.
        Traces may have different degrees and column ranges.
    s_values : list[float]
        Slit position of each trace, same order as `traces`.
    degree_x, degree_s : int
        Model degrees; degree_s is capped at (number of distinct s - 1).
    kappa, max_iterations
        Per-trace clipping: a trace whose RMS distance from the model exceeds
        the median by more than kappa MAD sigmas is removed and the model
        refitted. max_iterations = 0 disables it.
    weighted : bool
        Weight each trace's points by 1 / Trace.residual (its own fit RMS)
        through fitsigm. Needs every trace to have residual > 0.

    Returns
    -------
    (model, residuals)
        The `SlitModel` and, per trace (rejected ones included), the RMS
        difference [pix] between its mid-line and the model at its s.
    """
    polys = [t.as_cpl_polynomial for t in traces]

    x, y, sv = _points(traces, polys, s_values)
    poly, sdeg, rms, redchisq = _fit_2d(x, y, sv, degree_x, degree_s)
    model = SlitModel(
        polynomial=poly,
        degree_x=degree_x,
        degree_s=sdeg,
        column_range=(min(t.column_range[0] for t in traces),
                      max(t.column_range[1] for t in traces)),
        s_range=(min(s_values), max(s_values)),
        n_points=len(x),
        rms=rms,
        redchisq=redchisq,
    )
    residuals = [_trace_rms(polys[k], model, s_values[k], traces[k].column_range)
                 for k in range(len(traces))]

    return model, cpl.core.Vector(residuals)



def slit_model_to_table(model: SlitModel) -> cpl.core.Table:
    """
    The slit model as a table: one row per coefficient, y = sum C * x^POWER_X * s^POWER_S.
    The header-free layout keeps the polynomial readable outside CPL as well.
    """
    terms = [(i, j) for i in range(model.degree_x + 1) for j in range(model.degree_s + 1)]
    table = cpl.core.Table.empty(len(terms))
    table.new_column('POWER_X', cpl.core.Type.INT)
    table.new_column('POWER_S', cpl.core.Type.INT)
    table.new_column('COEFF', cpl.core.Type.DOUBLE)
    for row, (i, j) in enumerate(terms):
        table['POWER_X', row] = i
        table['POWER_S', row] = j
        table['COEFF', row] = model.polynomial.get_coeff([i, j])
    return table