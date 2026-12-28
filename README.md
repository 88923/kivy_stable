# Kivy Stable

Kivy Stable is a fork of [Kivy](https://github.com/kivy/kivy) focused on
keeping the stable Kivy codebase usable with newer Python releases.

The current branch adds Python 3.15 support while retaining support for
Python 3.11 through 3.14. It also includes the Windows dependency-wheel
handling needed to build and install Kivy on Python 3.15.

This repository is not an official Kivy release. For upstream development,
documentation, and community support, use the
[Kivy project](https://github.com/kivy/kivy).

## Requirements

- Python 3.11 or newer
- A supported compiler and platform development tools
- Platform dependencies required by Kivy

Python 3.15 Windows builds use dependency wheels hosted in the
`python-3.15-deps` GitHub release.

## Install from source

Clone this repository and install it in editable mode:

```console
git clone https://github.com/88923/kivy_stable.git
cd kivy_stable
python -m pip install -e .
```

To install the development test dependencies:

```console
python -m pip install -e ".[dev]"
```

## Test

Run the test suite with:

```console
python -m pytest
```

The repository's test configuration and platform-specific setup are documented
in the `.github/workflows` directory.

## Documentation

- [Kivy documentation](https://kivy.org/doc/stable/)
- [Installation guide](https://kivy.org/doc/stable/gettingstarted/installation.html)
- [Examples](examples/)
- [Contributing guide](CONTRIBUTING.md)

## License

Kivy is distributed under the MIT License. See [LICENSE](LICENSE).
