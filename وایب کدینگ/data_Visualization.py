import pandas as pd
import matplotlib.pyplot as plt

# داده نمونه – هزینه‌های ماهانه
data = {
    "Month": ["Farvardin","Ordibehesht","Khordad","Tir","Mordad"],
    "Food": [2.5, 3.0, 2.8, 3.2, 3.5],
    "Transportation": [1.0, 1.2, 1.1, 1.5, 1.4],
    "Entertainment": [0.8, 1.0, 0.7, 1.3, 1.1],
}
df = pd.DataFrame(data)

df.set_index("Month").plot(kind="bar", stacked=True, figsize=(8,5))
plt.title("📊Monthly Costs ")
plt.ylabel("Million Toman")
plt.legend(title="Category")
plt.tight_layout()
plt.show()
