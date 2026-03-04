# -*- coding: utf-8 -*-

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import pickle

# Importing the dataset
dataset = pd.read_csv('cardata.csv')

dataset

# Independent variables
X = dataset[['Car_Name','Present_Price']]

# Dependent variable
y = dataset['Selling_Price']

X
y

# Encoding Categorical variable
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

ct = ColumnTransformer(
    transformers=[
        ('encoder', OneHotEncoder(sparse_output=False, handle_unknown='ignore'), [0])
    ],
    remainder='passthrough'
)

X = ct.fit_transform(X)

X

# Splitting the dataset into Training and Test
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)

# Training the Multiple Linear Regression model
from sklearn.linear_model import LinearRegression

regressor = LinearRegression()

regressor.fit(X_train, y_train)

y_pred = regressor.predict(X_test)

y_pred

# Checking accuracy
regressor.score(X,y)

# Save encoder + model together
pickle.dump((ct, regressor), open("model.pkl", "wb"))