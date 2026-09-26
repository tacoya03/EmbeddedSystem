import platform
import socket
import sys

print("host:", socket.gethostname())
print("os:", platform.system())
print("cpu:", platform.machine())
print("Python:", sys.executable)
print("Virtual environment:", sys.prefix != sys.base_prefix)