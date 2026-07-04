# Approved Python base, pinned by @sha256 digest for a reproducible build.
# python:3.12-slim (linux/amd64), digest resolved 2026-07-04.
FROM python:3.12-slim@sha256:423ed6ab25b1921a477529254bfeeabf5855151dc2c3141699a1bfc852199fbf

# Verifier dependencies are baked into this single image so tests/test.sh runs
# plain pytest with no verify-time installs. Versions are pinned.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Task input data only. The reference solution (environment/solution_hint.py)
# was removed from the build context, and solution/ and tests/ are never copied
# into the image.
COPY access.log /app/access.log
