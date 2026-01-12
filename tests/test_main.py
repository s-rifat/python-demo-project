from src.main import main

def test_main_output(capsys):
    main()
    captured = capsys.readouterr()
    assert "Hello, Python project!" in captured.out