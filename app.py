
def calculate_disk_usage(used, total):
    """Calculate disk usage as a percentage."""
    if total <= 0:
        raise ValueError("Total disk space must be positive")

    if used < 0 or used > total:
        raise ValueError("Used space must be between 0 and total")

    return (used / total) * 100


def check_service_status(status):
    """Check whether a service is running."""
    return status.lower() == "running"


def calculate_backup_size(file_sizes):
    """Calculate the total size of backup files."""
    if any(size < 0 for size in file_sizes):
        raise ValueError("File sizes cannot be negative")

    return sum(file_sizes)
