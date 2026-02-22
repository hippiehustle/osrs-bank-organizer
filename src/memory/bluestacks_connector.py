"""BlueStacks process connection and management"""

import psutil
import pymem
import time
from typing import Optional
from ..utils.logger import Logger


class BlueStacksConnector:
    """Handles connection to BlueStacks process"""

    def __init__(self, process_name: str = "HD-Player.exe", timeout: int = 30):
        """
        Initialize BlueStacks connector

        Args:
            process_name: Name of BlueStacks process
            timeout: Seconds to wait for process detection
        """
        self.process_name = process_name
        self.timeout = timeout
        self.process: Optional[pymem.Pymem] = None
        self.pid: Optional[int] = None
        self.logger = Logger("BlueStacksConnector")

    def connect(self) -> bool:
        """
        Connect to BlueStacks process

        Returns:
            True if connection successful, False otherwise
        """
        self.logger.info(f"Searching for BlueStacks process: {self.process_name}")

        start_time = time.time()
        while time.time() - start_time < self.timeout:
            # Search for BlueStacks process
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    if proc.info['name'] == self.process_name:
                        self.pid = proc.info['pid']
                        self.logger.info(f"Found BlueStacks process (PID: {self.pid})")

                        # Attach to process
                        try:
                            self.process = pymem.Pymem()
                            self.process.open_process_from_id(self.pid)
                            self.logger.success(f"Connected to BlueStacks process")
                            return True
                        except Exception as e:
                            self.logger.error(f"Failed to attach to process: {e}")
                            return False

                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue

            time.sleep(1)

        self.logger.error(f"Timeout: Could not find BlueStacks process after {self.timeout}s")
        return False

    def disconnect(self):
        """Disconnect from process"""
        if self.process:
            try:
                self.process.close_process()
                self.logger.info("Disconnected from BlueStacks")
            except Exception as e:
                self.logger.error(f"Error disconnecting: {e}")
            finally:
                self.process = None
                self.pid = None

    def is_connected(self) -> bool:
        """
        Check if still connected to process

        Returns:
            True if connected and process alive, False otherwise
        """
        if not self.process or not self.pid:
            return False

        try:
            proc = psutil.Process(self.pid)
            return proc.is_running()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return False

    def get_base_address(self) -> Optional[int]:
        """
        Get base address of main module

        Returns:
            Base address or None if not available
        """
        if not self.process:
            return None

        try:
            return self.process.base_address
        except Exception as e:
            self.logger.error(f"Error getting base address: {e}")
            return None

    def __enter__(self):
        """Context manager entry"""
        if not self.connect():
            raise ConnectionError("Failed to connect to BlueStacks")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.disconnect()
