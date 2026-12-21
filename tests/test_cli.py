from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_9c12d1():
    raw = [" nord ", "delta\n", "  ", "relay"]
    assert process_data(raw) == ["nord", "delta", "relay"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
