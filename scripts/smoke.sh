#!/usr/bin/env bash
# Usage: ./scripts/smoke.sh BASE_URL
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/smoke_lib.sh"
check "health" 200 "$BASE/health"
check "version" 200 "$BASE/version"; contains "version has git_sha" git_sha
check "frontend" 200 "$BASE/"; contains "frontend html" "CartLane"
check "static js" 200 "$BASE/static/app.js"
check "search" 200 "$BASE/products?q=lamp&size=5"; contains "search items" '"items"'
check "page size too big" 400 "$BASE/products?size=500"
check "product detail" 200 "$BASE/products/SKU-1"
check "unknown sku" 404 "$BASE/products/SKU-99999"
finish
