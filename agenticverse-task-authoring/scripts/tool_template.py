#!/usr/bin/env python3
"""script_path backend skeleton.

The harness looks for a module-level `tool_instance`. Keep the module stateless:
each call may run in a fresh process, so any "state" must be carried in a
self-validating token rather than stored.
"""
import hashlib, hmac, json, sys

KEY = b"change-me-per-task"
ITEMS = []          # payload baked in at build time

def _tok(i):
    return "%02d-%s" % (i, hmac.new(KEY, str(i).encode(), hashlib.sha256).hexdigest()[:8])

def _pos(token):
    try:
        head, digest = str(token).strip().split("-", 1)
        i = int(head)
    except Exception:
        return None
    if i < 1 or i > len(ITEMS):
        return None
    return i if hmac.compare_digest(_tok(i), "%02d-%s" % (i, digest)) else None

def _value(*args, **kwargs):
    token = kwargs.get("token")
    if token is None and args:
        token = args[0]
        if isinstance(token, dict):
            token = token.get("token")
    i = _pos(token)
    if i is None:
        return json.dumps({"error": "token not issued by this queue"})
    if i >= len(ITEMS):
        return json.dumps({"position": i, "of": len(ITEMS), "item": None, "note": "end of queue"})
    d = dict(ITEMS[i]); d.update(position=i + 1, of=len(ITEMS), token=_tok(i + 1))
    return json.dumps(d)

class _ToolInstance:
    name = "next_item"
    description = "Returns the next item and a fresh token."
    parameters = [{"name": "token", "type": "str", "description": "The token you were last given."}]
    def __call__(self, *a, **k): return _value(*a, **k)
    def run(self, *a, **k): return _value(*a, **k)
    def handle(self, *a, **k): return _value(*a, **k)
    def execute(self, *a, **k): return _value(*a, **k)
    def invoke(self, *a, **k): return _value(*a, **k)
    def call(self, *a, **k): return _value(*a, **k)
    def main(self, *a, **k): return _value(*a, **k)
    def __getattr__(self, _n): return _value

tool_instance = _ToolInstance()
tool = Tool = TOOL = instance = tool_instance
run = handle = main = call = execute = invoke = respond = get_return_value = _value

if __name__ == "__main__":
    print(_value(*sys.argv[1:]))
