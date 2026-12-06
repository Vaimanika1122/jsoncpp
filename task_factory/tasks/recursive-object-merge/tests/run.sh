#!/bin/sh
set -eu
HERE="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
ROOT="$(git -C "$HERE" rev-parse --show-toplevel)"
BUILD="$HERE/build"
cmake -S "$ROOT" -B "$BUILD" -DJSONCPP_WITH_TESTS=OFF -DJSONCPP_WITH_INSTALL=OFF -DJSONCPP_WITH_CMAKE_PACKAGE=OFF -DJSONCPP_WITH_PKGCONFIG_SUPPORT=OFF -DBUILD_SHARED_LIBS=OFF -DBUILD_STATIC_LIBS=ON -DBUILD_OBJECT_LIBS=OFF
cmake --build "$BUILD" --target jsoncpp_static --parallel 2
for test in feature regression; do
 c++ -std=c++11 -Wall -Wextra -Werror -I"$ROOT/include" "$HERE/test_$test.cpp" "$BUILD/lib/libjsoncpp.a" -o "$BUILD/$test"
 "$BUILD/$test"
done
