# 2 points to choose on the first quadrant
# 3rd point i n origin

# Count up the right angle triangles

# canonical triangle
# leftmost bottom most ordering
# origin first
# leftmost point
# and then the other point
# same x, then lower y first

# norm is
# sort the tuples

# reduced repr -> 2 point
# the sides are
# P vector
# Q - P vector
# -Q vector

# P dot Q = 0, right angle at origin -> Q-P hypo
# P dot (Q-P) = 0 -> PQ = PP -> |P||Q|cos theta = |P|^2 -> right angle Q hypo
# (Q-P) dot -Q = 0 -> -QQ+PQ = 0 = PQ = QQ -> |P||Q|cos theta = |Q|^2 -> P hypo

# Satisfy any 1 and it works
# 3383901 triangles to check till 50

# A better method is constructive
# Where you move one point and extend rays

# Solution to double to counting
# only go over canonical triangles

from itertools import product


m = 50
points =  sorted(product(range(m + 1), range(m + 1)))[1:]

def dotchk(a: tuple[int, int], b: tuple[int, int]):
    PQ = (a[0] * b[0] + a[1] * b[1])
    PP = a[0] * a[0] + a[1] * a[1]
    QQ = b[0] * b[0] + b[1] * b[1]
    return (PQ == 0) or (PQ == PP) or (PQ == QQ)


ans = 0
for i, P in enumerate(points):
    for j in range(i + 1, len(points)):
        Q = points[j]
        ans += dotchk(P, Q)

print(ans)