from setuptools import setup
from pybind11.setup_helpers import Pybind11Extension, build_ext

setup(
    ext_modules=[
        Pybind11Extension(
            "signal_model._core",
            ["bindings/module.cpp", "src/signals.cpp"],
            include_dirs=["include"],
            depends=["include/signal_model/signals.hpp"],
            cxx_std=17,
        )
    ],
    cmdclass={"build_ext": build_ext},
)
