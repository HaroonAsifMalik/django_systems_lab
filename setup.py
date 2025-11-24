"""
Setup file for Django Systems Lab project.
Provides custom commands for code quality, formatting, and verification.
"""

import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from distutils import log
from distutils.cmd import Command
from fileinput import input as fileinput_input
from glob import glob
from json import loads as json_loads
from os.path import abspath
from re import compile as re_compile
from subprocess import check_call, getoutput
from typing import List

from setuptools import setup


class CustomCommand(Command):
    """Base class for custom commands."""

    user_options: List[str] = []
    description = "A custom command"

    def initialize_options(self):
        """Initialize options."""
        pass

    def finalize_options(self):
        """Finalize options."""
        pass


class DevelopCommand(CustomCommand):
    """Prevent accidental installation via develop."""

    def run(self):
        """Exit with error message."""
        print(
            "Do not try to install django_systems_lab. Run `pip install -r requirements/base.txt` instead."
        )
        sys.exit(1)


class LocalCommand(CustomCommand):
    """Prevent accidental installation via local."""

    def run(self):
        """Exit with error message."""
        print(
            "Do not try to install django_systems_lab. Run `pip install -r requirements/local.txt` instead."
        )
        sys.exit(1)


class UpdateDependenciesCommand(CustomCommand):
    """Command to update python dependencies in all 'requirements' files.

    For example: 'requests==2.26.0',
    will become: 'requests==2.27.1',  # https://requests.readthedocs.io

    The homepage is added to make checking the release notes easy. Once you checked the release notes
    you can remove the link. This way you also know what you checked and not checked.
    """

    description = "update dependencies in all 'requirements' files"

    RE_DEPENDENCY_PATTERN = re_compile(r".*[\"'](.+)([>=]=)(.+)[\"'],.*")

    def get_dependencies(self):
        """Fetch outdated dependencies."""
        log.info("Fetching outdated dependencies...")
        outdated_dependencies = json_loads(
            getoutput("pip list --outdated --format=json")
        )
        outdated_dependencies = {
            dep["name"]: [dep["version"], dep["latest_version"]]
            for dep in outdated_dependencies
        }

        log.info("Fetching dependencies home-page...")
        for details in getoutput(
            f'pip show {" ".join(outdated_dependencies.keys())}'
        ).split("---"):
            name = ""
            homepage = "missing homepage"
            for line in details.split("\n"):
                if "Name: " in line:
                    name = line.replace("Name: ", "")
                if "Home-page: " in line:
                    homepage = line.replace("Home-page: ", "")

            if name:
                outdated_dependencies[name].append(homepage)

        return outdated_dependencies

    def process_dependency_line(self, line, outdated_dependencies, output):
        """Process a dependency line."""
        match = self.RE_DEPENDENCY_PATTERN.match(line)
        if not match:
            return line

        dep, op, version = match.groups()
        if dep in outdated_dependencies:
            if version == outdated_dependencies[dep][0]:
                line = line.replace(
                    f"{dep}{op}{version}", f"{dep}{op}{outdated_dependencies[dep][1]}"
                )
                line = line.rstrip("\n")
                line += f"  # {outdated_dependencies[dep][2]}\n"
            else:
                output += (
                    f"  Installed {dep} version {outdated_dependencies[dep][0]} "
                    f"does not match {version}\n"
                )

        return line

    def run(self):
        """Run dependency update."""
        outdated_dependencies = self.get_dependencies()

        for filename in glob("./requirements/**/*.txt", recursive=True):
            log.info(f"Processing {filename}")
            file = abspath(filename)
            output = ""  # can't print inside fileinput context

            for line in fileinput_input(file, inplace=1):
                line = self.process_dependency_line(line, outdated_dependencies, output)
                sys.stdout.write(line)

            if output:
                log.error(output)

        log.info(
            "Check each upgraded dependency release notes and delete the homepage link."
        )


def create_command(text: str, commands: List[List[str]]):
    """Create a command class dynamically."""

    class GeneratedCommand(CustomCommand):
        """Generated command class."""

        description = text

        user_options = [
            ("skip=", None, "Specify the command you want to skip."),
            ("parallel=", None, "Number of commands to run in parallel (default: 1)."),
        ]

        def initialize_options(self):
            """Initialize options."""
            self.skip = None
            self.parallel = 1

        def finalize_options(self):
            """Finalize options."""
            self.parallel = int(self.parallel)
            if self.parallel < 1:
                raise ValueError("Parallel option must be a positive integer")

        def run_command(self, cmd):
            """Run a single command."""
            if self.skip and self.skip in " ".join(cmd):
                log.info(f"Skipping: {' '.join(cmd)}")
                return
            check_call(cmd)

        def run(self):
            """Run all commands."""
            with ThreadPoolExecutor(max_workers=self.parallel) as executor:
                futures = [executor.submit(self.run_command, cmd) for cmd in commands]
                for future in as_completed(futures):
                    future.result()  # This will re-raise any exception that occurred in the thread

    return GeneratedCommand


def create_shell_command(text, command):
    """Create a shell command class."""

    class RunCommand(CustomCommand):
        """Shell command class."""

        description = text

        def run(self):
            """Run the shell command."""
            subprocess.run(command, shell=True, check=True)

    return RunCommand


def get_modified_files_applied_command(executable: str) -> str:
    """Get command to apply executable to modified files."""
    return (
        f"LIST=`git diff-index --name-only --diff-filter=d HEAD |"
        f"grep -E '\\.py$' | sed 's|^config|./config|'` ;"
        f"if [ \"$LIST\" ]; then echo $LIST |"
        f"xargs -L1 {executable}; fi"
    )


setup(
    name="django_systems_lab",
    version="1.0.0",
    author="Django Systems Lab",
    description="Django project with code quality tools.",
    license="Proprietary",
    packages=[],
    cmdclass=dict(
        develop=DevelopCommand,
        local=LocalCommand,
        update=UpdateDependenciesCommand,
        fix=create_command(
            "Auto-fixes and lints code",
            [
                ["pip", "check"],
                ["python", "setup.py", "format"],
                ["python", "setup.py", "lint_fix"],
                ["python", "setup.py", "format_imports"],
                ["python", "setup.py", "make_missing_migrations"],
                ["python", "setup.py", "verify_django"],
            ],
        ),
        fix_local=create_command(
            "Auto-fixes and lints only modifications",
            [
                ["python", "setup.py", "format"],
                ["python", "setup.py", "lint_fix_local"],
                ["python", "setup.py", "format_imports_local"],
                ["python", "setup.py", "make_missing_migrations"],
                ["python", "setup.py", "verify_django"],
            ],
        ),
        verify=create_command(
            "Verifies that code is valid",
            [
                ["pip", "check"],
                ["python", "setup.py", "verify_format"],
                ["python", "setup.py", "lint"],
                ["python", "setup.py", "verify_format_imports"],
                ["python", "setup.py", "verify_makemigrations"],
                ["python", "setup.py", "verify_django"],
                ["python", "setup.py", "test"],
            ],
        ),
        verify_local=create_command(
            "Verifies that modified code is valid",
            [
                ["python", "setup.py", "verify_format"],
                ["python", "setup.py", "lint_local"],
                ["python", "setup.py", "verify_format_imports"],
                ["python", "setup.py", "verify_makemigrations"],
                ["python", "setup.py", "verify_django"],
            ],
        ),
        format=create_command(
            "Auto-formats code",
            [["black", "-S", "--config", "./pyproject.toml", "."]],
        ),
        verify_format=create_command(
            "Verifies that code is properly formatted",
            [["black", "-S", "--check", "--config", "./pyproject.toml", "."]],
        ),
        format_imports=create_command(
            "Auto-formats imports",
            [["isort", "--settings-path", "./pyproject.toml", "."]],
        ),
        format_imports_local=create_shell_command(
            "Auto-formats imports for modified files",
            get_modified_files_applied_command(
                "isort --settings-path ./pyproject.toml"
            ),
        ),
        verify_format_imports=create_command(
            "Verifies that imports are properly formatted",
            [["isort", "--check-only", "--settings-path", "./pyproject.toml", "."]],
        ),
        lint=create_command(
            "Lints the code",
            [["flake8", "--config", "./setup.cfg", "."]],
        ),
        lint_fix=create_command(
            "Lints and fixes the code",
            [
                # Flake8 doesn't auto-fix, but we can run it to show issues
                ["flake8", "--config", "./setup.cfg", "."],
            ],
        ),
        lint_local=create_shell_command(
            "Lints only modified files",
            get_modified_files_applied_command("flake8 --config ./setup.cfg"),
        ),
        lint_fix_local=create_shell_command(
            "Lints only modified files",
            get_modified_files_applied_command("flake8 --config ./setup.cfg"),
        ),
        verify_django=create_command(
            "Checks Django configuration",
            [
                ["python", "manage.py", "check"],
                ["python", "manage.py", "check", "--deploy"],
            ],
        ),
        make_missing_migrations=create_command(
            "Checks and runs `makemigrations` commands",
            [
                ["python", "manage.py", "makemigrations"],
            ],
        ),
        verify_makemigrations=create_command(
            "Checks all `makemigrations` commands ran",
            [
                ["python", "manage.py", "makemigrations", "--check", "--dry-run"],
            ],
        ),
        test=create_command(
            "Runs tests",
            [
                ["pytest", "--cov=config", "--cov-report=term-missing"],
            ],
        ),
        test_local=create_shell_command(
            "Runs tests for modified files",
            get_modified_files_applied_command("pytest"),
        ),
    ),
)
