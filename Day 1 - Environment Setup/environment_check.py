import sys

print("Python version:", sys.version)
print("Python executable:", sys.executable)

try:
    import numpy
    print("NumPy version:", numpy.__version__)
except ImportError:
    print("NumPy is not installed.")

try:
    import pandas
    print("Pandas version:", pandas.__version__)
except ImportError:
    print("Pandas is not installed.")
