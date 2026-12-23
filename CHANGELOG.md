# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

* Unit tests for the tool

### Changed

* Titles in the steps of the CI workflows
* Python 3.12, 3.13, 3.14 and 3.15 in the continuous integration pipeline
* Line endings of the files normalized to LF

### Fixed

* Join of the PDF reports with recent versions of PyPDF2

## [0.2.6] - 2020-12-05

### Fixed

* Deploy CI issue in GitHub Actions

## [0.2.5] - 2020-12-05

### Fixed

* Problem with GitHub ACtions, old Python versions and black

## [0.2.4] - 2020-12-05

### Changed

* Ran black to lint code

## [0.2.3] - 2022-02-11

### Added

* More support for exception handling

## [0.2.2] - 2022-02-10

### Changed

* More exception verbosity for import order

## [0.2.1] - 2022-02-05

### Changed

* New `README.md` support

## [0.2.0] - 2022-02-05

### Added

* Support for custom handler in `config.json`

### Changed

* Made validation of dimensions a separate method

## [0.1.5] - 2022-02-04

### Fixed

* Label value structure

## [0.1.4] - 2022-02-04

### Changed

* Added full label support

## [0.1.3] - 2022-02-04

### Changed

* Added support for the `__main__.py` module structure

## [0.1.2] - 2022-02-04

### Changed

* Small tune in the code structure

## [0.1.1] - 2022-02-04

### Added

* Initial public release

## [0.1.0] - 2022-02-03

### Added

* Initial version of the bot
* Support for PDF join operation
* Support for engraving to properties validation
