#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
BUILD="$ROOT/builds/j96-psci-v1"

(
    cd "$BUILD"
    sha256sum -c SHA256SUMS
)

echo "J96 experimental m1n1 validation"
echo "Boot route: iBSS"
echo "PSCI disabled; no Linux payload"

orchard run \
    --bare \
    --device j96 \
    --data "$ROOT/orchard-data" \
    --ibss \
    --m1n1 "$BUILD/m1n1-idevice.macho" \
    --wait 120 \
    --timeout 180 \
    2>&1 | tee /tmp/j96-psci-ibss.log
