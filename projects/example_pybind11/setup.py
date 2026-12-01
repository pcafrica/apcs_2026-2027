from setuptools import setup
from pybind11.setup_helpers import Pybind11Extension, build_ext

setup(
    ext_modules=[
        Pybind11Extension(
            "signal_model._core",
            ["cpp/bindings.cpp", "cpp/signals.cpp"],
            depends=["cpp/signals.hpp"],
            cxx_std=17,
        )
    ],
    cmdclass={"build_ext": build_ext},
)
