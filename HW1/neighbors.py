def hamming_distance(first: str, second: str) -> int:
    if len(first) != len(second):
        raise ValueError("Strings must be of equal length to calculate Hamming distance.")

    return sum(el1 != el2 for el1, el2 in zip(first, second))
def neighbors(pattern: str, d: int) -> set[str]:

    if d == 0:
        return {pattern}
    if len(pattern) == 0:
        return {""}

    nucleotides = ['A', 'C', 'G', 'T']
    neighborhood = set()

    suffix_neighbors = neighbors(pattern[1:], d)
    for text in suffix_neighbors:
        if hamming_distance(pattern[1:], text) < d:
            for nucleotide in nucleotides:
                neighborhood.add(nucleotide + text)
        else:
            neighborhood.add(pattern[0] + text)

    return neighborhood
print(neighbors("ACG", 2)) 