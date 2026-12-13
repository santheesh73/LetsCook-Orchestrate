import os
import sys
from pathlib import Path

os.environ["LETSCOOK_PARSE"] = "scanner"  # unit tests decide with the regex scanner; test_parse sets model mode explicitly
os.environ["LETSCOOK_INVESTIGATE"] = "off"  # test_investigate injects its own step function
os.environ["LETSCOOK_WORDING"] = "0"  # tests check code-rendered decisions; they must not call (or pay for) a model
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
