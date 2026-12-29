# montecarlo - A Python package for simple uncertainty propagation using random variables.

## Intention
This package aims to simplify the process of propagating uncertainties by utilizing Monte Carlo simulation.
It allows users to define input variables through probability distributions and evaluate how their uncertainties affect the output of a given function.
Because the package relies on Python Classes, the user is free to define their own probability distributions and easily implement them without changing the source code.

## Installation
Clone the repository

```powershell
git clone https://github.com/frederik-palm/monte-carlo-propagation.git
```

Navigate to the newly added directory

```powershell
cd MandatoryProject
```

Activate the desired environment, in which the package will be installed

```powershell
conda activate <chosen-environment>
```

Install the package in editable mode

```powershell
pip install -e .
```

The package is ready to use and can be imported using the standard import statement 
`import montecarlo as <chosen-alias>`

## Main API
