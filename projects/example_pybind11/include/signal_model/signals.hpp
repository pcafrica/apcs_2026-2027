#ifndef SIGNAL_MODEL_SIGNALS_HPP
#define SIGNAL_MODEL_SIGNALS_HPP

#include <vector>

namespace signal_model {

class Signal {
public:
  virtual ~Signal() = default;
  virtual double value(double time) const = 0;
};

class ConstantSignal : public Signal {
public:
  explicit ConstantSignal(double level);
  double value(double time) const override;

private:
  double level_;
};

class ExponentialDecay : public Signal {
public:
  ExponentialDecay(double initial, double rate);
  double value(double time) const override;

private:
  double initial_;
  double rate_;
};

std::vector<double> sample(const Signal &signal,
                           const std::vector<double> &times);

template <typename T>
std::vector<T> scale(const std::vector<T> &values, T factor) {
  std::vector<T> result;
  result.reserve(values.size());
  for (const T value : values)
    result.push_back(value * factor);
  return result;
}

} // namespace signal_model

#endif
