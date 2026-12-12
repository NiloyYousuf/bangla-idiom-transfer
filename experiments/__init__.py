"""First-division checks: groupings (X2), masking (X4), classifier-weight directions (X5)."""
from pathlib import Path
import sys

_ROOT = str(Path(__file__).resolve().parents[1])
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
