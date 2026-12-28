"""Simulated infusion pump. For learning only, not a medical device."""

import math
from enum import Enum, auto

MIN_RATE_ML_H = 0.1
MAX_RATE_ML_H = 999.0


class InvalidRateError(ValueError):
    """The requested rate is outside the permitted range."""


class PumpStateError(RuntimeError):
    """The operation is not allowed in the current state."""


class InvalidTimeError(ValueError):
    """The requested time is outside the permitted range."""


class PumpState(Enum):
    IDLE = auto()
    RUNNING = auto()


class InfusionPump:
    def __init__(self) -> None:
        self._state = PumpState.IDLE
        self._rate_ml_h: float | None = None
        self._delivered_ml = 0.0

    @property
    def state(self) -> PumpState:
        return self._state

    @property
    def rate_ml_h(self) -> float | None:
        return self._rate_ml_h

    @property
    def delivered_ml(self) -> float:
        return self._delivered_ml

    def set_rate(self, rate_ml_h: float) -> None:
        if not MIN_RATE_ML_H <= rate_ml_h <= MAX_RATE_ML_H:
            raise InvalidRateError(f"Rate not allowed: {rate_ml_h} ml/h")
        self._rate_ml_h = rate_ml_h

    def start(self) -> None:
        if self._rate_ml_h is None:
            raise PumpStateError("Set a rate before starting")
        self._state = PumpState.RUNNING

    def elapse_delivered_ml(self, h: float) -> None:
        if not 0 <= h < math.inf:
            raise InvalidTimeError(f"Time not allowed: {h} h")
        if self._state is not PumpState.RUNNING:
            return
        assert self._rate_ml_h is not None
        self._delivered_ml += self._rate_ml_h * h
