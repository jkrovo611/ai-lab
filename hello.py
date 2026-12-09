import sys
import numpy as np
import pandas as pd

print("Python:", sys.version.split()[0])
print("numpy :", np.__version__)
print("pandas:", pd.__version__)
print("2 + 3 =", 2 + 3)
print("随机矩阵形状:", np.random.rand(3, 4).shape)
