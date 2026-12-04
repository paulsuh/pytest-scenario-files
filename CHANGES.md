# Change Log

#### 1.4.1 - 2026-12-XX (unreleased)

- Fix `_load_referenced_data()` to search the pytest test file's own directory
  tree before falling back to the current working directory, so a stray
  duplicate of a referenced data file elsewhere under cwd no longer causes a
  spurious merge conflict.
- Raise `BadTestCaseDataException` (naming the referencing file, the
  reference, and every root searched) instead of a bare `KeyError` when a
  `__file:scenario:fixture` reference cannot be resolved.
- Add `--psf-alt-data-root` command line/ini option (repeatable) and an
  `alt_data_roots` list under `[tool.pytest_scenario_files]` in
  `pyproject.toml` to supply additional roots to search when resolving
  `__file:scenario:fixture` data references. These are searched, in order,
  before the default search (the test file's own directory, then the
  current working directory), making it possible to try an alternate set of
  scenario files without affecting the default search path. A pyproject.toml
  entry may be a plain path (relative to the project root) or one of the
  special values `"cwd"` or `"project_root"`. A miss in an additional root
  simply falls through to the next without error.
- Warn with `AmbiguousReferenceDataWarning`, naming the directory chosen and
  the ones ignored, instead of raising or silently merging, when a single
  root's search for a `__file:scenario:fixture` reference finds matching data
  in more than one directory.

#### 1.4 - 2026-10-24

- Remove support for Python 3.10, add support for Python 3.15.
- Update tests to ensure compatibility with pytest 9.1.
- Documentation updates, especially correcting an incorrect key name for
  catching expected exceptions. (Thanks to
  [Jah-yee](https://github.com/Jah-yee).)
- Add a bundled agent skill `skills/pytest-scenario-files/` (Thanks to
  [mlympany](https://github.com/mlympany).)

#### 1.3.2 - 2026-05-17

- Add support for generating an SBOM file and add an SBOM file to the
  package.
- Remove testing and metadata for Python 3.9.

#### 1.3.1 - 2026-02-16

- Update tests to ensure compatibility with pytest 9.0 and CPython 3.14.
- Skip pytest 8.2 and 8.3 checks.
- Use built-in Hatch test environment since matrix now works properly.
- Edit documentation to reflect the updated tests.

#### 1.3.0 - 2025-09-02

- Add loading of native Responses files.

#### 1.2.1 - 2025-08-11

- Update tests to ensure compatibility with pytest 8.4.
- No change to the code, and thus no change to the version number.
- Edit documentation to reflect the updated tests.
- Fix the CI/CD GitHub Actions workflows for publishing.

#### 1.2.1 - 2025-05-20

- Fix a bug where if you have a test that doesn't use the psf_responses
  fixture and the --psf-load-responses flag is used, the test will fail
  with an error, `functions uses no fixture 'psf_responses'`.

#### 1.2 - 2025-05-12

- Add integration with Respx for testing httpx.

#### 1.1 - 2024-11-21

- Add integration with Responses.
- Add convenience fixture psf_expected_result for parameterized
  conditional raising.
- Add detailed realistic(-ish) usage example.
- Add conditional Hatch testing matrix dependencies.

#### 1.0 - 2024-05-19

Bump version to 1.0 and set Development Status to
`5 - Production/Stable`

#### 0.12 - 2024-05-12

Rename to pytest_scenario_files

#### 0.11 - 2024-02-14

Add ability to specify indirect parameterization

#### 0.10.2 - 2024-02-09

Add additional test case for finding files by reference

#### 0.10.1 - 2024-02-08

Search the entire space for files that load data by reference instead of
assuming that the file will be found in the same subdirectory

#### 0.10 - 2024-01-27

- Change to using internal merge for data files
- Remove undocumented feature that directories that start with "." would
  not be searched for test data files
- Add expected fail test cases to 100% test coverage
- Remove dependency on `deepmerge`

#### 0.9.5 - 2024-01-25

Updates to documentation and formatting

#### 0.9.3 - 2024-01-24

Update how merging works

- Change merge strategy so that a conflict will raise an exception
- Correct the start directory for data file search
- Update documentation

#### 0.9 - 2024-01-22

Additional tests, examples, and documentation

#### 0.3 - 2024-01-20

Allow merging data for a test case from multiple files

- Introduce dependency on `deepmerge`

#### 0.2 - 2024-01-20

Change to multiple fixtures

- Load data into multiple fixtures rather than a single fixture
- Update tests and example code to work with the new paradigm

#### 0.1 - 2024-01-17

Initial checkpoint

- Load multiple test cases from one file
- Load multiple test cases from multiple files
- Unit tests via `pytester`
- Clean up unused files
