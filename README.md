# Expense Splitter

A simple cli-based expenses splitter app.

## Overview

The **Expense Splitter** is a cli-based application designed to help users easily split expenses with tips, among a group of people.

## Features

- **User-Friendly Interface**: Leveraging `Typer` to build great CLI experience.

## Usage

Run the main script with your bill amount, tip and number of people:

```sh
uv run main.py [BILL] [TIP] [PEOPLE]
```

For example:

```sh
uv run main.py 120 25 6
```

After that you should see your results printed out.

## Installation

This project uses the modern `pyproject.toml` standard for dependency management and requires the `uv` tool to manage the environment.

1.  **Ensure `uv` is installed** globally on your system. If not, follow the official installation guide for [`uv`](https://docs.astral.sh/uv/).

2.  **Clone the repository:**

    ```sh
    git clone https://github.com/marekzelinka/expense-splitter
    ```

3.  **Navigate to the project directory:**

    ```sh
    cd expense-splitter
    ```

4.  **Install dependencies** using `uv sync`, which reads from `pyproject.toml` and `uv.lock`:

    ```sh
    uv sync
    ```

## Technologies Used

- **Python** to write the program.
- **Typer** for a easy way to build CLI apps.
- **UV** for project managment.
