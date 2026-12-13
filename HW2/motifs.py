import random
from math import exp, log

BASES = "ACGT"

def random_motifs(
    dna: list[str], k: int, rng: random.Random
) -> list[str]:
    """Select one random k-mer from every DNA string."""
    motifs = []
    for text in dna:
        start = rng.randrange(len(text) - k + 1)
        motifs.append(text[start:start + k])
    return motifs


def profile_randomly_generated_kmer(
    text: str,
    k: int,
    profile: dict[str, list[float]],
    rng: random.Random,
) -> str:
    """Sample a k-mer proportionally to its profile probability."""
    windows = [text[i:i + k] for i in range(len(text) - k + 1)]
    log_profile = {
        base: [log(p) if p > 0 else float("-inf") for p in profile[base]]
        for base in BASES
    }
    log_weights = [
        sum(log_profile[base][j] for j, base in enumerate(window))
        for window in windows
    ]

    largest = max(log_weights)
    if largest == float("-inf"):
        raise ValueError("All windows have zero probability")
    weights = [exp(weight - largest) for weight in log_weights]

    return rng.choices(windows, weights=weights, k=1)[0]


def profile_with_pseudocounts(
    motifs: list[str], k: int
) -> dict[str, list[float]]:
    counts = {base: [1] * k for base in BASES}
    for motif in motifs:
        for j, base in enumerate(motif):
            counts[base][j] += 1

    total = len(motifs) + len(BASES)
    return {
        base: [count / total for count in row]
        for base, row in counts.items()
    }


def score(motifs: list[str]) -> int:
    return sum(
        len(column) - max(column.count(base) for base in BASES)
        for column in zip(*motifs)
    )


def gibbs_sampler(
    dna: list[str], k: int, n_iterations: int, rng: random.Random
) -> list[str]:
    """Run one Gibbs sampling trajectory and return its best motifs."""
    motifs = random_motifs(dna, k, rng)
    best_motifs = motifs.copy()
    best_score = score(best_motifs)

    for _ in range(n_iterations):
        i = rng.randrange(len(dna))
        profile = profile_with_pseudocounts(motifs[:i] + motifs[i + 1:], k)
        motifs[i] = profile_randomly_generated_kmer(dna[i], k, profile, rng)

        current_score = score(motifs)
        if current_score < best_score:
            best_motifs = motifs.copy()
            best_score = current_score

    return best_motifs


def repeated_gibbs_sampler(
    dna: list[str],
    k: int,
    n_iterations: int,
    n_restarts: int,
    seed: int,
) -> tuple[list[str], list[int]]:
    """Run GibbsSampler repeatedly and return best motifs and all scores."""
    if n_restarts < 1:
        raise ValueError("n_restarts must be positive")

    rng = random.Random(seed)
    scores = []
    best_motifs = []
    best_score = float("inf")

    for _ in range(n_restarts):
        motifs = gibbs_sampler(dna, k, n_iterations, rng)
        current_score = score(motifs)
        scores.append(current_score)

        if current_score < best_score:
            best_motifs = motifs
            best_score = current_score

    return best_motifs, scores

