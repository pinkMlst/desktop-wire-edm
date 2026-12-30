import pickle, numpy as np
M = pickle.load(open("project files","rb"))
for n in sorted(M): print(n, np.round(M[n].bounds,2).tolist())
