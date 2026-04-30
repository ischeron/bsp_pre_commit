

# pre-commit run --all-files

import os,sys
import pandas as pd



def calc(x,y ):
  if(x>0):
                    print( "positive")
  else:
     print("negativ" )
                 return x+y

def unused_function(a,b):
    c=a+b
    return c

                      df=pd.DataFrame( {"a":[1,2,3],"b":[4,5,6]})
df["c"]=df["a"]+df["b"]
print( df )