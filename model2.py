import pandas as pd
import numpy as np
from linear_regression import compute_cost,compute_gradient, gradient_descent, evaluate
df = pd.read_csv('housing.csv')
# print(df.shape)

for col in df.columns:
    if df[col].isin(['yes', 'no']).any():
        df[col] = df[col].map({'yes': 1, 'no': 0})

df = pd.get_dummies(df, columns=['furnishingstatus'],drop_first=True ,dtype=int)
# print(df.shape)

# pd.set_option('display.max_columns', None)
# print(df.head())

features = list(df.drop(columns='price').columns)
X = df[features].values
y = df['price'].values/1000

# print(X.shape,y.shape)
# print(features)
np.random.seed(42)
idx = np.random.permutation(len(X))
split = int(0.8*len(X))
train_idx = idx[:split]
test_idx = idx[split:]
X_train,y_train = X[train_idx],y[train_idx]
X_test,y_test = X[test_idx],y[test_idx]

mu = np.mean(X_train,axis= 0)
st = np.std(X_train,axis=0)
X_train_norm = (X_train - mu)/st
X_test_norm = (X_test - mu)/st
print(X_train.shape, X_test.shape, X_train_norm.shape, X_test_norm.shape)

w = np.zeros(X_train.shape[1])
b = 0.0
w_final,b_final = gradient_descent(X_train_norm,y_train,w,b,0.01,10000)
print("training data evaluation = ")
evaluate(X_train_norm, y_train,w_final,b_final)
print("test data evaluation = ")
evaluate(X_test_norm, y_test,w_final,b_final)


np.savez('model2_params.npz',
         w=w_final, b=b_final, mu=mu, st=st,
         features=np.array(features),
         lo=X_train.min(axis=0), hi=X_train.max(axis=0))