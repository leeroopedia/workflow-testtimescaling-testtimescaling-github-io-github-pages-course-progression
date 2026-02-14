#!/usr/bin/env python3
"""
Reset the GitHub Pages course to its initial state (Step 0).

This script resets the step tracker file so the course can be taken again
from the beginning. It must be run from the repository root.

Usage:
    python scripts/reset_course.py
    python scripts/reset_course.py --step 2    # Reset to a specific step
    python scripts/reset_course.py --dry-run   # Preview changes without writing
"""

import argparse
import logging
import sys
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)

STEP_FILE = Path(".github/steps/-step.txt")
VALID_STEPS = {"0", "1", "2", "3", "4", "5", "X"}

STEP_DESCRIPTIONS = {
    "0": "Welcome and Branch Setup",
    "1": "Enable GitHub Pages",
    "2": "Configure Your Site",
    "3": "Customize Your Homepage",
    "4": "Create a Blog Post",
    "5": "Merge Your Pull Request",
    "X": "Course Complete",
}


def get_current_step(step_file: Path) -> str:
    """Read the current step from the step tracker file.

    Args:
        step_file: Path to the step tracker file.

    Returns:
        The current step value as a string.

    Raises:
        FileNotFoundError: If the step file does not exist.
        ValueError: If the step file contains an invalid value.
    """
    if not step_file.exists():
        raise FileNotFoundError(
            f"Step file not found: {step_file}\n"
            "Make sure you are running this script from the repository root."
        )

    current = step_file.read_text().strip()
    if current not in VALID_STEPS:
        raise ValueError(
            f"Invalid step value '{current}' in {step_file}. "
            f"Expected one of: {', '.join(sorted(VALID_STEPS))}"
        )
    return current


def reset_step(step_file: Path, target_step: str, dry_run: bool = False) -> None:
    """Reset the course to a specific step.

    Args:
        step_file: Path to the step tracker file.
        target_step: The step value to reset to.
        dry_run: If True, only preview the change without writing.
    """
    current = get_current_step(step_file)
    current_desc = STEP_DESCRIPTIONS.get(current, "Unknown")
    target_desc = STEP_DESCRIPTIONS.get(target_step, "Unknown")

    logger.info("Current step: %s (%s)", current, current_desc)
    logger.info("Target step:  %s (%s)", target_step, target_desc)

    if current == target_step:
        logger.info("Already on step %s. No changes needed.", target_step)
        return

    if dry_run:
        logger.info("[DRY RUN] Would write '%s' to %s", target_step, step_file)
        return

    step_file.write_text(target_step)
    logger.info("Step tracker updated to %s (%s)", target_step, target_desc)
    logger.info(
        "Commit and push this change, then the course will resume from step %s.",
        target_step,
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--step",
        default="0",
        choices=sorted(VALID_STEPS),
        help="Step to reset to (default: 0)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview the change without modifying files",
    )
    args = parser.parse_args()

    try:
        reset_step(STEP_FILE, args.step, dry_run=args.dry_run)
    except (FileNotFoundError, ValueError) as exc:
        logger.error("%s", exc)
        sys.exit(1)


if __name__ == "__main__":
    main()
