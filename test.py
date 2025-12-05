import numpy as np

a = np.arange(15).reshape(3, 5)
b = np.zeros(20, dtype=np.int16)
c = np.empty(6)
d = np.linspace(2, 12.5, 5)
e = np.ones((3, 3))
f = np.full((3, 5), 7)
i = np.eye(5, 4)
h = np.identity(4)
j = np.logspace(0, 3, 4)
k = np.arange(5)
pi = 3.14159265359
l = np.linspace(0, pi, 3)
m = np.ones(3)

# pad = np.arange((5, 5))
pad = np.pad(a, pad_width=1, mode='reflect', reflect_type='odd')

test_diag = np.arange(12).reshape(3, 4)
# diag = np.diag(test_diag)

# test_shape = np.zeros((6, 7, 8), dtype=int)
# print(np.unravel_index(99, (6, 7, 8)))    

print(a)