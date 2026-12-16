def test_load_by_reference_unresolvable(pytester):
    """A reference not found in the test file's directory or cwd raises clearly.

    The search tries the test file's own directory tree, falls back to cwd, and must
    raise BadTestCaseDataException (not a bare KeyError) naming both roots it searched
    when neither has the referenced data.
    """
    test_file_path = pytester.copy_example("example_test_load_by_reference_tester.py")
    real_dir = test_file_path.parent / "real_test_dir"
    real_dir.mkdir()
    test_file_path.rename("real_test_dir/test_load_by_reference_tester.py")

    data_file1_path = pytester.copy_example("data_load_by_reference_tester.yaml")
    data_file1_path.rename("real_test_dir/data_load_by_reference_tester.yaml")

    # Note: the referenced data_merge_multi_fixtures_tester_2.json is never created
    # anywhere under the test file's directory or cwd.

    result = pytester.runpytest("-k", "test_load_by_reference_tester", "-v")

    result.assert_outcomes(errors=1)
    output = str(result.stdout)
    assert "BadTestCaseDataException" in output
    assert str(real_dir) in output
    assert str(pytester.path) in output


def test_load_by_reference_scenario_found_fixture_missing(pytester):
    """A resolved reference missing the requested fixture raises clearly.

    The referenced data file has the requested scenario, but not the requested
    fixture within it - this must be distinguished from a missing scenario/file.
    """
    test_file_path = pytester.copy_example("example_test_load_by_reference_tester.py")
    test_file_path.rename("test_load_by_reference_tester.py")

    pytester.copy_example("data_load_by_reference_tester.yaml")

    pytester.makefile(
        ".json",
        data_merge_multi_fixtures_tester_2="""\
{
  "test_one": {"input_data_2": "meep"},
  "test_two": {"some_other_fixture": 88}
}
""",
    )

    result = pytester.runpytest("-k", "test_load_by_reference_tester", "-v")

    result.assert_outcomes(errors=1)
    result.stdout.fnmatch_lines(["*BadTestCaseDataException*no fixture*input_data_2*"])
