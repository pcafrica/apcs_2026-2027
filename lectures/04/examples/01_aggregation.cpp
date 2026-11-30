#include <iostream>
#include <string>

class Professor {
public:
    Professor(std::string n) : name(n) {}
    std::string get_name() const { return name; }
    void teach() const { std::cout << name << " is teaching.\n"; }
private:
    std::string name;
};
class Department {
public:
    Department(Professor& p) : professor(&p) {}
    void hold_class() const { professor->teach(); }
private:
    Professor* professor; // Borrowed; Department does not delete it.
};
int main() {
    Professor alice{"Alice"}; // Exists independently of the department.
    {
        Department compSci{alice};
        compSci.hold_class();
    } // Department is destroyed, but does not destroy Alice.
    std::cout << alice.get_name()
              << " is still alive after the department closed.\n";
    return 0;
}
