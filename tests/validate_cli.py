#!/usr/bin/env python3
"""
Simple script to validate that the CLI module can be imported and commands are registered.
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

try:
    from app.cli.__init__ import cli
    from click.testing import CliRunner
    
    runner = CliRunner()
    result = runner.invoke(cli, ['--help'])
    
    if result.exit_code == 0 and 'crawl' in result.output and 'stats' in result.output:
        print("SUCCESS: CLI module imported correctly and commands are registered.")
        exit(0)
    else:
        print("ERROR: CLI commands not properly registered.")
        print(f"Exit code: {result.exit_code}")
        print(f"Output: {result.output}")
        exit(1)
        
except Exception as e:
    print(f"ERROR: Failed to import CLI module: {e}")
    exit(1)