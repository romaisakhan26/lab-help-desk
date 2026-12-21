"""Backup estimator for the campus computer lab.
1 GB = 1024 MB; time in seconds = (total MB * 8) / speed in Mbps.
Own feature: number of backup copies + low-space warning.
"""


def read_positive_number(prompt, whole=False):
    """Keep asking until the user enters a number greater than zero."""
    while True:
        text = input(prompt)
        try:
            value = int(text) if whole else float(text)
        except ValueError:
            print("Invalid input: please enter a number.")
            continue
        if value <= 0:
            print("Invalid input: value must be greater than zero.")
        else:
            return value


def format_time(seconds):
    minutes, secs = divmod(int(round(seconds)), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours} h {minutes} min {secs} s"


def main():
    print("=== Lab Backup Estimator ===")
    count = read_positive_number("Number of files: ", whole=True)

    total_mb = 0
    for i in range(1, count + 1):
        total_mb += read_positive_number(f"Size of file {i} in MB: ")

    storage_gb = read_positive_number("Available storage in GB: ")
    speed_mbps = read_positive_number("Backup speed in Mbps: ")
    copies = read_positive_number("Number of backup copies: ", whole=True)  # own feature

    needed_mb = total_mb * copies
    storage_mb = storage_gb * 1024
    seconds = (needed_mb * 8) / speed_mbps

    print()
    print(f"Total size of files: {total_mb:.2f} MB ({total_mb / 1024:.3f} GB)")
    print(f"Total for {copies} copy/copies: {needed_mb:.2f} MB")
    print(f"Estimated time: {seconds:.1f} seconds ({format_time(seconds)})")

    if needed_mb <= storage_mb:
        print("Result: the backup FITS in the available storage.")
        remaining = storage_mb - needed_mb
        if remaining < 0.10 * storage_mb:  # own feature: low-space warning
            print("Warning: less than 10% of storage will remain.")
    else:
        shortfall = needed_mb - storage_mb
        print(f"Result: the backup does NOT fit. Short by {shortfall:.2f} MB.")


main()