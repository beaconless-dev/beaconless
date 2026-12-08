"""Typed Python client for the Beaconless telemetry API.

Docs: https://developers.agenttailor.co.uk/api-reference
"""
from .client import Client, BeaconlessError

__all__ = ["Client", "BeaconlessError"]
__version__ = "0.1.0"
