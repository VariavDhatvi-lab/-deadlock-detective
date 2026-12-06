# DEADLOCK DETECTIVE 

### A Python-based Operating Systems Project

## Overview

Deadlock Detective is a Python-based project designed to detect deadlocks in operating systems using Resource Allocation Graphs (RAG) and Wait-for Graphs (WFG).

It analyzes process-resource relationships, identifies circular waits, and generates visual representations and system reports.

## Features

- Dynamic process and resource input
- Resource allocation and request tracking
- Available resource calculation
- Resource Allocation Graph visualization
- Wait-for Graph generation
- DFS-based deadlock cycle detection
- Detection of multiple independent deadlock cycles
- Resource utilization analysis
- Automated system reports
- Graph visualization using Matplotlib

## Technologies Used

- Python
- Matplotlib
- Visual Studio Code
- Graph Theory
- Depth First Search (DFS)

## How It Works

1. Collects process and resource information.
2. Records allocated and requested resources.
3. Calculates available resources.
4. Constructs a Wait-for Graph.
5. Uses DFS to identify circular dependencies.
6. Generates a deadlock report.
7. Visualizes the Resource Allocation Graph and Wait-for Graph.

## Project Structure

- `main.py` — Main execution file
- `input_handler.py` — Handles user inputs
- `resource.py` — Resource calculations and Wait-for Graph construction
- `cycle_detector.py` — Deadlock cycle detection
- `report.py` — Generates system reports
- `visualizer.py` — Resource Allocation Graph visualization
- `wait_for_visualizer.py` — Wait-for Graph visualization

## Installation and Execution

1. Install Python.
2. Install Matplotlib:

   `pip install matplotlib`

3. Clone or download the project.
4. Run:

   `python main.py`

## Limitations

- Currently supports one instance per resource type.
- Uses graph-based circular-wait detection for deadlock identification.

## Future Improvements

- Support for multiple instances of resource types.
- Improved graphical interface.
- Enhanced deadlock analysis and reporting.

---

**Project:** Deadlock Detective  
**Language:** Python  
**Category:** Operating Systems / Algorithms