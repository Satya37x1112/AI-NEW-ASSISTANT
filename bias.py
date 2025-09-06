import pandas as pd
data = {
    "Gender": ["Male", "Female", "Male", "Female", "Female", "Male","Female","Male","Female","Male"],
    "Hired":  [1,1,1,1,1,1,1,1,0,1] 
}
df = pd.DataFrame(data)
hiring_rate = df.groupby("Gender")["Hired"].mean()
print("Hiring rate by gender:\n", hiring_rate)