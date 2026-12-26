# Infusion pump simulator

A simulated infusion pump for practising Python and pytest. Not a medical device.

## Getting started (Linux)

    git clone https://github.com/RobertPecz/infusion-pump.git
    cd infusion-pump
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"
    pytest

If `venv` is missing: `sudo apt install python3-venv`.

All tests should pass.
