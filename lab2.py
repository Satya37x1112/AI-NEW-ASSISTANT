# Simple rule-based AI example

symptom = input("Enter main symptom (fever/cough/headache): ").lower()

if symptom == "fever":
    print("Possible causes: Flu, Infection, COVID-19")
elif symptom == "cough":
    print("Possible causes: Cold, Bronchitis, Asthma")
elif symptom == "headache":
    print("Possible causes: Migraine, Dehydration, Stress")
else:
    print("Symptom not recognized. Consult a doctor.")