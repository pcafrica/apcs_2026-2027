SUBDIRECTORIES=$(wildcard $(PWD)/*/.)

.PHONY=all clean

all:
	for example in $(SUBDIRECTORIES); \
	do \
	  cd $${example}; \
	  cmake -S . -B build -DCMAKE_CXX_COMPILER=c++ \
	    -Dpybind11_DIR="$$(python3 -m pybind11 --cmakedir)" \
	    -DPython_EXECUTABLE="$$(python3 -c 'import sys; print(sys.executable)')"; \
	  cmake --build build --parallel 4; \
	done

clean:
	for example in $(SUBDIRECTORIES); \
	do \
	  cd $${example}; \
	  rm -rf build; \
	done
