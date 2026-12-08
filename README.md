# Club Referral Bonus Recovery

A club operator can grant a referral lesson through two local simulators. When the enrollment mark fails, the lesson is removed. After recovery the same participant receives exactly one lesson and one active usage mark.

[Run and verify the demo](#run-and-verify-the-demo)

## Run and verify the demo

Verified on Linux with CPython 3.12.3, pip 24.0, and setuptools 80.9.0. The build interpreter needs setuptools 68 or newer.

Start in the checkout root in Bash. Install a wheel into a temporary environment and run the demo from outside the checkout.

```bash
PROJECT="$(pwd)"
RUN_DIR="$(mktemp -d)"
python3.12 -m pip wheel --no-build-isolation --no-deps --wheel-dir "$RUN_DIR" .
python3.12 -m venv "$RUN_DIR/venv"
. "$RUN_DIR/venv/bin/activate"
python -m pip install --no-index --no-deps "$RUN_DIR"/*.whl
cd "$RUN_DIR"
```

```bash
club-referral-bonus-recovery "$PROJECT/examples/input.json" > actual.json
diff -u "$PROJECT/examples/expected.json" actual.json
```

## Engineering decision

The compensation path revokes only the grant created in that attempt. The enrollment simulator reports a definite failure before writing the mark. A confirmed mark makes later attempts no-ops.

See the [implementation](src/club_referral_bonus_recovery.py) and the [regression tests](tests/test_cli.py).

## Run the tests

Run the full suite from the same temporary directory with its environment active.

```bash
python -m unittest discover -s "$PROJECT/tests" -v
```
