import numpy as np

np.random.seed(7)

def tanh(x):
    return np.tanh(x)

x = np.array([0.8, 0.3])

W1 = np.random.uniform(-0.5, 0.5, (2, 2))
W2 = np.random.uniform(-0.5, 0.5, (2, 1))

b1 = 0.4
b2 = 0.6

z1 = np.dot(x, W1) + b1
a1 = tanh(z1)

z2 = np.dot(a1, W2) + b2
output = tanh(z2)

print(W1)
print(W2)
print(a1)
print(output)