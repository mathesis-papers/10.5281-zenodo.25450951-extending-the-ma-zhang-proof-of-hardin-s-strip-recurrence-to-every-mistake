Extending the Ma–Zhang proof of Hardin's strip recurrence to every mistake count
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex or run pdflatex note.tex twice.
The bibliography is part of note.tex.

Run python3 verify.py with Python 3.12 and SymPy 1.14.0.
The expected SHA-256 of standard output with LF line endings is
a1f5bf96b7aa8e72d85d0cf74bc5ad9c5f34abb0e7a79779bf1062f7a4e5b1c0

C fixes the width and R fixes the height. The program enumerates all slices and
counts successors under simultaneous color permutation and reversal. It drops
costs above two and source slices whose initial cost exceeds two since no path
of total cost at most two can use them. It computes det(I-xB) from the reversed
characteristic polynomial and uses integer arithmetic for the transfer.
Arrays with a single color contribute the correction in Section 2.

For each of the twelve strips the gcd for the labelled one-mistake numerator
is 1. Lemma 2 then gives the denominator at every fixed count. The calculation
uses lengths up to 3 times the number of proper types plus 3, at most 213.
Polynomials are displayed in ascending degree. The last nonzero coefficient of
the two-mistake numerator for six columns is 128 in degree 30.
HardinA229635.result covers the recurrence for n >= 31. Section 4 links the
theorem and its coefficient definition. Sections 2 and 3 give the algebraic
proof of minimality and specify the finite calculations.
