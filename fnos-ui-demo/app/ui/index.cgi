#!/bin/sh
# Serve only regular files from this application's installed static directory.
app_name=${TRIM_APPNAME:-left-fnui}
base_dir=${TRIM_APPDEST:-/var/apps/$app_name/target}
BASE_PATH=$base_dir/www

error() {
  printf 'Status: %s\r\nContent-Type: text/plain; charset=utf-8\r\nX-Content-Type-Options: nosniff\r\n\r\n%s\n' "$1" "$2"
  exit 0
}

if [ -n "${PATH_INFO:-}" ]; then
  raw=$PATH_INFO
else
  uri=${REQUEST_URI%%\?*}
  case "$uri" in
    *index.cgi*) raw=${uri#*index.cgi} ;;
    *) raw=/ ;;
  esac
fi
case "$raw" in
  ''|/) path=index.html ;;
  /*) path=${raw#/} ;;
  *) path=$raw ;;
esac
# Reject encoded paths, backslashes, control characters and ambiguous separators.
case "$path" in
  ''|/*|*/|*//*|*[!a-zA-Z0-9._/-]*) error '400 Bad Request' 'Bad Request' ;;
esac
file=$BASE_PATH
rest=$path
while :; do
  part=${rest%%/*}
  case "$part" in ''|.|..) error '400 Bad Request' 'Bad Request' ;; esac
  file=$file/$part
  # Do not follow symlinks, including intermediate directory symlinks.
  [ ! -L "$file" ] || error '400 Bad Request' 'Bad Request'
  case "$rest" in */*) rest=${rest#*/} ;; *) break ;; esac
done
[ -f "$file" ] && [ -r "$file" ] || error '404 Not Found' '404 Not Found'
case "$file" in
  *.html|*.htm) mime='text/html; charset=utf-8' ;;
  *.css) mime='text/css; charset=utf-8' ;;
  *.js|*.mjs) mime='application/javascript; charset=utf-8' ;;
  *.json|*.map) mime='application/json; charset=utf-8' ;;
  *.svg) mime='image/svg+xml' ;;
  *.png) mime='image/png' ;;
  *.jpg|*.jpeg) mime='image/jpeg' ;;
  *.gif) mime='image/gif' ;;
  *.webp) mime='image/webp' ;;
  *.ico) mime='image/x-icon' ;;
  *.woff) mime='font/woff' ;;
  *.woff2) mime='font/woff2' ;;
  *) mime='application/octet-stream' ;;
esac
printf 'Content-Type: %s\r\nX-Content-Type-Options: nosniff\r\n\r\n' "$mime"
cat -- "$file"
