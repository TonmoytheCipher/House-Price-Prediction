import pandas as pd
import numpy as np

df = pd.read_csv('house_data.csv')

features = list(df.drop(columns='price_thousands').columns)
print(features)
X = df[features].values
y = df['price_thousands'].values

print(X.min(axis = 0))
print(X.max(axis = 0))

# print(X.shape)
# print(Y.shape)
# #checking
# print("Range = ", np.max(X, axis=0) - np.min(X, axis=0))
# print("Price range: ", np.max(Y) - np.min(Y))

#z score normalization
# mu = np.mean(X, axis =0)
# st = np.std(X, axis = 0)
# X_norm = (X-mu)/st 

# print("Range ", np.max(X_norm, axis=0) - np.min(X_norm, axis=0))
# y = Y.flatten() 
# w = np.zeros(X_norm.shape[1])
# b = 0.0

# x = X_norm[0]
# print("Prediction = ", np.dot(X_norm,w)+b )
def compute_cost(X,y,w,b):
    m = X.shape[0]
    y1 = np.dot(X,w) + b
    j_wb = (np.sum((y1 - y)**2))/(2*m)
    return j_wb
# print(compute_cost(X_norm, y , w,b))
# print(np.sum(y**2) / (2 * len(y))) 

def compute_gradient(X,y,w,b):
    m = X.shape[0]
    err = np.dot(X,w) + b - y;
    dj_dw = (np.dot(X.T,err))/m
    dj_db = np.sum(err)/m
    return dj_dw,dj_db


# print(dj_dw.shape, dj_db)
def gradient_descent(X, y,w,b,a,itr):
    for i in range(itr):
        dj_dw, dj_db=compute_gradient(X,y,w,b)
        w = w - a*dj_dw
        b = b - a*dj_db
        if(i % 100 == 0):
            print(f"Iteration {i}: cost = {compute_cost(X, y, w, b):.2f}")
    return w,b
def evaluate(X, y, w, b):
    y_pred = np.dot(X, w) + b
    mae = np.mean(np.abs(y_pred- y))
    rmse = np.sqrt(np.mean((y_pred - y)**2))
    ss_res = np.sum((y-y_pred)**2)
    ss_tot = np.sum((y- np.mean(y))**2)
    r_2 = 1 - (ss_res/ss_tot)
    print("MAE  =", mae)
    print("RMSE =", rmse)
    print("R^2  =", r_2)

# w_final, b_final = gradient_descent(X_norm, y, w, b, 0.01, 1000)
# # print("w =", w_final)
# # print("b =", b_final)
# print("final cost =", compute_cost(X_norm, y, w_final, b_final))

# y_pred = np.dot(X_norm, w_final) + b_final

# print("Prediction = (y_pred)")
# print("Mean = " np.mean(y_pred))
# mae = np.mean(np.abs(y_pred- y))
# rmse = np.sqrt(np.mean((y_pred - y)**2))

# ss_res = np.sum((y-y_pred)**2)
# ss_tot = np.sum((y- np.mean(y))**2)
# r_2 = 1 - (ss_res/ss_tot)

# print("MAE  =", mae)
# print("RMSE =", rmse)
# print("R^2  =", r_2)



# print("  Model evaluation:  ")
# evaluate(X_norm, y, w_final, b_final)

np.random.seed(42)
idx = np.random.permutation(len(X))
train_idx = idx[:80]
test_idx = idx[80:]

X_train, y_train = X[train_idx], y[train_idx]
X_test, y_test = X[test_idx], y[test_idx]


mu = np.mean(X_train, axis =0)
st = np.std(X_train, axis = 0)
X_train_norm = (X_train-mu)/st 
X_test_norm = (X_test-mu)/st
# y = y_train.flatten() 
w = np.zeros(X_train_norm.shape[1])
b = 0.0



w_final, b_final = gradient_descent(X_train_norm, y_train, w, b, 0.01, 1000)
print("final cost =", compute_cost(X_train_norm, y_train, w_final, b_final))

print(" Train Data Result :   ")
evaluate(X_train_norm, y_train, w_final, b_final)


print("Test data Result :  ")
evaluate(X_test_norm, y_test, w_final, b_final)

def predict(size_sqft, bedrooms, floors, age,mu,st,w_final,b_final):
    x = np.array([[size_sqft,bedrooms,floors,age]])
    x_norm = (x-mu)/st
    return np.dot(x_norm,w_final) + b_final

pred = predict(960,3,1,51,mu,st,w_final,b_final)
print(f"Predicted house price is {pred[0]:0.3f} thousand")

np.savez('model_params.npz', w=w_final,b=b_final,mu=mu,st=st,
         features=np.array(features),
        lo=X.min(axis=0),hi=X.max(axis=0))

