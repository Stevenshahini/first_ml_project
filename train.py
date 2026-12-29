import numpy as  np
from sklearn.linear_model import LinearRegression






model = LinearRegression ()
model.fit (x,y)


print ("model slope :" , model.coef_[0] )
print ("model intercept:" , model.intercept_ )
print ("prediction for six hours :" , model.predict([[6]])[0] )
