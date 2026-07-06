import numpy as np
import pandas as pd

# Set seed so the dataset is reproducible
np.random.seed(42)

total_records = 10000

# Generate feature values
memory_usage = np.random.randint(20, 101, total_records)
disk_io = np.random.randint(50, 501, total_records)
network_latency = np.random.randint(5, 201, total_records)
error_logs = np.random.randint(0, 11, total_records)
application_crash_logs = np.random.randint(0, 6, total_records)
historical_maintenance_records = np.random.randint(1, 366, total_records)

server_failure = []

for i in range(total_records):

    risk_score = 0

    if memory_usage[i] >= 85:
        risk_score += 1

    if disk_io[i] >= 350:
        risk_score += 1

    if network_latency[i] >= 120:
        risk_score += 1

    if error_logs[i] >= 6:
        risk_score += 1

    if application_crash_logs[i] >= 3:
        risk_score += 1

    if historical_maintenance_records[i] >= 180:
        risk_score += 1

    if risk_score >= 3:
        server_failure.append(1)
    else:
        server_failure.append(0)

server_data = pd.DataFrame({
    "Memory_Usage": memory_usage,
    "Disk_IO": disk_io,
    "Network_Latency": network_latency,
    "Error_Logs": error_logs,
    "Application_Crash_Logs": application_crash_logs,
    "Historical_Maintenance_Records": historical_maintenance_records,
    "Server_Failure": server_failure
})

server_data.to_csv("data/server_logs_10000.csv", index=False)

print("Dataset generated successfully!")
print("\nFirst five rows:\n")
print(server_data.head())

print("\nDataset Shape:", server_data.shape)
