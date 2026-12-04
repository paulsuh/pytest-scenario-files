def test_load_by_reference_ambiguous_duplicate_warns(pytester):
    """Matches in two different folders within one root warn and use the first.

    When a reference's search root contains matching data in more than one
    directory, that's treated as an unintended duplicate rather than a deliberate
    split: the first directory (sorted) is used and AmbiguousReferenceDataWarning is
    emitted, instead of raising or merging the two together.
    """
    test_file_path = pytester.copy_example("example_test_load_by_reference_tester.py")
    real_dir = test_file_path.parent / "real_test_dir"
    real_dir.mkdir()
    test_file_path.rename("real_test_dir/test_load_by_reference_tester.py")

    data_file1_path = pytester.copy_example("data_load_by_reference_tester.yaml")
    data_file1_path.rename("real_test_dir/data_load_by_reference_tester.yaml")

    # two subdirectories under the test file's own directory each have a copy of the
    # referenced file - "dup_a" sorts first and should be the one used
    dup_a = real_dir / "dup_a"
    dup_a.mkdir()
    (dup_a / "data_merge_multi_fixtures_tester_2.json").write_text(
        '{"test_one": {"input_data_2": "meep"}, "test_two": {"input_data_2": 88}}'
    )

    dup_b = real_dir / "dup_b"
    dup_b.mkdir()
    (dup_b / "data_merge_multi_fixtures_tester_2.json").write_text(
        '{"test_one": {"input_data_2": "meep"}, "test_two": {"input_data_2": 999}}'
    )

    result = pytester.runpytest("-k", "test_load_by_reference_tester", "-v")

    result.assert_outcomes(passed=2)
    result.stdout.fnmatch_lines(["*AmbiguousReferenceDataWarning*"])
