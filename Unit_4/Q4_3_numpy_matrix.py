# Name: Abhishek Yadav
# Roll Number: 10063
# Unit: 4
# Question Number: 4.3
# NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

def main():
    np.random.seed(42)
    # 120 simulated daily values for 4 stores/cities across 30 days.
    raw = np.random.randint(100, 1000, size=120).astype(float)
    data = raw.reshape(30, 4)
    weekly_view = data.reshape(3, 10, 4)

    # Add one invalid value to demonstrate masked-median replacement.
    data[0, 0] = np.nan
    valid = np.ma.masked_invalid(data)
    column_medians = np.ma.median(valid, axis=0).filled(0)
    rows, cols = np.where(np.isnan(data))
    data[rows, cols] = column_medians[cols]

    print("30-day data matrix (30 x 4):\n", data)
    print("\nWeekly view shape:", weekly_view.shape)
    print("Row-wise totals (first 5 days):", np.sum(data, axis=1)[:5])
    print("Row-wise means (first 5 days):", np.mean(data, axis=1)[:5])
    print("Column-wise totals:", np.sum(data, axis=0))
    print("Column-wise means:", np.mean(data, axis=0))
    print("Column-wise standard deviation:", np.std(data, axis=0))
    print("Highest-value store index for each day:", np.argmax(data, axis=1))

    print("\nWeek 1, all stores:\n", weekly_view[0])
    print("First 5 days, Store 2:", data[:5, 1])

    threshold = np.percentile(data, 90)
    outliers = data[data > threshold]
    print(f"\n90th percentile threshold: {threshold:.2f}")
    print("Outliers above 90th percentile:", outliers)

    # Broadcasting: calculate each store's percentage contribution per day.
    daily_totals = data.sum(axis=1, keepdims=True)
    percentage_share = np.divide(data, daily_totals, out=np.zeros_like(data),
                                 where=daily_totals != 0) * 100
    print("\nPercentage share matrix (first 5 days):\n", np.round(percentage_share[:5], 2))

    # Example tax conversion using broadcasting.
    tax_rates = np.array([0.05, 0.08, 0.10, 0.12])
    values_with_tax = data * (1 + tax_rates)
    print("\nValues with store-specific tax (first 5 days):\n", np.round(values_with_tax[:5], 2))
    print("Invalid values replaced using column medians:", column_medians)

if __name__ == "__main__":
    main()
