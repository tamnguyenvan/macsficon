#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

std::string getSFSymbolPNG(const char* symbolName, double pointSize);

namespace py = pybind11;

PYBIND11_MODULE(macsficon_native, m) {
    m.doc() = "macOS SF Symbol bridge returning PNG bytes";
    m.def("get_sf_symbol_png", [](const std::string& name, double size = 24.0) {
        return py::bytes(getSFSymbolPNG(name.c_str(), size));
    });
}
