#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
SOURCE="$ROOT/builds/j96-kexec-v1"
OUT="$ROOT/builds/j96-kexec-staged"

mkdir -p "$OUT"

cd "$SOURCE"
sha256sum -c SHA256SUMS

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

mkdir -p "$WORK/stage1" "$WORK/stage2"

# Stage 2: destination kernel environment.
cd "$WORK/stage2"

gzip -dc "$SOURCE/initramfs.cpio.gz" \
    | cpio -idmu --no-absolute-filenames

echo j96-kexec-stage2 > etc/hostname

mv init init.original

cat > init <<'INIT'
#!/bin/busybox sh
echo "J96: STAGE 2 ENTRY" > /dev/console
exec /init.original
INIT

chmod 755 init

find . -print0 \
    | cpio --null -o -H newc --owner=0:0 \
    | gzip -1 > "$OUT/stage2.cpio.gz"

# Stage 1: contains everything needed for kexec.
cd "$WORK/stage1"

gzip -dc "$SOURCE/initramfs.cpio.gz" \
    | cpio -idmu --no-absolute-filenames

echo j96-kexec-stage1 > etc/hostname

mkdir -p kexec

cp "$SOURCE/Image" kexec/Image
cp "$OUT/stage2.cpio.gz" kexec/stage2.cpio.gz

(
    cd kexec
    sha256sum Image stage2.cpio.gz > SHA256SUMS
)

test -x usr/sbin/orchard-warm-restart

find . -print0 \
    | cpio --null -o -H newc --owner=0:0 \
    | gzip -1 > "$OUT/stage1.cpio.gz"

cd "$OUT"

sha256sum stage1.cpio.gz stage2.cpio.gz > SHA256SUMS

ls -lh
sha256sum -c SHA256SUMS
