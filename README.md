# 🧩 macsficon

**macsficon** is a lightweight Python package that lets you use **macOS SF Symbols** as **`QIcon`** objects in **PyQt6** or **PySide6**.

It calls macOS native APIs (`NSImage` + `NSImageSymbolConfiguration`) through an Objective-C++ bridge, converts the symbol into PNG bytes, and returns a `QIcon` ready for your Qt widgets.

---

## ✨ Features

- 🔹 Access any **SF Symbol** from macOS
- 🎨 Automatically returns a **QIcon**
- ⚡ Built in **C++17 + Objective-C++** for speed
- 🧱 Prebuilt **universal2 wheels** (x86_64 + arm64)
- 🐍 Works with **PyQt6** and **PySide6**

---

## 🧩 Installation

```bash
pip install macsficon
```

---
(Requires macOS 11.0+ and Python 3.8+)

## 🧩 Usage
```python
from PyQt6.QtWidgets import QApplication, QPushButton
import macsficon

app = QApplication([])

btn = QPushButton("Hello")
btn.setIcon(macsficon.get_icon("star.fill", 24))
btn.show()

app.exec()
```
You can use any valid SF Symbol name, such as "heart", "square.and.arrow.up", "trash.fill", etc.

## API
```python
macsficon.get_icon(symbol_name: str, size: int = 24) -> QIcon
```
🏗️ Build From Source

If you want to build manually:

pip install build pybind11
python -m build


The resulting .whl will be in dist/.

⚙️ Development
git clone https://github.com/<yourname>/macsficon.git
cd macsficon
pip install -e .[dev]


Then edit files in src/macsficon/ and rebuild with:

python -m build

🤖 Continuous Integration (CI/CD)

This repository includes a GitHub Actions workflow that:

Builds universal macOS wheels (x86_64 + arm64)

Runs minimal import tests

Uploads to PyPI automatically when you create a GitHub Release

📦 Publishing to PyPI

Create a PyPI API token from pypi.org/manage/account

Add it as a secret in your GitHub repo:

PYPI_API_TOKEN

Create a GitHub Release (e.g. v0.1.0)

The workflow will build and upload the wheels automatically 🚀

🧑‍💻 Author

Tam Nguyen
Made with ❤️ for the macOS + PyQt developer community.

🪪 License

MIT License © 2025 Tam Nguyen