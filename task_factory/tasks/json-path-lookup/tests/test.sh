#!/bin/sh
set -u
mkdir -p /logs/verifier
cd /workspace
BUILD=/tmp/jsoncpp-task-build
if ! cmake -S . -B "$BUILD" -DJSONCPP_WITH_TESTS=OFF -DJSONCPP_WITH_INSTALL=OFF -DJSONCPP_WITH_CMAKE_PACKAGE=OFF -DJSONCPP_WITH_PKGCONFIG_SUPPORT=OFF -DBUILD_SHARED_LIBS=OFF -DBUILD_STATIC_LIBS=ON -DBUILD_OBJECT_LIBS=OFF; then
  echo 0.0 > /logs/verifier/reward.txt
  exit 0
fi
if ! cmake --build "$BUILD" --target jsoncpp_static --parallel 2; then
  echo 0.0 > /logs/verifier/reward.txt
  exit 0
fi
REGRESSION=0
FEATURE=0
c++ -std=c++11 -Wall -Wextra -Werror -I/workspace/include /tests/test_regression.cpp "$BUILD/lib/libjsoncpp.a" -o "$BUILD/regression" && "$BUILD/regression" && REGRESSION=1
c++ -std=c++11 -Wall -Wextra -Werror -I/workspace/include /tests/test_feature.cpp "$BUILD/lib/libjsoncpp.a" -o "$BUILD/feature" && "$BUILD/feature" && FEATURE=1
if [ "$REGRESSION" -eq 1 ] && [ "$FEATURE" -eq 1 ]; then
  echo 1.0 > /logs/verifier/reward.txt
else
  echo 0.0 > /logs/verifier/reward.txt
fi
exit 0
