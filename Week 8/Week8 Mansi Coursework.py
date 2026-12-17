from random import *
goodplace = ['Chidi', 'Eleanor', 'Tahani', 'Jason', 'Janet', 'Michael', 'Derek']
shuffle(goodplace)
goodplace.insert(6, "and")
print(", ".join(goodplace) + ".")
