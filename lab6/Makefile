CXX ?= c++
CXXFLAGS ?= -std=c++14 -O2 -Wall -Wextra

haval_cli: haval_cli.cpp vendor/haval.h vendor/haval.hpp
	$(CXX) $(CXXFLAGS) haval_cli.cpp -o haval_cli

.PHONY: test clean

test: haval_cli
	python3 -m unittest -v test_signatures.py

clean:
	rm -f haval_cli
