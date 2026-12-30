from collections.abc import Callable

import numpy as np
from numpy.typing import ArrayLike


class Distribution:
    """Base class for probability distributions."""

    def sample(
        self,
        rng: np.random.Generator,
        n_samples: int,
    ) -> np.ndarray:
        """
        Generates random samples from the distribution

        Args:
            rng (np.random.Generator): Random number generator used to generate samples.
            n_samples (int): Number of samples to generate

        Returns:
            np.ndarray: Array of the generated samples.
        """


class Normal(Distribution):
    """Normal distribution with a specified mean and standard deviation."""

    def __init__(
        self,
        mean: float,
        sigma: float,
    ) -> None:
        """
        Initializes a normal distribution.

        Args:
            mean (float): Mean of the normal distribution.
            sigma (float): Standard deviation of the normal distribution.
        """
        self.mean = mean
        self.sigma = sigma

    def sample(
        self,
        rng: np.random.Generator,
        n_samples: int,
    ) -> np.ndarray:
        """
        Generate samples from the normal distribution.

        Args:
            rng (np.random.Generator): Random number generator used to generate samples.
            n_samples (int): Number of samples to generate

        Returns:
            np.ndarray: Array of the normally distributed random samples.
        """
        return rng.normal(
            self.mean,
            self.sigma,
            n_samples,
        )


class Poisson(Distribution):
    """Poisson distribution with a specified expected count"""

    def __init__(self, lam: float) -> None:
        """
        Initialize a poisson distribution.

        Args:
            lam (float): Expected number of events per interval.
        """
        self.lam = lam

    def sample(
        self,
        rng: np.random.Generator,
        n_samples: int,
    ) -> np.ndarray:
        """
        Generate samples from the Poisson distribution.

        Args:
            rng (np.random.Generator): Random number generator used to generate samples.
            n_samples (int): Number of samples to generate

        Returns:
            np.ndarray: Array of the Poisson distributed random samples.
        """
        return rng.poisson(
            self.lam,
            n_samples,
        )


class Constant(Distribution):
    """Distribution that always returns a specified constant value."""

    def __init__(self, value: float) -> None:
        """Initialize a constant distribution.

        Args:
            value (float): Constant value returned by the distribution.
        """
        self.value = value

    def sample(
        self,
        rng: np.random.Generator,
        n_samples: int,
    ) -> np.ndarray:
        """
        Generate samples with a constant value.

        Args:
            rng (np.random.Generator): (Not used)
            n_samples (int): Number of samples to generate.

        Returns:
            np.ndarray: Array of n_samples constant values.
        """
        return np.full(
            n_samples,
            self.value,
        )


class Empirical(Distribution):
    """Empirical distribution based on observed values."""

    def __init__(self, values: ArrayLike) -> None:
        """
        Initialize an empirical distribution.

        Args:
            values (np.ndarray): Values from which samples will be drawn.
        """
        self.values = values

    def sample(
        self,
        rng: np.random.Generator,
        n_samples: int,
    ) -> np.ndarray:
        """
        Generate samples by randomly selecting from the observed values.

        Args:
            rng (np.random.Generator): Random number generator used to select values.
            n_samples (int): Number of samples to generate.

        Returns:
            np.ndarray: Array of randomly selected values.
        """
        return rng.choice(
            self.values,
            size=n_samples,
        )


class Uniform(Distribution):
    """Uniform distribution with a specified lower and upper boundary ."""

    def __init__(
        self,
        low: float,
        high: float,
    ) -> None:
        """
        Initializes a uniform distribution.

        Args:
            low (float): Lower boundary of the output interval.
            high (float): Upper boundary of the output interval.
        """
        self.low = low
        self.high = high

    def sample(
        self,
        rng: np.random.Generator,
        n_samples: int,
    ) -> np.ndarray:
        """
        Generate samples from the uniform distribution.

        Args:
            rng (np.random.Generator): Random number generator used to generate samples.
            n_samples (int): Number of samples to generate

        Returns:
            np.ndarray: Array of the uniformly distributed random samples.
        """
        return rng.uniform(
            self.low,
            self.high,
            n_samples,
        )


class Custom(Distribution):
    """Custom distribution defined by a callable function."""

    def __init__(
        self, function: Callable[[np.random.Generator, int], np.ndarray]
    ) -> None:
        """
        Initialize a custom distribution.

        Args:
            function : Callable. Function that takes a random generator and the number of samples, and returns an array of random samples.
        """
        self.function = function

    def sample(self, rng: np.random.Generator, n_samples: int) -> np.ndarray:
        """
        Generate samples from the Custom distribution.

        Args:
            rng (np.random.Generator): Random number generator used to generate samples.
            n_samples (int): Number of samples to generate

        Returns:
            np.ndarray: Array of the custom distributed random samples.
        """
        return np.array([self.function(rng, n_samples)])
