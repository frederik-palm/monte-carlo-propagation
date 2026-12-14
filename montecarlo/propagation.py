import numpy as np


def propagate(
    rng,
    inputs,
    func,
    n_samples,
):
    samples = []

    for distribution in inputs:
        sample = distribution.sample(rng, n_samples)
        samples.append(sample)

    results = func(*samples)

    return np.asarray(results)
