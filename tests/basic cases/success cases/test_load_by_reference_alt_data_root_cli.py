def test_load_by_reference_cli_alt_root_stacking(pytester):
    """Multiple --psf-alt-data-root flags are tried in the order given.

    The referenced file is absent from the test file's own directory, present (with
    the correct value) in the first --psf-alt-data-root, and present (with a wrong
    value that would make test_two fail) in the second. If the flags were searched out
    of order, or the second root were consulted first, test_two would compute the
    wrong expected_result and fail.
    """
    test_file_path = pytester.copy_example("example_test_load_by_reference_tester.py")
    real_dir = test_file_path.parent / "real_test_dir"
    real_dir.mkdir()
    test_file_path.rename("real_test_dir/test_load_by_reference_tester.py")

    data_file1_path = pytester.copy_example("data_load_by_reference_tester.yaml")
    data_file1_path.rename("real_test_dir/data_load_by_reference_tester.yaml")

    first_alt_root = pytester.path / "alt_root_1"
    first_alt_root.mkdir()
    (first_alt_root / "data_merge_multi_fixtures_tester_2.json").write_text(
        '{"test_one": {"input_data_2": "meep"}, "test_two": {"input_data_2": 88}}'
    )

    second_alt_root = pytester.path / "alt_root_2"
    second_alt_root.mkdir()
    (second_alt_root / "data_merge_multi_fixtures_tester_2.json").write_text(
        '{"test_one": {"input_data_2": "meep"}, "test_two": {"input_data_2": 999}}'
    )

    result = pytester.runpytest(
        "-k",
        "test_load_by_reference_tester",
        "-v",
        f"--psf-alt-data-root={first_alt_root}",
        f"--psf-alt-data-root={second_alt_root}",
    )

    result.assert_outcomes(passed=2)
