from signal_model import (
    ConstantSignal,
    ExponentialDecay,
    Signal,
    sample,
    scale_double,
    scale_int,
)

# Both objects are C++ Signal instances; sample calls a virtual method.
times = [0.0, 1.0, 2.0]
for signal in [ConstantSignal(2.0), ExponentialDecay(initial=4.0, rate=0.5)]:
    print(type(signal).__name__, isinstance(signal, Signal), sample(signal, times))

# These are two concrete instantiations of the same C++ function template.
print("Integer scaling:", scale_int([1, 2, 3], 2))
print("Floating-point scaling:", scale_double([1.0, 2.0, 3.0], 0.5))
