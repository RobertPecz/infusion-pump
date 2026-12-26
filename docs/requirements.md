# Requirements

The values are fictional and for learning purposes only.

| ID | Requirement | Status |
|---|---|---|
| REQ-001 | After power-on, the pump is in the `IDLE` state and the delivered volume is 0 ml. | done |
| REQ-002 | The rate can be set between 0.1 and 999.0 ml/h, both limits included. The pump rejects any other value with `InvalidRateError` and keeps the previous setting. | done |
| REQ-003 | The infusion can only be started when a rate is set. Otherwise the pump responds with `PumpStateError` and its state does not change. | done |
| REQ-004 | While running, the delivered volume is the rate multiplied by the elapsed time. | step 2 |
| REQ-005 | When the configured total volume is reached, the pump stops and delivers no more. | step 2 |
| REQ-006 | When an occlusion is signalled, the pump stops immediately and enters the `ALARM` state. It can only be restarted after the alarm is acknowledged. | step 3 |
