"""Independent direct integer census; no affine n0 elimination from arithmetic.py."""


def balanced_pairs(total, q):
    # Explicitly construct the balanced distribution instead of its product formula.
    degrees = [total // q + (i < total % q) for i in range(q)]
    return sum(d*(d-1) for d in degrees)


def census(n):
    """Combined model in legacy loop order; retain only first n0 per slice."""
    need = n*(2740-n)
    slack = 1576*n - need
    for q in range(1, min(n//5, slack//920)+1):
        pairs = q*(q-1)
        left = slack - 920*q
        for n3 in range(min(pairs//6, left//16, n-5*q)+1):
            if 4*balanced_pairs(3*n3, q) > pairs:
                continue
            for n2 in range(min((left-16*n3)//226, (pairs-6*n3)//2, n-5*q-n3)+1):
                D = 2*n2 + 6*n3
                extra = max(0, balanced_pairs(D, q)-6*n3)
                # Descending P is strictly ascending n0 at fixed (q,n2,n3).
                for P in range(min(n//5, (n+n2+2*n3-2*q)//8), q-1, -1):
                    A = P-q
                    C = 5*P-2*A
                    B = 3*n//2-10*P+A
                    n1 = C-2*n2-3*n3
                    n0 = n-5*P-n1-n2-n3
                    if min(n0,n1,B) < 0:
                        continue
                    if 196*n0 + 226*n2 + 16*n3 > left:
                        break                    # n0 grows by eight with each decrement of P.
                    if 2*B != 3*n0+2*n1+n2:
                        raise AssertionError('degree identity')
                    low = max(0, 2*B-6*n0, 4*(2*C-2*B-D))
                    E = low + low%2
                    if D+E+extra > pairs:
                        continue
                    S = 10240*P-392*A+920*B-286*n2-68*D-20*E
                    if S >= need:
                        yield (q,n0,n2,n3,P,B,E)
                        break
