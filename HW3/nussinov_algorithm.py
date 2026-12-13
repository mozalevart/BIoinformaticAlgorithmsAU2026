import numpy as np

def score(base1, base2):
    if (base1 == 'A' and base2 == 'U') or (base1 == 'U' and base2 == 'A'):
        return 1
    elif (base1 == 'C' and base2 == 'G') or (base1 == 'G' and base2 == 'C'):
        return 1
    else:
        return 0


def traceback(M, sequence, i = 0, j = None):
    n = len(sequence)
    if j is None:
        j = n - 1
    pairs = []
    if i >= j:
        return []
    if M[i][j] == M[i][j-1]:
        pairs.extend(traceback(M, sequence, i, j-1))
    else:
        for k in range(j-4, i-1, -1):
            left = M[i][k-1] if k > i else 0
            right = M[k+1][j-1] if k+1 < j else 0
            if (score(sequence[k],sequence[j]) == 1) and (M[i][j] == left+right + 1):
                pairs.append([k+1,j+1])
                pairs.extend(traceback(M, sequence, i, k-1))
                pairs.extend(traceback(M, sequence, k+1, j-1))
                break
    return pairs


def nussinov_algorithm(sequence):
    n = len(sequence)
    M = np.full((n, n), -np.inf)
    for i in range(n):
        for j in range(n):
            if i == j or j == i-1:
                M[i][j] = 0
    
    for i in range(n-1, -1, -1):
        for j in range(i+1, n):
            M[i][j] = M[i][j-1]
            for k in range(i, j-3):
                left = M[i][k-1] if k > i else 0
                right = M[k+1][j-1] if k+1 < j else 0
                M[i][j] = max(left + right + score(sequence[k], sequence[j]), M[i][j-1], M[i][j])

    pairs = traceback(M, sequence)
    pairs.sort()
    print(*(pos for pair in pairs for pos in pair))