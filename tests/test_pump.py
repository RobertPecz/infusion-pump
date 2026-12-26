import pytest

from infusion_pump import InfusionPump, PumpState


@pytest.mark.req("REQ-001")
def test_new_pump_is_idle() -> None:
    pump = InfusionPump()

    assert pump.state is PumpState.IDLE


# REQ-001: the delivered volume is not checked yet.
# REQ-002: set_rate() - use pytest.mark.parametrize and pytest.raises.
# REQ-003: start()
