# StaleSweep

StaleSweep is a practical command-line utility designed to help users efficiently manage and clean up accumulating stale or temporary files across their file systems. It empowers users to define comprehensive cleanup rules based on various criteria such as file age (e.g., older than X days/weeks), file extensions (e.g., .tmp, .bak, .log), minimum/maximum file sizes, or specific filename patterns. The tool performs recursive scans of user-specified directories, identifies files matching these rules, and presents a detailed report of potential candidates for cleanup. Users can then opt to delete these files permanently or move them to a designated quarantine/trash directory for review. A crucial 'dry-run' mode is included to allow users to preview all identified files and the proposed actions without making any permanent changes, ensuring data safety. StaleSweep is ideal for developers, designers, or general users seeking to reclaim disk space, maintain clean project directories, and automate the removal of old, unnecessary digital clutter. Configuration is managed through a simple, human-readable JSON file, allowing for easy customization and sharing of cleanup policies.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd stalesweep
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start StaleSweep.

## Project Structure

```
├── cli.py
├── config.py
├── scanner.py
├── actions.py
├── reporting.py
├── utils.py
├── history.py
├── templates.py
├── requirements.txt
└── README.md
```

## Modules

- **cli**: Core module for cli functionality.
- **config**: Core module for config functionality.
- **core**: Core module for core functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
