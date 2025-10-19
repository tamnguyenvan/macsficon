from setuptools import setup, Extension

class get_pybind_include:
    def __str__(self):
        import pybind11
        return pybind11.get_include()

ext_modules = [
    Extension(
        "macsficon._macsficon",
        ["macsficon/_macsficon.cpp"],
        include_dirs=[get_pybind_include()],
        language="c++",
        extra_compile_args=["-std=c++17", "-mmacosx-version-min=11.0"],
        extra_link_args=["-framework", "AppKit"],
    ),
]

setup(
    name="macsficon",
    version="0.1.0",
    author="Your Name",
    description="Access macOS SF Symbols as QIcons in PyQt",
    packages=["macsficon"],
    ext_modules=ext_modules,
    zip_safe=False,
)
