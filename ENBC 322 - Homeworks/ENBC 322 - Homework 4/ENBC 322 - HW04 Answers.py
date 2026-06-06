# Christopher A. Lee
# ENBC 322
# Dr. Kyunghun Lee
# Homework 4
# 10/31/2025

def longest_common_subsequence(seq1, seq2):
    m = len(seq1)
    n = len(seq2)

    temp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if seq1[i - 1] == seq2[j - 1]:
                temp[i][j] = 1 + temp[i - 1][j - 1]
            else:
                temp[i][j] = max(temp[i - 1][j], temp[i][j - 1])

    return temp[m][n]

A = "abcde"
B = "ace"
print(longest_common_subsequence(A, B))

C = "asd"
D = "dsf"
print(longest_common_subsequence(C, D))

E = "asde"
F = "esda"
print(longest_common_subsequence(E, F))