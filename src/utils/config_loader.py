"""Configuration file loader and manager"""

import yaml
from pathlib import Path
from typing import Any, Dict, Optional
from .logger import Logger


class ConfigLoader:
    """Loads and manages configuration from YAML files"""

    def __init__(self, config_path: Optional[Path] = None):
        """
        Initialize config loader

        Args:
            config_path: Path to configuration file
        """
        self.logger = Logger("ConfigLoader")
        self.config: Dict[str, Any] = {}

        if config_path:
            self.load(config_path)

    def load(self, config_path: Path) -> bool:
        """
        Load configuration from YAML file

        Args:
            config_path: Path to config file

        Returns:
            True if successful, False otherwise
        """
        if not config_path.exists():
            self.logger.error(f"Config file not found: {config_path}")
            return False

        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                self.config = yaml.safe_load(f) or {}

            self.logger.success(f"Loaded configuration from {config_path}")
            return True

        except yaml.YAMLError as e:
            self.logger.error(f"Failed to parse YAML: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Failed to load config: {e}")
            return False

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value

        Args:
            key: Configuration key (supports dot notation, e.g. 'memory.read_delay')
            default: Default value if key not found

        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        value = self.config

        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default

        return value if value is not None else default

    def set(self, key: str, value: Any):
        """
        Set configuration value

        Args:
            key: Configuration key (supports dot notation)
            value: Value to set
        """
        keys = key.split('.')
        config = self.config

        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]

        config[keys[-1]] = value

    def save(self, config_path: Path) -> bool:
        """
        Save configuration to YAML file

        Args:
            config_path: Path to save to

        Returns:
            True if successful, False otherwise
        """
        try:
            config_path.parent.mkdir(parents=True, exist_ok=True)

            with open(config_path, 'w', encoding='utf-8') as f:
                yaml.dump(self.config, f, default_flow_style=False, indent=2)

            self.logger.success(f"Saved configuration to {config_path}")
            return True

        except Exception as e:
            self.logger.error(f"Failed to save config: {e}")
            return False

    def get_section(self, section: str) -> Dict:
        """
        Get entire configuration section

        Args:
            section: Section name

        Returns:
            Dictionary of section configuration
        """
        return self.config.get(section, {})

    def has_key(self, key: str) -> bool:
        """
        Check if configuration key exists

        Args:
            key: Configuration key (supports dot notation)

        Returns:
            True if key exists, False otherwise
        """
        keys = key.split('.')
        value = self.config

        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return False

        return True

    def merge(self, other_config: Dict):
        """
        Merge another configuration dictionary

        Args:
            other_config: Configuration to merge in
        """
        self._deep_merge(self.config, other_config)

    def _deep_merge(self, base: Dict, update: Dict):
        """Deep merge two dictionaries"""
        for key, value in update.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                self._deep_merge(base[key], value)
            else:
                base[key] = value

    def validate(self, schema: Dict) -> bool:
        """
        Validate configuration against schema

        Args:
            schema: Dictionary defining required keys and types

        Returns:
            True if valid, False otherwise
        """
        def check_schema(config: Dict, schema: Dict, path: str = "") -> bool:
            for key, expected_type in schema.items():
                full_key = f"{path}.{key}" if path else key

                if key not in config:
                    self.logger.error(f"Missing required config key: {full_key}")
                    return False

                value = config[key]

                if isinstance(expected_type, dict):
                    if not isinstance(value, dict):
                        self.logger.error(f"Invalid type for {full_key}: expected dict")
                        return False
                    if not check_schema(value, expected_type, full_key):
                        return False
                elif not isinstance(value, expected_type):
                    self.logger.error(
                        f"Invalid type for {full_key}: "
                        f"expected {expected_type.__name__}, got {type(value).__name__}"
                    )
                    return False

            return True

        is_valid = check_schema(self.config, schema)

        if is_valid:
            self.logger.success("Configuration validation passed")
        else:
            self.logger.error("Configuration validation failed")

        return is_valid

    def __repr__(self):
        return f"ConfigLoader({len(self.config)} sections)"
