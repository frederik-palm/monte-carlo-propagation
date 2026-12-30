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
cd monte-carlo-propagation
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
The core abstraction is the `Distribution` base class, which defines a sampling method.

`Distribution.sample(rng: np.random.Generator, n_samples: int) -> np.ndarray`

The Distribution class is implemented through the following subclasses:
-   `Constant` 	for variables that are not random, i.e. always returns the same value
-   `Custom`		for variables whose distribution is defined by a callable function provided by the user, with signature

	`function(rng: np.random.Generator, n_samples: int) -> np.ndarray`
-   `Empirical` for variables that follow a finite set of observations, e.g. a list of repeated measurements
-   `Normal` 		for variables that follow a normal distribution, specified by a mean and standard deviation
-   `Poisson` 	for variables that follow a Poisson distribution, specified by its expected value
-   `Uniform` 	for variables that follow a uniform distribution, specified by a lower and upper bound

The `propagate` function takes a list of Distribution objects as inputs. Each Distribution generates `n_samples` random samples, which are then passed to function, provided by the user, for evaluation.

The user is also free to create new distribution subclasses as long as these inherit from `Distribution` and uses a suitable implementation of the `sample` method.

## Example
Suppose we are launching a canon ball from the ground at an angle $θ [deg]$ and speed $v [m/s]$.
Assuming no air resistance, the range of the canon ball $R [m]$, defined as the horisontal distance it has traveled once it hits the ground again, is given by: 

$$
R(v,\theta) = \frac{v^2 \sin(2\theta)}{g}
$$

Where $g = 9.82 m/s^2$ is the gravitational acceleration.
Say that we know the launch angle $θ$ and speed $v$ with some uncertainties and we want to estimate the resulting uncertainty in the range. 
This can be achieved in the following way:

``` Python
import matplotlib.pyplot as plt
import numpy as np
import montecarlo as mc

g = 9.82

def R(velocity: np.ndarray, angle: np.ndarray) -> np.ndarray:
    """ Calculates the horisontal distance an object has traveled from the ground until it hits the ground again. """
    return (velocity**2 / g) * np.sin(2 * angle)


# define the seed from which the numbers are generated

rng = np.random.default_rng(42)


# define the input variables

inputs = [
    mc.Normal(mean = 10, sigma = 0.1),                        # statistical model for ´v´
    mc.Normal(mean = np.deg2rad(35) , sigma = np.deg2rad(1)), # statistical model for ´θ´
]


# propagate the uncertainty through the function

results = mc.propagate(rng, inputs, R, n_samples=10000)


# calculate the mean and standard deviation of results

r_mean = np.mean(results)
r_std = np.std(results)


# plot the output distribution of ranges

plt.hist(results, bins=50, color="#2bdb94", edgecolor="#212137")
plt.axvline(r_mean, color="red", linestyle="--", label= f"Mean: {r_mean:.1f}")
plt.axvline(r_mean + r_std, color="red", linestyle=":", label=f"±σ: {r_std:.1g}")
plt.axvline(r_mean - r_std, color="red", linestyle=":")
plt.title("Distribution of $R(v,\theta)$")
plt.xlabel("Range R (m)")
plt.ylabel("Frequency")
plt.show()
```
