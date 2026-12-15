import os
import sys
from pathlib import Path

os.environ["LETSCOOK_PARSE"] = "scanner"  # unit tests decide with the regex scanner; test_parse sets model mode explicitly
os.environ["LETSCOOK_INVESTIGATE"] = "off"  # test_investigate injects its own step function
os.environ["LETSCOOK_WORDING"] = "0"  # tests check code-rendered decisions; they must not call (or pay for) a model
# recorded model responses the golden tests replay (a small fixture, not the run cache): the suite runs from a clean code.zip with no key
os.environ.setdefault("LETSCOOK_CACHE_DIR", str(Path(__file__).resolve().parent / "fixtures" / "model_responses"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
