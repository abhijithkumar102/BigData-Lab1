def simulate_transfer():
    # Constants
    total_data_tb = 250
    server_capacity_tb = 4   # (not directly used but part of question)
    speed_gbps = 1           # 1 Gigabit per second

    # Convert speed → MB/s (1 Gbps = 125 MB/s)
    speed_mb_s = (speed_gbps * 1024) / 8

    # Convert TB → MB
    total_data_mb = total_data_tb * 1024 * 1024

    # Function to calculate time in days
    def get_time_days(num_servers):
        effective_speed = speed_mb_s * num_servers
        seconds = total_data_mb / effective_speed
        return seconds / (60 * 60 * 24)

    # Calculations
    time_traditional = get_time_days(1)
    time_big_data = get_time_days(5)

    # Output
    print("--- Transfer Results (250 TB) ---")
    print(f"Traditional (1 Server): {time_traditional:.2f} Days")
    print(f"Big Data (5 Servers):   {time_big_data:.2f} Days")
    print(f"Time Saved: {time_traditional - time_big_data:.2f} Days")


# Run
if __name__ == "__main__":
    simulate_transfer()