
# Godot Class Conflict Checker

A lightweight Python utility for detecting conflicting
GDScript global class names across Godot projects,
addons, submodules and standalone script directories.

## Overview

Godot registers classes declared using `class_name`
globally within a project. When combining projects or
integrating external modules, duplicate class names
can introduce conflicts.

This tool identifies potential conflicts before
integration, without modifying any source files.

## Features

- Recursive GDScript file scanning
- Automatic class name extraction
- Cross-directory class name comparison
- Automatic Godot project name detection
- Directory name fallback for submodules
- Timestamped text report generation
- Relative script paths in conflict reports
- No external dependencies
- Read-only source code analysis

## Requirements

- Python 3.8 or later

## Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/godot-class-conflict-checker.git

cd godot-class-conflict-checker

## Usage

Run the script with two directory paths:

python check_class_conflicts.py "path/to/project1" "path/to/project2"

Both directories can be:

- Complete Godot projects
- Git submodules
- Godot addons
- Standalone GDScript directories

A project.godot file is not required.

## Reports

Reports are automatically generated in the reports/
directory.

Each report includes:

- Scan date and time
- Project or directory names
- Total detected class names
- Number of conflicting class names
- Unique class counts
- File paths for each conflict

## Limitations

The tool currently detects standard GDScript
class_name declarations using regular expressions.

It does not detect C# class conflicts, autoload
conflicts or resource UID conflicts.

Comparing overlapping directories may report
matches against the same source files.

## Roadmap

- [ ] Detect duplicate classes within one directory
- [ ] Detect autoload name conflicts
- [ ] Detect resource UID conflicts
- [ ] Support directory exclusion rules
- [ ] Support JSON and CSV reports
- [ ] Add automated unit tests
- [ ] Add CI/CD integration

## Contributing

Contributions, suggestions and bug reports are welcome.

## License

This project is licensed under the MIT License.
