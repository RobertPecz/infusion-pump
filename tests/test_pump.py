import pytest

from infusion_pump import (
    InfusionPump,
    InvalidRateError,
    InvalidTimeError,
    PumpState,
    PumpStateError,
)


@pytest.mark.req("REQ-001")
def test_new_pump_is_idle() -> None:
    pump = InfusionPump()

    assert pump.state is PumpState.IDLE


@pytest.mark.req("REQ-001")
def test_new_delivered_nothing() -> None:
    pump = InfusionPump()
    assert pump.delivered_ml == 0.0


@pytest.mark.req("REQ-002")
@pytest.mark.parametrize("rate_ml_h", [500.0, 0.1, 0.2, 998.9, 999.0])
def test_rate_within_limits_is_accepted(rate_ml_h: float) -> None:
    pump = InfusionPump()
    pump.set_rate(rate_ml_h)
    assert pump.rate_ml_h == rate_ml_h


@pytest.mark.req("REQ-002")
@pytest.mark.parametrize(
    "rate_ml_h",
    [-500.0, -1.0, 0.0, 0.099, 999.1, 1000.0, 1500.0, float("inf"), float("nan")],
)
def test_rate_outside_limits_is_declined(rate_ml_h: float) -> None:
    pump = InfusionPump()

    initial_rate_ml_h: float = 500.0
    pump.set_rate(initial_rate_ml_h)

    with pytest.raises(InvalidRateError):
        pump.set_rate(rate_ml_h)

    assert pump.rate_ml_h == initial_rate_ml_h


@pytest.mark.req("REQ-003")
def test_start_with_rate_runs_pump() -> None:
    pump = InfusionPump()
    rate_ml_h = 500.0
    pump.set_rate(rate_ml_h)
    pump.start()

    assert pump.state is PumpState.RUNNING
    assert pump.rate_ml_h == rate_ml_h


@pytest.mark.req("REQ-003")
def test_start_without_rate_is_rejected() -> None:
    pump = InfusionPump()

    with pytest.raises(PumpStateError):
        pump.start()

    assert pump.state is PumpState.IDLE
    assert pump.rate_ml_h is None


@pytest.mark.req("REQ-004")
@pytest.mark.parametrize(("h", "expected_ml"), [(0.0, 0.0), (3.0, 1500.0)])
def test_delivered_volume_is_rate_times_elapsed_time(
    h: float, expected_ml: float
) -> None:
    pump = InfusionPump()
    rate_ml_h = 500.0
    pump.set_rate(rate_ml_h)
    pump.start()

    pump.elapse_delivered_ml(h)

    assert pump.delivered_ml == pytest.approx(expected_ml)


@pytest.mark.req("REQ-004")
def test_each_period_counts_with_its_own_rate() -> None:
    pump = InfusionPump()
    initial_rate_ml_h = 500.0
    changed_rate_ml_h = 300.0
    pump.set_rate(initial_rate_ml_h)
    pump.start()

    h: float = 1.0
    pump.elapse_delivered_ml(h)
    pump.set_rate(changed_rate_ml_h)
    pump.elapse_delivered_ml(h)

    assert pump.delivered_ml == pytest.approx(800.0)


@pytest.mark.req("REQ-004")
@pytest.mark.parametrize("h", [-100.0, -0.1, float("inf"), float("nan")])
def test_invalid_time_is_rejected(h: float) -> None:
    pump = InfusionPump()
    rate_ml_h = 500.0
    pump.set_rate(rate_ml_h)
    pump.start()

    initial_h: float = 1
    pump.elapse_delivered_ml(initial_h)

    with pytest.raises(InvalidTimeError):
        pump.elapse_delivered_ml(h)
    assert pump.delivered_ml == pytest.approx(500.0)


@pytest.mark.req("REQ-004")
def test_idle_pump_delivers_nothing() -> None:
    pump = InfusionPump()
    rate_ml_h = 500.0
    pump.set_rate(rate_ml_h)

    h: float = 3.0
    pump.elapse_delivered_ml(h)
    assert pump.delivered_ml == 0.0
