from collections.abc import Callable

import numpy as np

from MandatoryProject.src.montecarlo import Distribution


def propagate(
    rng: np.random.Generator,
    inputs: list[Distribution],
    func: Callable,
    n_samples: int,
) -> np.ndarray:
    """
    Propagates uncertainties using Monte Carlo sampling.

    Random samples are generated from each input distribution and passed
    as arguments to the function. The resulting values are returned as
    a Numpy array.


    Args:
        rng (np.random.Generator):
            Random number generator used to generate samples.

        inputs (list[Distribution]):
            List of probability distributions used as input variables.

        func (Callable):
            Function that takes the generated samples as args.

        n_samples (int):
            Number of Monte Carlo samples to generate for each input.

    Returns:
        np.ndarray:
            Array of the results of applying the function to the generated samples.
    """

    samples = []

    for distribution in inputs:
        sample = distribution.sample(rng, n_samples)
        samples.append(sample)

    results = func(*samples)

    return np.asarray(results)
