from utils.algebra import Algebra

print(
    Algebra.simplify_expression(
        "x+x+x"
    )
)

print(
    Algebra.expand_expression(
        "(x+2)*(x+3)"
    )
)

print(
    Algebra.factor_expression(
        "x**2+5*x+6"
    )
)

print(
    Algebra.solve_equation(
        "x**2-9"
    )
)

print(
    Algebra.differentiate(
        "x**3+5*x"
    )
)

print(
    Algebra.integrate(
        "x**2"
    )
)

print(
    Algebra.calculate_limit(
        "sin(x)/x",
        0
    )
)

print(
    Algebra.substitute(
        "x**2+10",
        "x",
        5
    )
)