
import pandas as pd
import random

# Setting up the data structure 
data = {
    'ID': [100 + i for i in range(1, 41)],  # IDs from 101 to 140
    'Prix': [round(random.uniform(10.0, 150.0), 2) for _ in range(40)], # Random prices between 10 and 150
    'Quantite': [random.randint(1, 20) for _ in range(40)],             # Random quantities between 1 and 20
    'Remise': [random.choice([0, 5, 10, 15, 20]) for _ in range(40)]    # Random discount percentages 
}

# Creating the DataFrame
df = pd.DataFrame(data)

# Exporting to the file required for your project 
df.to_csv('ventes2.csv', index=False)

print("Success! 'ventes.csv' with 40 rows has been created.")
