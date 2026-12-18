import numpy as np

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