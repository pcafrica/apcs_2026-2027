#include "signal_model/signals.hpp"

#include <cmath>

namespace signal_model {

ConstantSignal::ConstantSignal(double level) : level_(level) {}

double ConstantSignal::value(double) const { return level_; }

ExponentialDecay::ExponentialDecay(double initial, double rate)
    : initial_(initial), rate_(rate) {}

double ExponentialDecay::value(double time) const {
  return initial_ * std::exp(-rate_ * time);
}

std::vector<double> sample(const Signal &signal,
                           const std::vector<double> &times) {
  std::vector<double> result;
  result.reserve(times.size());
  for (const double time : times)
    result.push_back(signal.value(time)); // Calls the derived implementation.
  return result;
}

} // namespace signal_model
