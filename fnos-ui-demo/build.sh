#!/bin/sh
set -eu
: "${FNPACK:?Set FNPACK to the absolute path of the official fnpack executable}"
: "${OUTPUT_DIR:?Set OUTPUT_DIR to an absolute packages directory}"
case "$FNPACK:$OUTPUT_DIR" in /*:/*) ;; *) echo 'FNPACK and OUTPUT_DIR must be absolute paths' >&2; exit 1 ;; esac
source_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
stage=$(mktemp -d "${TMPDIR:-/tmp}/fnos-ui-demo-build.XXXXXXXX")
trap 'rm -rf "$stage"' EXIT HUP INT TERM
cp -R "$source_dir/src" "$source_dir/demo" "$source_dir/app" "$source_dir/config" "$stage/"
cp "$source_dir/index.html" "$source_dir/vite.config.ts" "$source_dir/tsconfig.json" "$source_dir/package.json" "$source_dir/package-lock.json" "$source_dir/manifest" "$source_dir/ICON.PNG" "$source_dir/ICON_256.PNG" "$stage/"
mkdir -p "$stage/cmd" "$stage/wizard" "$stage/app/www" "$OUTPUT_DIR"
for script in main install_init install_callback upgrade_init upgrade_callback uninstall_init uninstall_callback; do
  printf '#!/bin/sh\nexit 0\n' > "$stage/cmd/$script"
  chmod 755 "$stage/cmd/$script"
done
chmod 755 "$stage/app/ui/index.cgi"
cd "$stage"
npm ci
npm run typecheck
npm run build
cp -R demo-dist/. app/www/
cp "$source_dir/LICENSE" app/www/LICENSE
"$FNPACK" build --nosign
cp fnos-ui-demo.fpk "$OUTPUT_DIR/fnos-ui-demo-0.1.0-all.fpk"
