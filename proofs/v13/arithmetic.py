"""Exact finite necessary-condition census. No graph realizability is asserted."""


def ceildiv(num, den):
    return -((-num)//den)


def min_pairs(total, q):
    """Min sum s_i(s_i-1) for q nonnegative integer entries with this total."""
    m,r=divmod(total,q)
    return m*(total+r-q)


def survivors(n, mode):
    """Yield feasible q,n0,n2,n3,P,B,E_low rows (least n0 per q,n2,n3)."""
    required = n*(2740-n)
    # q=0: P=0 and S<=1380n, contradictory for n<1360.
    assert n < 1360
    if mode not in ('basic', 'incidence', 'combined', 'local'):
        raise ValueError(mode)
    # S<=1576n-920q-196n0-226n2-16n3, because E>=0.
    surplus = 1576*n-required
    for q in range(1,min(n//5,surplus//920)+1):
        T=q*(q-1)
        budget=surplus-920*q
        for c in range(min(T//6, budget//16, n-5*q)+1):
            if mode != 'basic' and 4*min_pairs(3*c,q)>T:
                continue
            for b in range(min((budget-16*c)//226, (T-6*c)//2,n-5*q-c)+1):
                D=2*b+6*c
                extra=max(0,min_pairs(D,q)-6*c) if mode in ('combined','local') else 0
                maxE=T-D-extra
                if maxE<0:
                    continue
                # All entries are affine in a=n0; n1, B and E bounds use 4E units.
                # Each pair (const, coef) stands for const+coef*a >= 0.
                C1=3*n-13*b-18*c+10*q  # 8*n1 = C1-3*a
                C2=3*n-9*b-18*c+10*q   # 8*B  = C2+9*a
                base=budget-226*b-16*c  # S(E=0)-required = base-196*a
                lowerE=[(0,0), (C2,-15), (16*b,-48)] # ceil not needed: divisible by 4
                if mode=='local':
                    lowerE.append((C1+8*b,-3-4*q))
                inequalities=[(C1,-3),(C2,9), (n+b+2*c-10*q,-1)] # n1,B,P-q >=0
                for r,s in lowerE:
                    inequalities.extend(((4*maxE-r,-s),(base-5*r,-196-5*s)))
                lo,hi=0,n
                for constant,coefficient in inequalities:
                    if coefficient>0:
                        lo=max(lo,ceildiv(-constant,coefficient))
                    elif coefficient<0:
                        hi=min(hi, constant//(-coefficient))
                    elif constant<0:
                        hi=-1
                a=lo+(n+b+2*c-2*q-lo)%8  # P integral; then n1,B also integral
                if a>hi:
                    continue
                P=(n+b+2*c-a-2*q)//8
                B=(C2+9*a)//8
                n1=(C1-3*a)//8
                assert a+b+c+n1==n-5*P and 3*P+2*q==n1+2*b+3*c and 2*B==3*a+2*n1+b
                E4=max(r+s*a for r,s in lowerE)
                # E is even; include exact parity even if a lower bound were odd.
                E=2*ceildiv(E4,8)
                if E>maxE or base-196*a-20*E<0:
                    # Current lowerE terms are even E, except the optional local term.
                    # For that term, parity is constant under a -> a+8, so a second
                    # affine test uses its upward correction to the next multiple of 8.
                    if mode!='local':
                        raise AssertionError((n,q,a,b,c,E4))
                    r,s=lowerE[-1]
                    lowerE[-1]=(r+(-(r+s*a))%8,s)
                    lo=max(lo,ceildiv(lowerE[-1][0]-4*maxE,-s),
                           ceildiv(5*lowerE[-1][0]-base,-196-5*s) if -196-5*s>0 else lo)
                    if -196-5*s<0:
                        hi=min(hi,(base-5*lowerE[-1][0])//(196+5*s))
                    elif -196-5*s==0 and base<5*lowerE[-1][0]:
                        hi=-1
                    a=lo+(n+b+2*c-2*q-lo)%8
                    if a>hi:
                        continue
                    P=(n+b+2*c-a-2*q)//8
                    B=(C2+9*a)//8
                    E=max(r+s*a for r,s in lowerE)//4
                    assert E<=maxE and base-196*a-20*E>=0
                yield (q,a,b,c,P,B,E)
