#include "signal_model/signals.hpp"

#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

namespace py = pybind11;

PYBIND11_MODULE(_core, m) {
  using namespace signal_model;
  m.doc() = "C++ signals, virtual dispatch and template instantiations";

  py::class_<Signal>(m, "Signal").def("value", &Signal::value, py::arg("time"));

  py::class_<ConstantSignal, Signal>(m, "ConstantSignal")
      .def(py::init<double>(), py::arg("level"))
      .def("value", &ConstantSignal::value, py::arg("time"));

  py::class_<ExponentialDecay, Signal>(m, "ExponentialDecay")
      .def(py::init<double, double>(), py::arg("initial"), py::arg("rate"))
      .def("value", &ExponentialDecay::value, py::arg("time"));

  m.def("sample", &sample, py::arg("signal"), py::arg("times"),
        "Evaluate a C++ signal at the requested times.");
  m.def("scale_int", &scale<int>, py::arg("values"), py::arg("factor"),
        "Scale integer values using scale<int>.");
  m.def("scale_double", &scale<double>, py::arg("values"), py::arg("factor"),
        "Scale floating-point values using scale<double>.");
}
