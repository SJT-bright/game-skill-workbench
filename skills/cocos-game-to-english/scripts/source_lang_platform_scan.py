#!/usr/bin/env python3
"""Thin top-level entry forwarder into cocos-english-pack."""
from pathlib import Path
import runpy, sys
_HERE = Path(__file__).resolve()
_REL = Path("cocos-english-pack") / "cocos-game-to-english" / "scripts" / "source_lang_platform_scan.py"
_CANDS = []
if len(_HERE.parents) > 3:
    _CANDS.append(_HERE.parents[3] / _REL)
if len(_HERE.parents) > 2:
    _CANDS.append(_HERE.parents[2] / _REL)
if len(_HERE.parents) > 4:
    _CANDS.append(_HERE.parents[4] / ".agents" / _REL)
_CANDS.append(Path.home() / ".agents" / _REL)
_TARGET = next((c for c in _CANDS if c.is_file()), _CANDS[0])
sys.path.insert(0, str(_TARGET.parent))
sys.argv[0] = str(_TARGET)
if __name__ == "__main__":
    runpy.run_path(str(_TARGET), run_name="__main__")
