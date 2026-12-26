
import pytest

from app import (
    calculate_disk_usage,
    check_service_status,
    calculate_backup_size
)


# Test 1: Normal disk usage calculation
def test_disk_usage():
    assert calculate_disk_usage(50, 100) == 50


# Test 2: Zero used disk space
def test_zero_disk_usage():
    assert calculate_disk_usage(0, 100) == 0


# Test 3: Invalid total disk space
def test_invalid_disk_total():
    with pytest.raises(ValueError):
        calculate_disk_usage(50, 0)


# Test 4: Service running status
def test_service_running():
    assert check_service_status("running") is True


# Test 5: Service stopped status
def test_service_stopped():
    assert check_service_status("stopped") is False


# Test 6: Backup size calculation
def test_backup_size():
    assert calculate_backup_size([10, 20, 30]) == 60


# Test 7: Invalid backup size
def test_invalid_backup_size():
    with pytest.raises(ValueError):
        calculate_backup_size([10, -5, 20])
