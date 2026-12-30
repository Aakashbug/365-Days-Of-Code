
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score


hours = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)

scores = np.array([35, 40, 50, 55, 65, 70, 80, 85])