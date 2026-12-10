"""Execute a trusted local candidate exposing solve(data). Not a sandbox."""
import importlib.util
import json
import sys

spec = importlib.util.spec_from_file_location('candidate', sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
print(json.dumps(module.solve(json.load(sys.stdin)), allow_nan=False))
