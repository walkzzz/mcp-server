import click
from app.config import Config

# CLI configuration
CLI_CONFIG = {
    'debug': Config.DEBUG,
    'log_level': Config.LOG_LEVEL
}

def setup_cli_logging():
    """Setup logging for CLI based on configuration"""
    import logging
    logging.basicConfig(
        level=getattr(logging, CLI_CONFIG['log_level']),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

class CLIContext:
    """CLI context object"""
    def __init__(self):
        self.config = CLI_CONFIG
        self.debug = CLI_CONFIG['debug']
        
    def setup(self):
        """Setup CLI context"""
        if self.debug:
            click.echo("Debug mode is on")
        setup_cli_logging()