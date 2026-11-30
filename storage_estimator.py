print("----- Storage Estimator -----")

student_name = input("Enter your full name: ")
file_count = int(input("Enter the number of files: "))
average_size_mb = float(input("Enter the average file size in MB: "))
upload_speed_mbps = float(input("Enter the upload speed in Mbps: "))

total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

print("Student Name:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)


