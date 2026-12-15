#!/usr/bin/env bash
# Builds the checksumchecker .deb: build-deb.sh [VERSION] [OUTDIR]
# VERSION defaults to the newest v* tag (same as the snap), OUTDIR to dist/.
# Needs only dpkg-deb (and git for the default version).
set -euo pipefail
repo="$(cd "$(dirname "$0")/.." && pwd)"
version="${1:-$(git -C "$repo" describe --tags --match 'v*' | sed 's/^v//' | cut -d- -f1)}"
out="${2:-$repo/dist}"
pkg="checksumchecker"
stage="$(mktemp -d)"; trap 'rm -rf "$stage"' EXIT
root="$stage/${pkg}_${version}-1_all"

install -Dm755 "$repo/scripts/checksum_checker" "$root/usr/bin/checksum_checker"
install -Dm644 "$repo/snap/gui/checksum_checker.png" "$root/usr/share/pixmaps/checksum_checker.png"
install -Dm644 "$repo/LICENSE" "$root/usr/share/doc/$pkg/copyright"
# The desktop file name must match the app's desktopFileName ("checksum_checker")
# so the dock shows the icon.
install -d "$root/usr/share/applications"
cat > "$root/usr/share/applications/checksum_checker.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=Checksum Checker
Comment=Generate and verify file checksums
Exec=checksum_checker
Icon=checksum_checker
Terminal=false
StartupNotify=true
StartupWMClass=checksum_checker
Categories=Utility;
Keywords=checksum;hash;sha256;md5;verify;
DESKTOP
chmod 644 "$root/usr/share/applications/checksum_checker.desktop"

install -d "$root/DEBIAN"
cat > "$root/DEBIAN/control" <<CONTROL
Package: $pkg
Version: ${version}-1
Section: utils
Priority: optional
Architecture: all
Depends: python3 (>= 3.10), python3-pyqt6, libxcb-cursor0
Maintainer: kz6fittycent <kz6fittycent@users.noreply.github.com>
Homepage: https://github.com/kz6fittycent/checksum_checker
Installed-Size: $(du -sk "$root/usr" | cut -f1)
Description: Generate and verify file checksums
 A simple desktop app that generates file checksums and checks a file
 against an expected checksum (SHA-256, SHA-512, SHA-3, BLAKE2, MD5 and more).
CONTROL

mkdir -p "$out"
dpkg-deb --root-owner-group --build "$root" "$out/${pkg}_${version}-1_all.deb" >/dev/null
echo "$out/${pkg}_${version}-1_all.deb"
