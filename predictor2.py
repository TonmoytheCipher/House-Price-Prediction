import numpy as np

params=np.load('model2_params.npz')

print(params['features'])
print(params['mu'])
print(params['st'])
print(params['lo'])
print(params['hi'])