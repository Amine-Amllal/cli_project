import subprocess, json, sys, os

msg = json.dumps({
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "test", "version": "1.0"}
    }
}) + "\n"

proc = subprocess.Popen(
    ["uv", "run", "mcp_server.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    cwd=os.path.dirname(os.path.abspath(__file__)),
    encoding="utf-8",
)

stdout, stderr = proc.communicate(input=msg, timeout=10)
print("=== STDOUT ===")
print(repr(stdout))
print("=== STDERR ===")
print(stderr)
