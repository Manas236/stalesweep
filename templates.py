"""
This module defines the template for the StaleSweep configuration file.
"""

CONFIG_TEMPLATE = {
    "directories_to_scan": [
        {"path": "/path/to/your/directory1", "rules": "default_rules"},
        {"path": "/path/to/your/directory2", "rules": "another_set_of_rules"}
    ],
    "rules": {
        "default_rules": {
            "max_age_days": 30,
            "exclude_extensions": [".git", ".log"],
            "include_extensions": [".tmp", ".bak", ".log"],
            "min_size_kb": 10,
            "max_size_kb": 102400,
            "filename_pattern": "*.tmp"
        },
        "another_set_of_rules": {
            "max_age_days": 90,
            "include_extensions": [".old", ".backup"]
        }
    },
    "actions": {
        "delete_files": True,
        "quarantine_files": False,
        "quarantine_directory": "/path/to/your/quarantine"
    },
    "settings": {
        "dry_run": True,
        "verbose": False
    }
}

def get_config_template() -> dict:
    """
    Returns the default configuration template as a dictionary.

    This template outlines the expected structure and default values
    for the StaleSweep configuration file.

    Returns:
        dict: A dictionary representing the configuration template.
    """
    return CONFIG_TEMPLATE.copy()

if __name__ == '__main__':
    # Example of how to use the template
    template = get_config_template()
    import json
    print("StaleSweep Configuration Template:")
    print(json.dumps(template, indent=4))