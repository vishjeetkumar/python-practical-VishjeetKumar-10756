# Name: vishjeet kumar
# Roll Number: RU-25-10756
# Unit: 4 | Question: 4.3
import numpy as np

# Simulated daily sales for four stores.
rng = np.random.default_rng(42)
data = rng.integers(100, 1000, 120).astype(float)
sales = data.reshape(30, 4)
weekly = sales.reshape(3, 10, 4)
print('Matrix shape:', sales.shape)
print('Weekly view shape:', weekly.shape)
for axis, label in [(1, 'Daily'), (0, 'Store-wise')]:
    print(label, 'sum:', sales.sum(axis=axis))
    print(label, 'mean:', sales.mean(axis=axis))
    print(label, 'std:', sales.std(axis=axis).round(2))
    print(label, 'argmax:', sales.argmax(axis=axis))
print('First 10-day block:\n', weekly[0])
print('Store 2, first 10 days:', sales[:10, 1])
limit = np.percentile(sales, 90)
print('90th percentile:', limit)
print('Outliers:', sales[sales > limit])
print('Sales with 5% tax:\n', (sales * np.array([1.05] * 4)).round(2))
# Simulate invalid entries and replace with column medians.
sales[0, 0], sales[1, 1] = -1, np.nan
mask = ~np.isfinite(sales) | (sales < 0)
medians = np.ma.median(np.ma.array(sales, mask=mask), axis=0)
sales[mask] = np.broadcast_to(medians, sales.shape)[mask]
print('Cleaned matrix:\n', sales)
assert sales.shape == (30, 4) and np.isfinite(sales).all() and (sales >= 0).all()
