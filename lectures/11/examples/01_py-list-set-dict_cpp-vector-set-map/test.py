import example

a = [1., 2., 3., 4.]

b = example.modify(a)

print(b)

# In C++ a std::map is sorted by ascending key.
map_int_double = example.create_map(
    # Python lists preserve the pairing; the last value for 111 wins.
    [111, 1, 11, 111],
    [0.1, 0.2, 0.3, 0.4]
)
print(map_int_double)

# Python dictionaries are not sorted by ascending key.
map_string_int = example.create_map(
    ["Dave", "Bob", "Charlie"],
    [1989, 1974, 1991])
map_string_int["Alice"] = 1980
print(map_string_int)
