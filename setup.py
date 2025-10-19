import pybind11
from setuptools import setup, Extension

ext_modules = [
    Extension(
        "macsficon.macsficon_native",
        sources=["src/macsficon/bridge.cpp", "src/macsficon/mac_native.mm"],
        include_dirs=[pybind11.get_include()],
        extra_compile_args=["-std=c++17", "-fobjc-arc"],
        extra_link_args=["-framework", "Cocoa", "-framework", "AppKit"],
        language="c++",
    ),
]

setup(
    name="macsficon",
    version="0.1.0",
    author="Tam Nguyen",
    description="macOS SF Symbol → QIcon bridge for PyQt/PySide",
    packages=["macsficon"],
    package_dir={"": "src"},
    python_requires=">=3.8",
    ext_modules=ext_modules,
)
