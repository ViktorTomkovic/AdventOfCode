def affine_from_three_points(source, target):
    # Each source row is [x, y, 1].
    # We solve for the two target coordinates u and v together.
    a = [
        [source[i][0], source[i][1], 1.0, target[i][0], target[i][1]]
        for i in range(3)
    ]

    print(a)

    # Gaussian elimination with partial pivoting.
    for col in range(3):
        print(["col", col])
        pivot = max(range(col, 3), key=lambda row: abs(a[row][col]))
        print(a)
        print(pivot)
        if abs(a[pivot][col]) < 1e-12:
            raise ValueError("The three source points are collinear.")

        a[col], a[pivot] = a[pivot], a[col]
        print(a)

        pivot_value = a[col][col]
        a[col] = [value / pivot_value for value in a[col]]
        print(a)

        for row in range(3):
            if row != col:
                factor = a[row][col]
                a[row] = [
                    a[row][j] - factor * a[col][j]
                    for j in range(5)
                ]
        print("after factor")
        print(a)

    # The solved rows give the coefficients for x, y, and the constant:
    # [a, c], [b, d], [e, f]
    coefficients = [row[3:5] for row in a]
    return coefficients


def transform_point(point, coefficients):
    x, y = point
    (a, c), (b, d), (e, f) = coefficients

    u = a * x + b * y + e
    v = c * x + d * y + f
    return u, v


source = [(1, 1), (2, 1), (1, 2)]
target = [(4, 4), (0, 2), (3, -5)]

coefficients = affine_from_three_points(source, target)
print("Coefficients:", coefficients)

point = (0, -1)
print("Transformed point:", transform_point(point, coefficients))

