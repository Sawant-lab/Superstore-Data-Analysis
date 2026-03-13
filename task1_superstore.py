import pandas as pd
import numpy as np

## CSV Dataset Load 
df = pd.read_csv("C:/Users/sawan/Downloads/archive/Superstore-Sales.csv",encoding='latin1')
print (df.head())


# Dataset Structure(how many Row And Columns)
print(df.shape)  
print(df.columns)


#  Dataset Info
print (df.info()) #which is data type and which is null valus


#  Statistic
print (df.describe()) #Statistic: maen , min,max,standard deviation


#  missing values check
print(df.isnull().sum()) 
df = df.fillna(0)


#  Duplicate Rows check
print(df.duplicated().sum()) 
df = df.drop_duplicates() # Remove Duplicates values



#   column name clean 
df.columns = df.columns.str.strip() 



# Clean Dataset Save
df.to_csv("cleaned_superstore.csv", index= False)






