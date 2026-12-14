import numpy as np


class Distribution:
    def samples(
        self,
        rng,
        n_samples,
    ):
        pass


class Normal(Distribution):
    def __init__(
        self,
        mean,
        sigma,
    ):
        self.mean = mean
        self.sigma = sigma

    def sample(
        self,
        rng,
        n_samples,
    ):

        return rng.normal(
            self.mean,
            self.sigma,
            n_samples,
        )


class Poisson(Distribution):

    def __init__(self, lam):
        self.lam = lam

    def sample(
        self,
        rng,
        n_samples,
    ):

        return rng.poisson(
            self.lam,
            n_samples,
        )


class Constant(Distribution):

    def __init__(self, value):
        self.value = value

    def sample(
        self,
        rng,
        n_samples,
    ):

        return np.full(
            n_samples,
            self.value,
        )


class Empirical(Distribution):

    def __init__(self, values):
        self.values = values

    def sample(
        self,
        rng,
        n_samples,
    ):

        return rng.choice(
            self.values,
            size=n_samples,
        )
