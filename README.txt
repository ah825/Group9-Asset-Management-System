Group 9 - Asset Management System

Project Overview
The Asset Management System is a Python-based command-line application developed for the CO3095 Software Measurement and Quality Assurance group coursework. It allows users to manage asset records, generate financial and inventory reports, perform asset audits and store asset information persistently using JSON.

Requirements
Python 3.9 or later
pip
pytest
coverage.py
Git (for cloning the repository)

PyCharm was used for development but is not required to run the application.

Installation
Clone the repository:

git clone https://github.com/ah825/Group9-Asset-Management-System.git
cd Group9-Asset-Management-System
python3 -m venv .venv

Activate the environment on macOS or Linux:

source .venv/bin/activate

On Windows:

.venv\Scripts\activate

Install testing dependencies:

python -m pip install -r requirements.txt

Running the Application
From the project root:

python -m src.main

This launches the command-line interface with a numbered menu.

Running Through PyCharm
Interpreter: Project virtual environment
Run type: Module
Module name: src.main
Working directory: Project root

Project Structure

Group9-Asset-Management-System/
    src/
        main.py
        Application modules
    data/
        Asset storage
    tr169/
        test/
            blackbox/
            whitebox/
    ah825/
    jl895/
    requirements.txt
    README.md

Application functionality is contained within src. Individual testing packages are organised using student IDs.

Running Tests
Execute all commands from the project root with the virtual environment activated.

Individual Test Suites
Taylor Rhoden:

python -m pytest tr169/test -v

Aun:

python -m pytest ah825 -v

Joseph:

python -m pytest jl895 -v

Combined Test Suites

python -m pytest tr169/test ah825 jl895 -v

Testing Techniques
The following commands demonstrate the techniques implemented within tr169.

Black-Box Testing
Category partition testing:

python -m pytest tr169/test/blackbox/category_partition -v

Random testing:

python -m pytest tr169/test/blackbox/random -v

White-Box Testing
Statement testing:

python -m pytest tr169/test/whitebox/statement -v

Branch testing:

python -m pytest tr169/test/whitebox/branch -v

Condition testing:

python -m pytest tr169/test/whitebox/condition -v

Loop testing:

python -m pytest tr169/test/whitebox/loop -v

Mutation testing:

python -m pytest tr169/test/whitebox/mutation -v

Research Testing Techniques
Symbolic execution:

python -m pytest tr169/test/whitebox/symbolic -v

Concolic testing:

python -m pytest tr169/test/whitebox/concolic -v

Additional testing evidence is stored within the relevant testing directories. Archived generated tests and evidence files are retained for documentation purposes.

Test Coverage Measurement

Statement Coverage

python -m coverage erase
python -m coverage run --source=src.storage,src.values,src.inventory_report,src.sort_assets,src.category_values,src.location_values,src.replacement_budget -m pytest tr169/test/whitebox/statement -v
python -m coverage report -m

Branch Coverage

python -m coverage erase
python -m coverage run --branch --source=src.storage,src.values,src.inventory_report,src.sort_assets,src.category_values,src.location_values,src.replacement_budget -m pytest tr169/test/whitebox/branch -v
python -m coverage report -m

Individual Consolidated Coverage - tr169

python -m coverage erase
python -m coverage run --branch --source=src.storage,src.values,src.inventory_report,src.sort_assets,src.category_values,src.location_values,src.replacement_budget -m pytest tr169/test -q
python -m coverage report -m

The final consolidated coverage measurement for these seven modules achieved:
Statement coverage: 100% (284/284)
Branch coverage: 100% (156/156)

HTML Coverage Report

python -m coverage html

Open htmlcov/index.html in a web browser to view the report.

Data Storage
Asset records are stored persistently in JSON format within the data directory. The storage functionality supports initialisation, saving and validation of asset records. No external database is required.

Development Methodology
The project was developed using an Agile methodology across three sprints. GitHub issues, project boards, development branches and pull requests were used to manage requirements, track progress and control changes to the application.
