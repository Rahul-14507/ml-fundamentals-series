import numpy as np
import pandas as pd

np.random.seed(42)
n = 200

temperature   = np.random.uniform(15, 45, n)
day_of_week   = np.random.randint(1, 8, n)
cricket_match = np.random.randint(0, 2, n)
competitor    = np.random.randint(0, 2, n)

sales = (
    8 * temperature +
    15 * day_of_week +
    120 * cricket_match +
    -80 * competitor +
    200 +
    np.random.normal(0, 30, n)
).round(2)

df = pd.DataFrame({
    'temperature': temperature.round(1),
    'day_of_week': day_of_week,
    'cricket_match': cricket_match,
    'competitor_discount': competitor,
    'sales': sales
})

df.to_csv('cooldrink_sales.csv', index=False)
print("Done. Dataset saved.")