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

Stores the result as a 2D `cpl.core.Polynomial` (dimension 0 = x, dimension 1 = s).
A trace can then be evaluated at any position along the slit, not only at the sources.
"""

import math
from dataclasses import dataclass

import cpl
from cpl.core import Msg
import numpy as np

from pymetis.engine.core.functions.property import make_cpl_property
from pymetis.engine.dataitems import Hdu

from pymetis.drl.trace_model import Trace

# `SlitModel`properties that are not coefficients, and need to be saved so the object can be recreated
_SLIT_MODEL_KEYWORDS = {
    'degree_x':     ('ESO DRS SLITMOD DEGX',    'Degree of the slit model in x'),
    'degree_s':     ('ESO DRS SLITMOD DEGS',    'Degree of the slit model in s'),
    'column_start': ('ESO DRS SLITMOD XSTART',  'First valid column (inclusive)'),
    'column_end':   ('ESO DRS SLITMOD XEND',    'Last valid column (exclusive)'),
    's_min':        ('ESO DRS SLITMOD SMIN',    'Smallest slit position fitted'),
    's_max':        ('ESO DRS SLITMOD SMAX',    'Largest slit position fitted'),
    'n_points':     ('ESO DRS SLITMOD NPOINTS', 'Number of points in the fit'),
    'rms':          ('ESO DRS SLITMOD RMS',     '[pix] RMS of the fit'),
    'redchisq':     ('ESO DRS SLITMOD REDCHISQ', 'Reduced chi-squared of the fit'),
}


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
        Columns `[start, end)` used to evaluate a trace at a certain slit position.
        When instantiating a SlitModel via `fit_slit_model`, this is the union of all 
        traces' column ranges.
    s_range : tuple[float, float]
        Smallest and largest slit position of the traces used in the fit.
    rms : float
        RMS difference [pix] between the traces and the model at their slit positions.
    redchisq : float
        Reduced chi-squared of the fit, using the traces' own fit RMS as uncertainties.
    """

    polynomial: cpl.core.Polynomial
    degree_x: int
    degree_s: int
    column_range: tuple[int, int]
    s_range: tuple[float, float]
    n_points: int = 0
    rms: float = float("nan")
    redchisq: float = float("nan")

    def y_at(self, x: np.ndarray | float, s: float) -> np.ndarray | float:
        """
        Cross-dispersion position of slit position `s` at column(s) `x`.
        """
        coefficients = np.asarray(self.coefficients_at(s), dtype=float)   # low-order first
        y = np.polynomial.polynomial.polyval(np.asarray(x, dtype=float), coefficients)
        return float(y) if np.ndim(y) == 0 else y
    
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
    xs, ys, ss = [], [], []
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


def fit_slit_model(traces: list[Trace],
                   s_values: list[float],
                   degree_x: int,
                   degree_s: int) -> tuple[SlitModel, cpl.core.Vector]:
    """
    Fit y = f(x, s) to the mid-lines of point-source traces along a long slit.

    Parameters
    ----------
    traces : list[Trace]
        One measured trace per pinhol source; `None` entries are skipped.
        Traces may have different degrees and column ranges.
    s_values : list[float]
        Slit position of each trace, same order as `traces`.
    degree_x, degree_s : int
        Model degrees; degree_s is capped at (number of distinct s - 1).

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


def slit_model_from_table(table: cpl.core.Table,
                          column_range: tuple[int, int],
                          s_range: tuple[float, float] = (0.0, 1.0)) -> SlitModel:
    """
    Rebuild a `SlitModel` from the table `slit_model_to_table` writes.

    The table carries only the coefficients, so `column_range` (e.g. the slit trace's)
    and `s_range`.
    """
    powers_x = [int(table['POWER_X', row][0]) for row in range(len(table))]
    powers_s = [int(table['POWER_S', row][0]) for row in range(len(table))]
    polynomial = cpl.core.Polynomial(2)
    for row, (i, j) in enumerate(zip(powers_x, powers_s)):
        polynomial.set_coeff([i, j], float(table['COEFF', row][0]))
    return SlitModel(polynomial=polynomial,
                     degree_x=max(powers_x), degree_s=max(powers_s),
                     column_range=tuple(column_range), s_range=tuple(s_range))


def slit_model_to_hdu(model: SlitModel, name: str = 'SLIT_MODEL') -> Hdu:
    """
    The slit model as a table extension, from which `slit_model_from_hdu` rebuilds an
    identical `SlitModel`.

    The table has one row per coefficient, y = sum COEFF * x^POWER_X * s^POWER_S, for
    every term up to (degree_x, degree_s), zeros included, so the polynomial stays
    readable outside CPL. Everything else about the model goes in the extension header.

    `rms` and `redchisq` are left out of the header when they are NaN, because FITS
    headers cannot hold NaN; `slit_model_from_hdu` reads a missing value back as NaN.
    """
    terms = [(i, j) for i in range(model.degree_x + 1) for j in range(model.degree_s + 1)]
    table = cpl.core.Table.empty(len(terms))
    table.new_column('POWER_X', cpl.core.Type.INT)
    table.new_column('POWER_S', cpl.core.Type.INT)
    table.new_column('COEFF', cpl.core.Type.DOUBLE)
    for row, (i, j) in enumerate(terms):
        table['POWER_X', row] = i
        table['POWER_S', row] = j
        table['COEFF', row] = float(model.polynomial.get_coeff([i, j]))

    # Plain Python types: `make_cpl_property` cannot convert numpy scalars
    values = {
        'degree_x': int(model.degree_x),
        'degree_s': int(model.degree_s),
        'column_start': int(model.column_range[0]),
        'column_end': int(model.column_range[1]),
        's_min': float(model.s_range[0]),
        's_max': float(model.s_range[1]),
        'n_points': int(model.n_points),
        'rms': float(model.rms),
        'redchisq': float(model.redchisq),
    }

    header = cpl.core.PropertyList()
    for field, value in values.items():
        if isinstance(value, float) and not math.isfinite(value):
            continue
        keyword, comment = _SLIT_MODEL_KEYWORDS[field]
        prop = make_cpl_property(keyword, value)
        prop.comment = comment
        header.append(prop)

    return Hdu(header, table, name=name)


def slit_model_from_hdu(trace_input, extension: str = 'SLIT_MODEL') -> SlitModel:
    """
    Rebuild the `SlitModel` written by `slit_model_to_hdu` from a loaded input.

    Parameters
    ----------
    trace_input : SinglePipelineInput
        The input holding the trace table product, e.g. `self.inputset.trace_table`.
    extension : str
        EXTNAME of the slit model extension.

    Raises
    ------
    KeyError
        If a required keyword (anything but RMS and REDCHISQ) is missing.
    """
    # `load_data` also calls `load_structure`, which reads every extension's header
    # into `trace_input.item`, so the header is available right after it
    table = trace_input.load_data(extension=extension)
    header = trace_input.item[extension].header

    def read(field: str, default=None):
        keyword = _SLIT_MODEL_KEYWORDS[field][0]
        if keyword in header:
            return header[keyword].value
        if default is not None:
            return default
        raise KeyError(f"{extension} header has no {keyword}")

    powers_x = np.asarray(table.column_array('POWER_X')[0], dtype=int).ravel()
    powers_s = np.asarray(table.column_array('POWER_S')[0], dtype=int).ravel()
    coefficients = np.asarray(table.column_array('COEFF')[0], dtype=float).ravel()

    polynomial = cpl.core.Polynomial(2)
    for i, j, value in zip(powers_x, powers_s, coefficients):
        polynomial.set_coeff([int(i), int(j)], float(value))

    return SlitModel(
        polynomial=polynomial,
        degree_x=int(read('degree_x')),
        degree_s=int(read('degree_s')),
        column_range=(int(read('column_start')), int(read('column_end'))),
        s_range=(float(read('s_min')), float(read('s_max'))),
        n_points=int(read('n_points')),
        rms=float(read('rms', float('nan'))),
        redchisq=float(read('redchisq', float('nan'))),
    )