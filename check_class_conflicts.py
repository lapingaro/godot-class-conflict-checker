
import re
import sys
from pathlib import Path
from datetime import datetime

CLASS_PATTERN = re.compile(
    r"^\s*class_name\s+([A-Za-z_]\w*)",
    re.MULTILINE
)

PROJECT_NAME_PATTERN = re.compile(
    r'^config/name\s*=\s*"([^"]+)"',
    re.MULTILINE
)

IGNORE_DIRS = {".godot", ".git"}


def get_project_name(project_path):
    project_path = Path(project_path)
    config_file = project_path / "project.godot"

    if config_file.exists():
        content = config_file.read_text(encoding="utf-8")
        match = PROJECT_NAME_PATTERN.search(content)

        if match:
            return match.group(1)

    return project_path.name


def scan_project(project_path):
    project_path = Path(project_path)
    classes = {}

    for file in project_path.rglob("*.gd"):
        relative_path = file.relative_to(project_path)

        if any(part in IGNORE_DIRS for part in relative_path.parts):
            continue

        content = file.read_text(encoding="utf-8")

        for match in CLASS_PATTERN.finditer(content):
            class_name = match.group(1)

            classes.setdefault(
                class_name, []
            ).append(relative_path.as_posix())

    return classes

def compare_projects(project_a, project_b):
    project_a = Path(project_a).resolve()
    project_b = Path(project_b).resolve()

    # Validate directories
    for project in (project_a, project_b):
        if not project.is_dir():
            raise ValueError(f"Directory not found: {project}")

    name_a = get_project_name(project_a)
    name_b = get_project_name(project_b)

    classes_a = scan_project(project_a)
    classes_b = scan_project(project_b)

    conflicts = classes_a.keys() & classes_b.keys()

    scan_date = datetime.now()
    report = []

    report.append("=" * 60)
    report.append("GODOT CLASS NAME CONFLICT REPORT")
    report.append("=" * 60)
    report.append(
        f"Scan date: {scan_date:%Y-%m-%d %H:%M:%S}"
    )

    report.append("\nPROJECT INFORMATION")
    report.append("-" * 60)

    report.append(f"Project 1: {name_a}")
    report.append(f"Path: {project_a}")
    report.append(f"Total classes: {len(classes_a)}")

    report.append(f"\nProject 2: {name_b}")
    report.append(f"Path: {project_b}")
    report.append(f"Total classes: {len(classes_b)}")

    report.append("\nSCAN SUMMARY")
    report.append("-" * 60)
    report.append(f"Conflicting class names: {len(conflicts)}")
    report.append(
        f"Unique to {name_a}: "
        f"{len(classes_a.keys() - classes_b.keys())}"
    )
    report.append(
        f"Unique to {name_b}: "
        f"{len(classes_b.keys() - classes_a.keys())}"
    )

    report.append("\nCONFLICT DETAILS")
    report.append("-" * 60)

    for index, name in enumerate(sorted(conflicts), start=1):
        report.append(f"\n{index}. [CONFLICT] {name}")

        report.append(f"   {name_a}:")

        for file in sorted(classes_a[name]):
            report.append(f"      - res://{file}")

        report.append(f"   {name_b}:")

        for file in sorted(classes_b[name]):
            report.append(f"      - res://{file}")

    if not conflicts:
        report.append("\nNo class name conflicts found.")

    report.append("\n" + "=" * 60)
    report.append("END OF REPORT")
    report.append("=" * 60)

    report_content = "\n".join(report)

    # Display report in terminal
    print(report_content)

    # Create report directory
    report_dir = Path(__file__).resolve().parent / "reports"
    report_dir.mkdir(exist_ok=True)

    # Generate timestamped report filename
    timestamp = scan_date.strftime("%Y%m%d_%H%M%S_%f")
    report_file = report_dir / f"class_conflicts_{timestamp}.txt"

    # Save report
    report_file.write_text(report_content, encoding="utf-8")

    print(f"\nReport saved to:\n{report_file}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(
            "Usage: python check_class_conflicts.py "
            "<project_a> <project_b>"
        )
        sys.exit(1)

    try:
        compare_projects(sys.argv[1], sys.argv[2])

    except (ValueError, OSError, UnicodeError) as error:
        print(f"Error: {error}")
        sys.exit(1)
