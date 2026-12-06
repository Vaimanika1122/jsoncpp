#!/bin/bash
set -uo pipefail
mkdir -p /logs/verifier
cd /app || { echo "0" > /logs/verifier/reward.txt; exit 0; }

BUILD=/tmp/jsoncpp-task-build
REGRESSION=0
FEATURE=0

# First prove the pinned upstream project's existing suite remains healthy.
if cmake -S /app -B "$BUILD" \
    -DJSONCPP_WITH_TESTS=ON \
    -DJSONCPP_WITH_POST_BUILD_UNITTEST=OFF \
    -DJSONCPP_WITH_INSTALL=OFF \
    -DJSONCPP_WITH_CMAKE_PACKAGE=OFF \
    -DJSONCPP_WITH_PKGCONFIG_SUPPORT=OFF \
    -DBUILD_SHARED_LIBS=OFF \
    -DBUILD_STATIC_LIBS=ON \
    -DBUILD_OBJECT_LIBS=OFF \
    && cmake --build "$BUILD" --parallel 2 \
    && ctest --test-dir "$BUILD" --output-on-failure; then
  LIBJSONCPP="$(find "$BUILD" -type f -name 'libjsoncpp.a' -print -quit)"
  if [ -n "$LIBJSONCPP" ] \
      && c++ -std=c++11 -Wall -Wextra -Werror -I/app/include \
          /tests/test_regression.cpp "$LIBJSONCPP" -o "$BUILD/regression" \
      && "$BUILD/regression"; then
    REGRESSION=1
  fi
  if [ "$REGRESSION" -eq 1 ] \
      && c++ -std=c++11 -Wall -Wextra -Werror -I/app/include \
          /tests/test_feature.cpp "$LIBJSONCPP" -o "$BUILD/feature" \
      && "$BUILD/feature"; then
    FEATURE=1
  fi
fi

if [ "$REGRESSION" -eq 1 ] && [ "$FEATURE" -eq 1 ]; then
  echo "1.0" > /logs/verifier/reward.txt
else
  echo "0.0" > /logs/verifier/reward.txt
fi
