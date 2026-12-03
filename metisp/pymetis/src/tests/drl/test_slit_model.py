"""
Unit tests for the slit mode.

The slit model is fitted to the point-source traces of the LSS pinhole frame, so these
tests build those traces from a known model instead, y = sum A[k, j] x^k s^j, and check
that the fit recovers it.
"""
from unittest.mock import patch

import numpy as np
from numpy.polynomial import polynomial as P
import pytest

import cpl

import pymetis.drl.slit_model as slit_model_module
from pymetis.drl.slit_model import (SlitModel, _columns, _points, fit_slit_model,
                                    slit_model_to_table)
from pymetis.drl.trace_model import Trace

# Detector width, and the slit positions of the point sources, spread along the slit
NCOL = 2048
SLIT_POSITIONS = list(np.linspace(0.05, 0.95, 7))

# Known model: A[k, j] is the coefficient of x^k s^j. Quadratic in both x and s, with
# the trace centre running from y = 100 at the bottom of the slit to y = 720 at the top.
A = np.array([[100.0, 600.0, 20.0],
              [0.02, 0.01, -0.002],
              [3.0e-6, 1.0e-6, 0.0]])
DEGREE_X, DEGREE_S = 2, 2

# The traces lie exactly on the model, so it must be recovered to rounding
TOLERANCE = 1e-6      # px


def model_y(x: np.ndarray | float, s: np.ndarray | float) -> np.ndarray:
    """The known model at columns `x` and slit positions `s` (broadcast together)."""
    x, s = np.broadcast_arrays(np.asarray(x, dtype=float), np.asarray(s, dtype=float))
    return P.polyval2d(x, s, A)

def model_coefficients(s: float) -> np.ndarray:
    """Coefficients c_k(s) of the trace at slit position `s`, low-order first."""
    return np.array([P.polyval(s, A[k]) for k in range(A.shape[0])])


def synthetic_trace(s: float,
                    m: int = 0,
                    column_range: tuple[int, int] = (0, NCOL),
                    offset: float = 0.0) -> Trace:
    """
    A point-source trace on the known model.

    Parameters
    ----------
    s : float
        Slit position of the source.
    m : int
        Trace number.
    column_range : tuple[int, int]
        Valid column range `[start, end)` of the trace.
    offset : float
        Shift of the trace in y, in pixels, to make it disagree with the model.

    Returns
    -------
    Trace
        The trace, with `pos` in `np.polyval` order.
    """
    pos = model_coefficients(s)[::-1].copy()
    pos[-1] += offset
    return Trace(m=m, pos=pos, column_range=column_range)


def synthetic_traces(slit_positions: list[float] = SLIT_POSITIONS,
                     column_range: tuple[int, int] = (0, NCOL)) -> list[Trace]:
    """One trace on the known model at each slit position, numbered from 0."""
    return [synthetic_trace(s, m=k, column_range=column_range)
            for k, s in enumerate(slit_positions)]


def known_slit_model(column_range: tuple[int, int] = (0, NCOL)) -> SlitModel:
    """A `SlitModel` holding the known model directly, without a fit."""
    polynomial = cpl.core.Polynomial(2)
    for k in range(A.shape[0]):
        for j in range(A.shape[1]):
            polynomial.set_coeff([k, j], float(A[k, j]))
    return SlitModel(polynomial=polynomial, degree_x=DEGREE_X, degree_s=DEGREE_S,
                     column_range=column_range, s_range=(0.0, 1.0))

def cell(table: cpl.core.Table, column: str, row: int):
    """
    Value of a cell in a CPL table, as float. Used for to tidy up the tests of `slit_model_to_table()`.
    """
    value, _is_null = table[column, row]
    return value


class TestFitSlitModel:
    def test_recovers_the_model_across_the_slit(self):
        """The fitted model matches the known one along x and across the whole slit."""
        traces = synthetic_traces()

        model, _ = fit_slit_model(traces, SLIT_POSITIONS, DEGREE_X, DEGREE_S)

        # s = 0 and s = 1 lie beyond the outermost sources: the model extrapolates there
        for s in (0.0, 0.05, 0.5, 0.95, 1.0):
            for x in (0.0, 500.0, 1023.5, 2047.0):
                assert model.y_at(x, s) == pytest.approx(float(model_y(x, s)), abs=TOLERANCE)

    def test_recovers_the_coefficients(self):
        """Each coefficient of x^k s^j comes back in raw columns, not rescaled ones."""
        traces = synthetic_traces()

        model, _ = fit_slit_model(traces, SLIT_POSITIONS, DEGREE_X, DEGREE_S)

        for k in range(DEGREE_X + 1):
            for j in range(DEGREE_S + 1):
                assert model.polynomial.get_coeff([k, j]) == pytest.approx(
                    A[k, j], rel=1e-6, abs=1e-12)

    def test_reports_zero_residuals_for_exact_traces(self):
        """Traces lying on the model leave no residual, overall or per trace."""
        traces = synthetic_traces()

        model, residuals = fit_slit_model(traces, SLIT_POSITIONS, DEGREE_X, DEGREE_S)

        assert model.rms == pytest.approx(0.0, abs=TOLERANCE)
        assert len(list(residuals)) == len(traces)
        np.testing.assert_allclose(list(residuals), 0.0, atol=TOLERANCE)

    def test_records_the_fit(self):
        """The model reports its degrees, slit range and number of points."""
        traces = synthetic_traces()

        model, _ = fit_slit_model(traces, SLIT_POSITIONS, DEGREE_X, DEGREE_S)

        assert (model.degree_x, model.degree_s) == (DEGREE_X, DEGREE_S)
        assert model.s_range == (min(SLIT_POSITIONS), max(SLIT_POSITIONS))
        # One point per column of each trace
        assert model.n_points == len(traces) * NCOL

    def test_traces_may_cover_different_columns(self):
        """Partial traces, e.g. cut by a detector edge, still constrain one common model."""
        column_ranges = [(0, NCOL), (300, 1800), (0, 1000), (1000, NCOL),
                         (50, 2000), (0, NCOL), (600, 900)]
        traces = [synthetic_trace(s, m=k, column_range=r)
                  for k, (s, r) in enumerate(zip(SLIT_POSITIONS, column_ranges))]

        model, _ = fit_slit_model(traces, SLIT_POSITIONS, DEGREE_X, DEGREE_S)

        for x in (0.0, 1023.5, 2047.0):
            assert model.y_at(x, 0.5) == pytest.approx(float(model_y(x, 0.5)), abs=TOLERANCE)

    def test_columns_far_from_zero(self):
        """
        The rescaling of x and the shift back to raw columns also work off the origin.

        The fit runs in u = (x - x0) / xs, so an error in the conversion back only shows
        when x0 is far from zero.
        """
        traces = synthetic_traces(column_range=(3000, 5000))

        model, _ = fit_slit_model(traces, SLIT_POSITIONS, DEGREE_X, DEGREE_S)

        for x in (3000.0, 4000.0, 4999.0):
            assert model.y_at(x, 0.5) == pytest.approx(float(model_y(x, 0.5)),
                                                       rel=1e-9, abs=1e-5)


class TestSlitDegree:
    def test_degree_is_capped_with_a_warning(self):
        slit_positions = [0.2, 0.8]
        traces = synthetic_traces(slit_positions)

        with patch.object(slit_model_module, "Msg") as msg:
            model, _ = fit_slit_model(traces, slit_positions, DEGREE_X, DEGREE_S)

        assert model.degree_s == 1
        msg.warning.assert_called_once()


class TestPoints:
    """The fit samples every trace at each of its columns."""

    def test_columns_gives_every_column(self):
        assert _columns((5, 10)) == (5, 5.0, 1.0)
        assert _columns((7, 8)) == (1, 7.0, 1.0)

    def test_one_point_per_column_of_each_trace(self):
        traces = [synthetic_trace(0.2, column_range=(0, 10)),
                  synthetic_trace(0.6, column_range=(5, 25))]

        x, y, s = _points(traces, [t.as_cpl_polynomial for t in traces], [0.2, 0.6])

        assert len(x) == len(y) == len(s) == 10 + 20


class TestSlitModel:
    """A `SlitModel` evaluates to the known model at any slit position."""

    @pytest.mark.parametrize("s", [0.0, 0.4, 1.0])
    def test_y_at(self, s):
        model = known_slit_model()

        for x in (0.0, 1000.0, 2047.0):
            assert model.y_at(x, s) == pytest.approx(float(model_y(x, s)), abs=TOLERANCE)

    @pytest.mark.parametrize("s", [0.0, 0.4, 1.0])
    def test_coefficients_at(self, s):
        """Coefficients come back low-order first."""
        np.testing.assert_allclose(known_slit_model().coefficients_at(s),
                                   model_coefficients(s), rtol=1e-12)


class TestSlitModelTable:
    """
    The `SLIT_MODEL` extension stores one row per coefficient, so that it can be read
    outside CPL; the notebooks rebuild the model from it.
    """

    def test_one_row_per_coefficient(self):
        table = slit_model_to_table(known_slit_model())

        assert table.shape[0] == (DEGREE_X + 1) * (DEGREE_S + 1)

    def test_rows_hold_the_coefficients(self):
        table = slit_model_to_table(known_slit_model())

        for row in range(table.shape[0]):
            k, j = int(cell(table, 'POWER_X', row)), int(cell(table, 'POWER_S', row))
            assert cell(table, 'COEFF', row) == pytest.approx(A[k, j])

    def test_round_trip_reproduces_the_model(self):
        """Rebuilding the polynomial from the table gives back the same model."""
        model = known_slit_model()

        table = slit_model_to_table(model)

        polynomial = cpl.core.Polynomial(2)
        for row in range(table.shape[0]):
            pows = [int(cell(table, 'POWER_X', row)), int(cell(table, 'POWER_S', row))]
            polynomial.set_coeff(pows, float(cell(table, 'COEFF', row)))
        assert polynomial.compare(model.polynomial, 1e-12) == 0
