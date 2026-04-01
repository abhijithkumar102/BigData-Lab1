def calculate_transfer_time():
    total_data_tb = 250
    num_servers = 5
    transfer_speed_mbs = 100

    total_data_mb = total_data_tb * 1_000_000

    time_trad = total_data_mb / transfer_speed_mbs
    days_trad = time_trad / (3600 * 24)

    data_per_server = total_data_mb / num_servers
    time_big = data_per_server / transfer_speed_mbs
    days_big = time_big / (3600 * 24)

    efficiency = ((days_trad - days_big) / days_trad) * 100

    print("Traditional:", round(days_trad, 2), "Days")
    print("Big Data:", round(days_big, 2), "Days")
    print("Efficiency Gain:", round(efficiency, 2), "%")


if __name__ == "__main__":
    calculate_transfer_time()