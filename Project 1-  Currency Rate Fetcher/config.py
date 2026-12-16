"""Local configuration loaded from environment variables.

Set EXCHANGERATE_API_KEY in the shell or development environment.
Never place a real API key in source control.
"""
import os

API_KEY = os.getenv("EXCHANGERATE_API_KEY")
