tools/release.py bump updates uv.lock, so that uv sync --locked passes on the release commit. It refuses a uv.lock that is out of date. It does not change package-lock.json.
