
print("CAMPUS COMPUTER LAB BACKUP ESTIMATOR")

num_files = int(input("Enter number of files: "))

total_size = 0

for i in range(num_files):
    size = float(input("Enter file size in MB: "))

    if size <= 0:
        print("Invalid file size. Size must be positive.")
        exit()

    total_size = total_size + size

storage_gb = float(input("Enter available storage in GB: "))
speed = float(input("Enter backup speed in Mbps: "))

if storage_gb <= 0 or speed <= 0:
    print("Invalid storage or speed.")
    exit()

available_mb = storage_gb * 1024

print("\n----- BACKUP REPORT -----")
print("Total file size:", total_size, "MB")
print("Available storage:", available_mb, "MB")

if total_size <= available_mb:
    print("Backup Status: Backup fits in available storage.")

    time_seconds = (total_size * 8) / speed

    print("Estimated backup time:", time_seconds, "seconds")

    copies = int(input("How many backup copies do you want? "))

    if copies <= 0:
        print("Invalid number of copies.")
    else:
        total_backup = total_size * copies
        print("Total size for all copies:", total_backup, "MB")

        if total_backup > available_mb:
            print("Warning: All copies will not fit.")
        else:
            print("All backup copies will fit.")

else:
    print("Backup Status: Not enough storage.")
