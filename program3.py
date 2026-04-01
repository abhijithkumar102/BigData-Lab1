import matplotlib.pyplot as plt
import pandas as pd

# Constants
TOTAL_DATA_TB = 250
NUM_SERVERS_TRADITIONAL = 1
NUM_SERVERS_BIG_DATA = 5
SPEED_MB_PER_SEC = 125  # 1 Gbps ≈ 125 MB/s
TB_TO_MB = 1024 * 1024

# Function to calculate time in days
def calculate_time_days(num_servers, total_data_tb, speed_mb_s):
    total_data_mb = total_data_tb * TB_TO_MB
    effective_speed = speed_mb_s * num_servers
    time_seconds = total_data_mb / effective_speed
    return time_seconds / (60 * 60 * 24)

# Calculations
days_traditional = calculate_time_days(NUM_SERVERS_TRADITIONAL, TOTAL_DATA_TB, SPEED_MB_PER_SEC)
days_big_data = calculate_time_days(NUM_SERVERS_BIG_DATA, TOTAL_DATA_TB, SPEED_MB_PER_SEC)

# Create DataFrame
data = {
    'Approach': ['Traditional', 'Big Data'],
    'Transfer Time (Days)': [round(days_traditional, 2), round(days_big_data, 2)]
}
df = pd.DataFrame(data)

# Print table
print(df)

# Plot graph
plt.figure(figsize=(8, 5))
bars = plt.bar(df['Approach'], df['Transfer Time (Days)'])

plt.title("Data Transfer Comparison (250 TB)")
plt.ylabel("Time (Days)")
plt.xlabel("Approach")
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Add values on bars
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval, f'{yval}', ha='center')

plt.show()