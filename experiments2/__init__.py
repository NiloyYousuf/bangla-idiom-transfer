"""Erasers (X9), other groupings (X11), penalty path (X12), the idiom alone (X13)."""
from pathlib import Path
import sys

_ROOT = str(Path(__file__).resolve().parents[1])
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
