"""Memory reading and writing operations"""

import struct
import time
from typing import Optional, List, Any
from .bluestacks_connector import BlueStacksConnector
from ..utils.logger import Logger


class MemoryReader:
    """Handles memory read/write operations"""

    def __init__(self, connector: BlueStacksConnector, config: dict):
        """
        Initialize memory reader

        Args:
            connector: BlueStacks connector instance
            config: Memory configuration from config.yaml
        """
        self.connector = connector
        self.config = config
        self.logger = Logger("MemoryReader")
        self.read_delay = config.get('read_delay', 0.01)
        self.write_delay = config.get('write_delay', 0.05)
        self.verify_writes = config.get('verify_writes', True)

    def read_int(self, address: int, size: int = 4) -> Optional[int]:
        """
        Read integer from memory

        Args:
            address: Memory address to read from
            size: Size in bytes (1, 2, 4, or 8)

        Returns:
            Integer value or None on failure
        """
        if not self.connector.is_connected():
            self.logger.error("Not connected to process")
            return None

        try:
            if size == 1:
                value = self.connector.process.read_uchar(address)
            elif size == 2:
                value = self.connector.process.read_ushort(address)
            elif size == 4:
                value = self.connector.process.read_uint(address)
            elif size == 8:
                value = self.connector.process.read_ulonglong(address)
            else:
                raise ValueError(f"Invalid size: {size}")

            time.sleep(self.read_delay)
            return value

        except Exception as e:
            self.logger.error(f"Failed to read int at 0x{address:X}: {e}")
            return None

    def read_float(self, address: int) -> Optional[float]:
        """
        Read float from memory

        Args:
            address: Memory address to read from

        Returns:
            Float value or None on failure
        """
        if not self.connector.is_connected():
            self.logger.error("Not connected to process")
            return None

        try:
            value = self.connector.process.read_float(address)
            time.sleep(self.read_delay)
            return value
        except Exception as e:
            self.logger.error(f"Failed to read float at 0x{address:X}: {e}")
            return None

    def read_string(self, address: int, max_length: int = 256) -> Optional[str]:
        """
        Read string from memory

        Args:
            address: Memory address to read from
            max_length: Maximum string length

        Returns:
            String value or None on failure
        """
        if not self.connector.is_connected():
            self.logger.error("Not connected to process")
            return None

        try:
            value = self.connector.process.read_string(address, max_length)
            time.sleep(self.read_delay)
            return value
        except Exception as e:
            self.logger.error(f"Failed to read string at 0x{address:X}: {e}")
            return None

    def read_bytes(self, address: int, size: int) -> Optional[bytes]:
        """
        Read raw bytes from memory

        Args:
            address: Memory address to read from
            size: Number of bytes to read

        Returns:
            Bytes or None on failure
        """
        if not self.connector.is_connected():
            self.logger.error("Not connected to process")
            return None

        try:
            value = self.connector.process.read_bytes(address, size)
            time.sleep(self.read_delay)
            return value
        except Exception as e:
            self.logger.error(f"Failed to read {size} bytes at 0x{address:X}: {e}")
            return None

    def write_int(self, address: int, value: int, size: int = 4) -> bool:
        """
        Write integer to memory

        Args:
            address: Memory address to write to
            value: Integer value to write
            size: Size in bytes (1, 2, 4, or 8)

        Returns:
            True if write successful, False otherwise
        """
        if not self.connector.is_connected():
            self.logger.error("Not connected to process")
            return False

        try:
            if size == 1:
                self.connector.process.write_uchar(address, value)
            elif size == 2:
                self.connector.process.write_ushort(address, value)
            elif size == 4:
                self.connector.process.write_uint(address, value)
            elif size == 8:
                self.connector.process.write_ulonglong(address, value)
            else:
                raise ValueError(f"Invalid size: {size}")

            time.sleep(self.write_delay)

            # Verify write if enabled
            if self.verify_writes:
                read_value = self.read_int(address, size)
                if read_value != value:
                    self.logger.error(f"Write verification failed at 0x{address:X}")
                    return False

            return True

        except Exception as e:
            self.logger.error(f"Failed to write int at 0x{address:X}: {e}")
            return False

    def write_float(self, address: int, value: float) -> bool:
        """
        Write float to memory

        Args:
            address: Memory address to write to
            value: Float value to write

        Returns:
            True if write successful, False otherwise
        """
        if not self.connector.is_connected():
            self.logger.error("Not connected to process")
            return False

        try:
            self.connector.process.write_float(address, value)
            time.sleep(self.write_delay)

            if self.verify_writes:
                read_value = self.read_float(address)
                if abs(read_value - value) > 0.0001:
                    self.logger.error(f"Write verification failed at 0x{address:X}")
                    return False

            return True

        except Exception as e:
            self.logger.error(f"Failed to write float at 0x{address:X}: {e}")
            return False

    def write_bytes(self, address: int, value: bytes) -> bool:
        """
        Write raw bytes to memory

        Args:
            address: Memory address to write to
            value: Bytes to write

        Returns:
            True if write successful, False otherwise
        """
        if not self.connector.is_connected():
            self.logger.error("Not connected to process")
            return False

        try:
            self.connector.process.write_bytes(address, value, len(value))
            time.sleep(self.write_delay)

            if self.verify_writes:
                read_value = self.read_bytes(address, len(value))
                if read_value != value:
                    self.logger.error(f"Write verification failed at 0x{address:X}")
                    return False

            return True

        except Exception as e:
            self.logger.error(f"Failed to write bytes at 0x{address:X}: {e}")
            return False

    def scan_pattern(self, pattern: bytes, return_multiple: bool = False) -> Optional[List[int]]:
        """
        Scan memory for byte pattern

        Args:
            pattern: Byte pattern to search for
            return_multiple: If True, return all matches; if False, return first match

        Returns:
            List of addresses or None if not found
        """
        if not self.connector.is_connected():
            self.logger.error("Not connected to process")
            return None

        try:
            self.logger.info(f"Scanning for pattern: {pattern.hex()}")
            addresses = []

            # This is a simplified pattern scan
            # For production, you'd want to use more sophisticated scanning
            module = self.connector.process.process_base

            # Note: pymem's pattern_scan_module might need adjustments
            # This is a placeholder for the actual implementation
            result = pymem.pattern.pattern_scan_module(
                self.connector.process.process_handle,
                module,
                pattern
            )

            if result:
                addresses.append(result)
                self.logger.success(f"Found pattern at 0x{result:X}")

            return addresses if addresses else None

        except Exception as e:
            self.logger.error(f"Pattern scan failed: {e}")
            return None
