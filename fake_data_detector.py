def det2(A):
    return A[0][0]*A[1][1] - A[0][1]*A[1][0]
def det3(A):
    a, b, c = A[0]
    d, e, f = A[1]
    g, h, i = A[2]
    return (a*e*i + b*f*g + c*d*h) - (c*e*g + b*d*i + a*f*h)

def rank_by_minors(M):
    rows = len(M)
    cols = len(M[0])

    found_nonzero = False
    for r in range(rows):
        for c in range(cols):
            if M[r][c] != 0:
                found_nonzero = True
                break
        if found_nonzero:
            break

    if not found_nonzero:
        return 0

    rank = 1

    if rows >= 2 and cols >= 2:
        found2 = False
        for r1 in range(rows):
            for r2 in range(r1 + 1, rows):
                for c1 in range(cols):
                    for c2 in range(c1 + 1, cols):
                        sub2 = [
                            [M[r1][c1], M[r1][c2]],
                            [M[r2][c1], M[r2][c2]]
                        ]
                        if det2(sub2) != 0:
                            found2 = True
                            break
                    if found2:
                        break
                if found2:
                    break
            if found2:
                break

        if found2:
            rank = 2

    if rows >= 3 and cols >= 3:
        if det3(M) != 0:
            return 3

    return rank

def duplicate_ratio(M):
    duplicates = 0
    for i in range(len(M)):
        found = False
        for j in range(i + 1, len(M)):
            if M[i] == M[j]:
                found = True
                break
        if found:
            duplicates += 1
    return duplicates / len(M)

def det_zero_rate(M):
    if det3(M) == 0:
        return 1.0
    else:
        return 0.0
    
def analyze(M):
    rows = len(M)
    cols = len(M[0])
    r = rank_by_minors(M)
    max_rank = min(rows, cols)
    rank_ratio = r / max_rank

    dup = duplicate_ratio(M)
    det0 = det_zero_rate(M)

    score = (1 - rank_ratio) * 0.6 + dup * 0.3 + det0 * 0.1
    print("\n--- RESULTS ---")
    print(f"Rows: {rows}  Cols: {cols}        # matrisin ölçüsü")
    print(f"Rank: {r}                    # müstəqil ölçü sayı")
    print(f"Rank ratio: {rank_ratio:.2f}           # 1.00=normal, aşağı=şübhəli")
    print(f"Duplicate ratio: {dup:.2f}       # eyni sətir faizi")
    print(f"det == 0 rate: {det0:.2f}          # determinant 0-dırmı?")
    print(f"Suspicion score: {score:.2f}      # 0=normal, 1=çox şübhəli")

    if score < 0.20:
        verdict = "NORMAL"
    elif score < 0.50:
        verdict = "SUSPICIOUS"
    else:
        verdict = "HIGHLY SUSPICIOUS"

    print(f"Verdict: {verdict}")            
          
M = [
    [1, 2, 3],
    [2, 4, 6],  
    [1, 1, 1]
]

analyze(M)
