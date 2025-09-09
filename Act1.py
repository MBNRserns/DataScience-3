#Pandas
import pandas as pd

df=pd.DataFrame({
    "Name" : ["Bob", "James", "Aiden", "Curtis", "Jules", "Luis"],
    "Age" : [16, 17, 15, 16, 15, 15],
    "City" : ["London", "Madrid", "Amsterdam", "Rotterdam", "Amstelveen", "Leon"],
    })

#head mentions by default 5
print(df.head(6))
print()
#shape says how many rows and columns
print(df.shape)
print()
#info gives more information
print(df.info())
print()
# describe gives only the numerical value and describes it
print(df.describe())
print()

print(df["Name"])
print()
print(df["Age"])
print()
print(df["Age"].max())
print()
print("__________________________________________________________")
print()


data = pd.read_csv("titanic.csv")

print(data.head())
print()
print(data.shape)
print()
print(data.info())
print()
print(data.describe())
print()
nameNage = data[["Name", "Age"]]
print(nameNage.head(10))

adult = data[data["Age"] > 18]
print(adult.head())
print(adult.shape)
print()

class2And3 = data[data["Pclass"].isin([2,3])]
print(class2And3[["Name","Pclass"]].head(20))
print()
print()
#______________________________________
# | is or operator, & is and operator

class2And3 = data[(data[("Pclass")] == 2) | (data["Pclass"]==3)]
print(class2And3[["Name","Pclass"]].head(20))
print()
print()

class2And3 = data[(data[("Pclass")] == 2) & (data["Pclass"]==3)]
print(class2And3[["Name","Pclass"]].head(20))
print()
print()

#Mean fare of Male travelling in Pclass 1

MalesinFist = data[(data["Sex"] == "male") & (data["Pclass"]==1)]
print(MalesinFist["Fare"].mean())
