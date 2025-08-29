import pytest
from click.testing import CliRunner


def test_cli_commands_exist():
    """Test that CLI commands are properly registered"""
    # Import inside test to avoid database connection issues during import
    from app.cli.__init__ import cli
    
    runner = CliRunner()
    result = runner.invoke(cli, ['--help'])
    assert result.exit_code == 0
    assert 'crawl' in result.output
    assert 'stats' in result.output

if __name__ == '__main__':
    pytest.main([__file__])