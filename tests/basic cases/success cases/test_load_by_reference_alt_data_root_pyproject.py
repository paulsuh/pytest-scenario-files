def test_load_by_reference_pyproject_relative_root(pytester):
    """A relative path in [tool.pytest_scenario_files] alt_data_roots is resolved
    against the project root (the directory containing pyproject.toml).
    """
    test_file_path = pytester.copy_example("example_test_load_by_reference_tester.py")
    real_dir = test_file_path.parent / "real_test_dir"
    real_dir.mkdir()
    test_file_path.rename("real_test_dir/test_load_by_reference_tester.py")

    data_file1_path = pytester.copy_example("data_load_by_reference_tester.yaml")
    data_file1_path.rename("real_test_dir/data_load_by_reference_tester.yaml")

    alt_dir = pytester.path / "tests" / "alt_data"
    alt_dir.mkdir(parents=True)
    data_file2_path = pytester.copy_example("data_merge_multi_fixtures_tester_2.json")
    data_file2_path.rename("tests/alt_data/data_merge_multi_fixtures_tester_2.json")

    pytester.makefile(
        ".toml",
        pyproject="""\
[tool.pytest.ini_options]

[tool.pytest_scenario_files]
alt_data_roots = ["tests/alt_data"]
""",
    )

    result = pytester.runpytest("-k", "test_load_by_reference_tester", "-v")

    result.assert_outcomes(passed=2)


def test_load_by_reference_pyproject_keyword_root(pytester):
    """The "project_root" keyword in alt_data_roots resolves to the project root itself."""
    test_file_path = pytester.copy_example("example_test_load_by_reference_tester.py")
    real_dir = test_file_path.parent / "real_test_dir"
    real_dir.mkdir()
    test_file_path.rename("real_test_dir/test_load_by_reference_tester.py")

    data_file1_path = pytester.copy_example("data_load_by_reference_tester.yaml")
    data_file1_path.rename("real_test_dir/data_load_by_reference_tester.yaml")

    # the referenced file lives directly at the project root, found only via the
    # "project_root" keyword (it's absent from real_test_dir, so the test file's own
    # directory tier won't find it; it's also absent from any default-search subtree
    # other than cwd, which happens to equal the project root here too - so this
    # mainly pins down that the keyword resolves to a usable, existing directory)
    pytester.copy_example("data_merge_multi_fixtures_tester_2.json")

    pytester.makefile(
        ".toml",
        pyproject="""\
[tool.pytest.ini_options]

[tool.pytest_scenario_files]
alt_data_roots = ["project_root"]
""",
    )

    result = pytester.runpytest("-k", "test_load_by_reference_tester", "-v")

    result.assert_outcomes(passed=2)
