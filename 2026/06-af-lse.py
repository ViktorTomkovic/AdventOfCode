# least square error

def solve_linear_system(matrix, rhs):
    """Solve a square system matrix * x = rhs using Gaussian elimination."""
    n = len(rhs)
    a = [matrix[i][:] + [rhs[i]] for i in range(n)]
    print('asf')
    print(matrix)
    print(rhs)

    # Gaussian elimination with partial pivoting
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(a[row][col]))
        if abs(a[pivot][col]) < 1e-12:
            raise ValueError("The point set does not determine a unique affine transform.")

        a[col], a[pivot] = a[pivot], a[col]

        pivot_value = a[col][col]
        for j in range(col, n + 1):
            a[col][j] /= pivot_value

        for row in range(n):
            if row != col:
                factor = a[row][col]
                for j in range(col, n + 1):
                    a[row][j] -= factor * a[col][j]
        print(a)

    return [a[i][n] for i in range(n)]


def affine_least_squares(source, target):
    """
    Fit source points to target points with an affine transform.

    source: [(x, y), ...]
    target: [(u, v), ...]
    Returns coefficients (a, b, e, c, d, f), where:
        u = a*x + b*y + e
        v = c*x + d*y + f
    """
    if len(source) != len(target):
        raise ValueError("source and target must contain the same number of points")
    if len(source) < 3:
        raise ValueError("At least three point pairs are required")

    # Each row corresponds to u = a*x + b*y + e
    # or v = c*x + d*y + f.
    normal = [[0.0] * 3 for _ in range(3)]
    rhs_u = [0.0] * 3
    rhs_v = [0.0] * 3

    for (x, y), (u, v) in zip(source, target):
        row = [x, y, 1.0]

        # Accumulate AᵀA and Aᵀb for each output coordinate.
        for i in range(3):
            rhs_u[i] += row[i] * u
            rhs_v[i] += row[i] * v
            for j in range(3):
                normal[i][j] += row[i] * row[j]

    print(normal)
    print(rhs_u)
    print(rhs_v)
    coeff_u = solve_linear_system(normal, rhs_u)  # a, b, e
    coeff_v = solve_linear_system(normal, rhs_v)  # c, d, f

    return (*coeff_u, *coeff_v)


def transform_point(point, coefficients):
    x, y = point
    a, b, e, c, d, f = coefficients
    return (a * x + b * y + e,
            c * x + d * y + f)

source = [(1, 1), (2, 1), (1, 2), (1.5, 1.5)]
target = [(4, 4), (0, 2), (3, -5), (1.5, 1.5)]

coeffs = affine_least_squares(source, target)
print(coeffs)
print(transform_point((0, -1), coeffs))

