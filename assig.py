import numpy as np

x = np.array([0.6, 0.1])

W1 = np.random.uniform(-0.5, 0.5, (2, 2)) 
W2 = np.random.uniform(-0.5, 0.5, (2, 1))  

b1 = 0.5
b2 = 0.7

def tanh(x):
    return np.tanh(x)

z1 = np.dot(x, W1) + b1
a1 = tanh(z1)

z2 = np.dot(a1, W2) + b2
output = tanh(z2)

print("Network Output:")
print(output)