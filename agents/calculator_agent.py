"""
calculator_agent_part1.py

Scientific Calculator Agent
Part 1A
"""

import streamlit as st

from sympy import (
    sympify,
    simplify,
    pretty,
    SympifyError
)

from utils.history import HistoryManager
from utils.exporter import Exporter
from utils.algebra import Algebra
from utils.matrix import MatrixCalculator
from utils.scientific import cbrt, square, cube, power, factorial, absolute, reciprocal, percentage, sin, cos, tan, \
    asin, acos, atan, sinh, cosh, tanh, log10, ln, exponential, sqrt
from utils.statistics import StatisticsCalculator
from utils.graph import GraphCalculator
from utils.finance import FinanceCalculator
from utils.converter import UnitConverter
from utils.number_theory import NumberTheory
from utils.advanced_math import AdvancedMath
from utils.dashboard import Dashboard
from utils.settings import Settings

# noinspection PyGlobalUndefined
def scientific_ui():

    global result
    st.subheader("🔬 Scientific Calculator")

    operation = st.selectbox(

        "Operation",

        [

            "Square Root",

            "Cube Root",

            "Square",

            "Cube",

            "Power",

            "Factorial",

            "Absolute",

            "Reciprocal",

            "Percentage",

            "sin",

            "cos",

            "tan",

            "asin",

            "acos",

            "atan",

            "sinh",

            "cosh",

            "tanh",

            "log10",

            "Natural Log",

            "Exponential"

        ]

    )

    number = st.number_input(

        "Number",

        value=10.0

    )

    power_value = None

    if operation == "Power":
        power_value = st.number_input(

            "Power",

            value=2.0

        )

    if st.button(

            "Calculate Scientific",

            use_container_width=True,

            key="scientific"

    ):

        try:

            if operation == "Square Root":

                result = sqrt(number)

            elif operation == "Cube Root":

                result = cbrt(number)

            elif operation == "Square":

                result = square(number)

            elif operation == "Cube":

                result = cube(number)

            elif operation == "Power":

                result = power(number, power_value)

            elif operation == "Factorial":

                result = factorial(int(number))

            elif operation == "Absolute":

                result = absolute(number)

            elif operation == "Reciprocal":

                result = reciprocal(number)

            elif operation == "Percentage":

                result = percentage(number)

            elif operation == "sin":

                result = sin(number)

            elif operation == "cos":

                result = cos(number)

            elif operation == "tan":

                result = tan(number)

            elif operation == "asin":

                result = asin(number)

            elif operation == "acos":

                result = acos(number)

            elif operation == "atan":

                result = atan(number)

            elif operation == "sinh":

                result = sinh(number)

            elif operation == "cosh":

                result = cosh(number)

            elif operation == "tanh":

                result = tanh(number)

            elif operation == "log10":

                result = log10(number)

            elif operation == "Natural Log":

                result = ln(number)

            elif operation == "Exponential":

                result = exponential(number)

            st.success("Calculation Successful")

            st.metric(

                "Answer",

                str(result)

            )

            HistoryManager.add(

                f"{operation}({number})",

                str(result)

            )

            st.download_button(

                "Download Result",

                data=f"{operation}({number}) = {result}",

                file_name="scientific_result.txt",

                mime="text/plain"

            )

        except Exception as e:

            st.error(str(e))


# noinspection PyGlobalUndefined
class CalculatorAgent:

    def __init__(self):

        HistoryManager.initialize()
        Settings.initialize()

        defaults = {

            "expression": "",
            "result": "",
            "pretty": "",
            "simplified": "",
            "graph_expression": "x**2",
            "history_search": ""

        }

        for key, value in defaults.items():

            st.session_state.setdefault(
                key,
                value
            )

        self.graph = GraphCalculator()

        self.search = ""

        self.export_type = "TXT"

    # -----------------------------------------------------

    def render(self):

        st.title("🧮 Scientific Calculator")

        st.caption(
            "Python • Streamlit • SymPy"
        )

        self.sidebar()

        (
            tab1,
            tab2,
            tab3,
            tab4,
            tab5,
            tab6,
            tab7,
            tab8,
            tab9,
            tab10,
            tab11,
            tab12,
            tab13,
            tab14,
            tab15

        ) = st.tabs(

            [

                "🧮 Basic",

                "🔬 Scientific",

                "📚 Algebra",

                "🔢 Matrix",

                "📊 Statistics",

                "📈 Graph",

                "💰 Finance",

                "📏 Converter",

                "🔢 Number Theory",

                "🧠 Advanced Math",

                "📊 Dashboard",

                "⚙ Settings",

                "ℹ About",

                "❓ Help",

                "📚 Formula Library"


            ]

        )

        with tab1:

            self.basic_ui()

        with tab2:

            scientific_ui()

        with tab3:

            self.algebra_ui()

        with tab4:

            self.matrix_ui()

        with tab5:

            self.statistics_ui()

        with tab6:

            self.graph_ui()

        with tab7:

            self.finance_ui()

        with tab8:

            self.converter_ui()

        with tab9:

            self.number_theory_ui()

        with tab10:
            self.advanced_math_ui()

        with tab11:
            self.dashboard_ui()

        with tab12:
            self.settings_ui()

        with tab13:
            self.about_ui()

        with tab14:
            self.help_ui()

        with tab15:
            self.formula_ui()

        st.divider()


        self.history_panel()

    # -----------------------------------------------------

    def sidebar(self):

        with st.sidebar:

            st.header("Scientific Calculator")

            st.metric(

                "Calculations",

                HistoryManager.count()

            )

            latest = HistoryManager.latest()

            if latest:

                st.success(

                    latest["expression"]

                )

            st.divider()

            self.search = st.text_input(

                "🔍 Search History",

                value=st.session_state.history_search

            )

            st.session_state.history_search = self.search

            st.divider()

            self.export_type = st.selectbox(

                "Export Format",

                [

                    "TXT",

                    "CSV",

                    "JSON",

                    "Markdown"

                ]

            )

            st.divider()

            st.subheader("Examples")

            st.code("""

25+30

(5+10)*4

sqrt(144)

factorial(5)

2**10

sin(pi/2)

cos(pi)

integrate(x**2,x)

diff(x**3,x)

""")

    # -----------------------------------------------------

    @staticmethod
    def dashboard_ui():

        history = HistoryManager.get_all()

        Dashboard.summary(history)

        st.divider()

        st.subheader("📋 Recent Calculations")

        if not history:
            st.info("History Empty")

            return

        for item in reversed(history[-10:]):
            st.info(

                f"""
    Expression

    {item['expression']}

    Result

    {item['result']}

    Time

    {item['timestamp']}
    """

            )

        st.divider()

        stats = Dashboard.operation_statistics(history)

        st.subheader("📈 Usage Statistics")

        for key, value in stats.items():
            st.metric(

                key,

                value

            )

    # -----------------------------------------------------
    @staticmethod
    def about_ui():

        st.subheader("ℹ About Scientific Calculator")

        st.markdown("""

    # 🧮 Scientific Calculator

    Professional Mathematical Toolkit built using

    - Python
    - Streamlit
    - SymPy
    - NumPy
    - Matplotlib

    ### Modules

    ✔ Basic Calculator

    ✔ Scientific Calculator

    ✔ Algebra

    ✔ Matrix

    ✔ Statistics

    ✔ Graph Plotter

    ✔ Finance Calculator

    ✔ Unit Converter

    ✔ Number Theory

    ✔ Advanced Mathematics

    ✔ Dashboard

    ✔ History

    ✔ Export

    """)

        st.info("Version : 4.0")

        st.success("Developed using Python + Streamlit")

    # -----------------------------------------------------

    @staticmethod
    def formula_ui():

        st.subheader("📚 Formula Library")

        formulas = {

            "Simple Interest":

                "SI=(P×R×T)/100",

            "Compound Interest":

                "CI=P(1+R/100)^T−P",

            "EMI":

                "EMI=P×R×(1+R)^N / ((1+R)^N−1)",

            "Quadratic":

                "(-b±√(b²−4ac))/2a",

            "Distance":

                "√((x₂-x₁)²+(y₂-y₁)²)",

            "Area Circle":

                "πr²",

            "Circumference":

                "2πr",

            "Mean":

                "Σx/n",

            "Variance":

                "Σ(x-μ)²/n",

            "Standard Deviation":

                "√Variance",

            "Speed":

                "Distance / Time",

            "Density":

                "Mass / Volume",

            "Pressure":

                "Force / Area",

            "Power":

                "Work / Time"

        }

        choice = st.selectbox(

            "Formula",

            list(formulas.keys())

        )

        st.code(formulas[choice])

        st.download_button(

            "Download Formula",

            formulas[choice],

            "formula.txt",

            "text/plain"

        )

    # -----------------------------------------------------

    @staticmethod
    def help_ui():

        st.subheader("❓ Help")

        st.markdown("""

    ## Basic Calculator

    Example

    25+30

    sqrt(144)

    sin(pi/2)

    2**10

    ---

    ## Matrix

    Example

    1 2

    3 4

    ---

    ## Statistics

    10,20,30,40

    ---

    ## Finance

    Principal = 100000

    Rate = 10

    Time = 5

    ---

    ## Converter

    Choose conversion

    Enter value

    Press Convert

    ---

    ## Graph

    Example

    x**2

    sin(x)

    cos(x)

    exp(x)

    """)

    # -----------------------------------------------------

    @staticmethod
    def settings_ui():

        st.subheader("⚙ Settings")

        st.session_state.theme = st.selectbox(

            "Theme",

            [

                "Light",

                "Dark"

            ],

            index=0 if Settings.theme() == "Light" else 1

        )

        st.session_state.precision = st.slider(

            "Decimal Precision",

            0,

            10,

            Settings.precision()

        )

        st.session_state.angle_mode = st.selectbox(

            "Angle Mode",

            [

                "Degrees",

                "Radians"

            ],

            index=0 if Settings.angle_mode() == "Degrees" else 1

        )

        st.session_state.history_limit = st.number_input(

            "Maximum History",

            10,

            1000,

            Settings.history_limit()

        )

        st.session_state.show_examples = st.checkbox(

            "Show Examples",

            value=Settings.show_examples()

        )

        st.success("Settings Updated")

    # -----------------------------------------------------

    @staticmethod
    def advanced_math_ui():

        global result
        st.subheader("🧠 Advanced Mathematics")

        operation = st.selectbox(

            "Operation",

            [

                "Equation Solver",

                "Derivative",

                "Integral",

                "Simplify",

                "Expand",

                "Factor",

                "Polynomial Roots",

                "Quadratic Solver"

            ]

        )

        expression = st.text_input(

            "Expression",

            value="x**2+5*x+6"

        )

        if operation == "Quadratic Solver":
            c1, c2, c3 = st.columns(3)

            with c1:
                a = st.number_input("a", value=1.0)

            with c2:
                b = st.number_input("b", value=5.0)

            with c3:
                c = st.number_input("c", value=6.0)

        if st.button(

                "Run Advanced Math",

                key="advanced",

                type="primary",

                use_container_width=True

        ):

            try:

                if operation == "Equation Solver":

                    result = AdvancedMath.solve_equation(

                        expression

                    )

                elif operation == "Derivative":

                    result = AdvancedMath.derivative(

                        expression

                    )

                elif operation == "Integral":

                    result = AdvancedMath.integral(

                        expression

                    )

                elif operation == "Simplify":

                    result = AdvancedMath.simplify(

                        expression

                    )

                elif operation == "Expand":

                    result = AdvancedMath.expand(

                        expression

                    )

                elif operation == "Factor":

                    result = AdvancedMath.factor(

                        expression

                    )

                elif operation == "Polynomial Roots":

                    result = AdvancedMath.polynomial_roots(

                        expression

                    )

                elif operation == "Quadratic Solver":

                    result = AdvancedMath.quadratic(

                        a,

                        b,

                        c

                    )

                st.success("Calculation Successful")

                st.code(str(result))

                HistoryManager.add(

                    operation,

                    str(result)

                )

                st.download_button(

                    "📥 Download Result",

                    data=str(result),

                    file_name="advanced_math.txt",

                    mime="text/plain"

                )

            except Exception as e:

                st.error(str(e))

    # -----------------------------------------------------
    @staticmethod
    def converter_ui():

        st.subheader("📏 Unit Converter")

        operation = st.selectbox(

            "Conversion",

            [

                "Meter → Kilometer",
                "Kilometer → Meter",
                "Meter → Centimeter",
                "Centimeter → Meter",
                "Inch → Centimeter",
                "Centimeter → Inch",
                "Foot → Meter",
                "Meter → Foot",

                "Kg → Gram",
                "Gram → Kg",
                "Kg → Pound",
                "Pound → Kg",

                "Celsius → Fahrenheit",
                "Fahrenheit → Celsius",
                "Celsius → Kelvin",
                "Kelvin → Celsius",

                "Km/h → m/s",
                "m/s → Km/h",

                "Hour → Minute",
                "Minute → Hour",
                "Day → Hour",
                "Hour → Day"

            ]

        )

        value = st.number_input(

            "Value",

            value=1.0

        )

        if st.button(

                "Convert",

                type="primary",

                key="converter"

        ):

            try:

                mapping = {

                    "Meter → Kilometer": UnitConverter.meter_to_kilometer,
                    "Kilometer → Meter": UnitConverter.kilometer_to_meter,
                    "Meter → Centimeter": UnitConverter.meter_to_centimeter,
                    "Centimeter → Meter": UnitConverter.centimeter_to_meter,
                    "Inch → Centimeter": UnitConverter.inch_to_cm,
                    "Centimeter → Inch": UnitConverter.cm_to_inch,
                    "Foot → Meter": UnitConverter.foot_to_meter,
                    "Meter → Foot": UnitConverter.meter_to_foot,

                    "Kg → Gram": UnitConverter.kg_to_gram,
                    "Gram → Kg": UnitConverter.gram_to_kg,
                    "Kg → Pound": UnitConverter.kg_to_pound,
                    "Pound → Kg": UnitConverter.pound_to_kg,

                    "Celsius → Fahrenheit": UnitConverter.celsius_to_fahrenheit,
                    "Fahrenheit → Celsius": UnitConverter.fahrenheit_to_celsius,
                    "Celsius → Kelvin": UnitConverter.celsius_to_kelvin,
                    "Kelvin → Celsius": UnitConverter.kelvin_to_celsius,

                    "Km/h → m/s": UnitConverter.kmh_to_ms,
                    "m/s → Km/h": UnitConverter.ms_to_kmh,

                    "Hour → Minute": UnitConverter.hour_to_minute,
                    "Minute → Hour": UnitConverter.minute_to_hour,
                    "Day → Hour": UnitConverter.day_to_hour,
                    "Hour → Day": UnitConverter.hour_to_day

                }

                result = mapping[operation](value)

                st.success("Conversion Successful")

                st.metric(

                    "Converted Value",

                    f"{result:.4f}"

                )

                HistoryManager.add(

                    operation,

                    str(result)

                )

                st.download_button(

                    "📥 Download",

                    str(result),

                    "conversion.txt",

                    "text/plain"

                )

            except Exception as e:

                st.error(str(e))


    # -----------------------------------------------------
    @staticmethod
    def number_theory_ui():

        global result
        st.subheader("🔢 Number Theory")

        operation = st.selectbox(

            "Operation",

            [

                "Prime Check",
                "Prime Generator",
                "GCD",
                "LCM",
                "Factorial",
                "Fibonacci",
                "Palindrome",
                "Armstrong",
                "Perfect Number",
                "Factors"

            ]

        )

        number1 = st.number_input(

            "First Number",

            value=10,

            step=1

        )

        number2 = None

        if operation in ["GCD", "LCM"]:
            number2 = st.number_input(

                "Second Number",

                value=20,

                step=1

            )

        if st.button(

                "Run",

                key="number_theory",

                type="primary",

                use_container_width=True

        ):

            try:

                if operation == "Prime Check":

                    result = NumberTheory.is_prime(number1)

                elif operation == "Prime Generator":

                    result = NumberTheory.primes(number1)

                elif operation == "GCD":

                    result = NumberTheory.gcd(

                        number1,

                        number2

                    )

                elif operation == "LCM":

                    result = NumberTheory.lcm(

                        number1,

                        number2

                    )

                elif operation == "Factorial":

                    result = NumberTheory.factorial(

                        number1

                    )

                elif operation == "Fibonacci":

                    result = NumberTheory.fibonacci(

                        number1

                    )

                elif operation == "Palindrome":

                    result = NumberTheory.palindrome(

                        number1

                    )

                elif operation == "Armstrong":

                    result = NumberTheory.armstrong(

                        number1

                    )

                elif operation == "Perfect Number":

                    result = NumberTheory.perfect(

                        number1

                    )

                elif operation == "Factors":

                    result = NumberTheory.factors(

                        number1

                    )

                st.success("Calculation Successful")

                st.code(str(result))

                HistoryManager.add(

                    operation,

                    str(result)

                )

                st.download_button(

                    "📥 Download",

                    data=str(result),

                    file_name="number_theory.txt",

                    mime="text/plain"

                )

            except Exception as e:

                st.error(str(e))
    # -----------------------------------------------------

    @staticmethod
    def basic_ui():

            st.subheader("Basic Calculator")

            expression = st.text_input(

                "Expression",

                value=st.session_state.expression,

                placeholder="(25+10)*5"

            )

            c1, c2, c3 = st.columns(3)

            with c1:

                calculate = st.button(

                    "🧮 Calculate",

                    use_container_width=True,

                    type="primary"

                )

            with c2:

                clear = st.button(

                    "🗑 Clear",

                    use_container_width=True

                )

            with c3:

                st.button(

                    "📥 Prepare Download",

                    use_container_width=True

                )

            if clear:
                st.session_state.expression = ""

                st.session_state.result = ""

                st.session_state.pretty = ""

                st.session_state.simplified = ""

                st.rerun()

            if calculate:

                if not expression.strip():
                    st.warning("Please enter an expression.")

                    return

                try:

                    expr = sympify(expression)

                    st.session_state.expression = expression

                    st.session_state.pretty = pretty(expr)

                    st.session_state.simplified = str(

                        simplify(expr)

                    )

                    st.session_state.result = str(

                        expr.evalf()

                    )

                    HistoryManager.add(

                        expression,

                        st.session_state.result

                    )

                except SympifyError:

                    st.error(

                        "Invalid Mathematical Expression"

                    )

                    return

                except ZeroDivisionError:

                    st.error(

                        "Division by zero."

                    )

                    return

                except Exception as e:

                    st.error(

                        str(e)

                    )

                    return

            if st.session_state.result:
                st.divider()

                st.success(

                    "Calculation Successful"

                )

                st.subheader("Input")

                st.code(

                    st.session_state.expression

                )

                st.subheader("Pretty Form")

                st.code(

                    st.session_state.pretty

                )

                st.subheader("Simplified")

                st.code(

                    st.session_state.simplified

                )

                c1, c2, c3 = st.columns(3)

                with c1:
                    st.metric(

                        "Answer",

                        st.session_state.result

                    )

                with c2:
                    st.metric(

                        "Characters",

                        len(

                            st.session_state.result

                        )

                    )

                with c3:
                    st.metric(

                        "Expression Length",

                        len(

                            st.session_state.expression

                        )

                    )

                st.code(

                    st.session_state.result

                )

                st.download_button(

                    "📥 Download Result",

                    data=f"""

        Expression

        {st.session_state.expression}

        Result

        {st.session_state.result}

        """,

                    file_name="result.txt",

                    mime="text/plain",

                    use_container_width=True

                )

            with st.expander(

                    "Examples"

            ):

                st.code("""

        25+10

        (25+10)*5

        2**10

        sqrt(144)

        factorial(5)

        sin(pi/2)

        cos(pi)

        tan(pi/4)

        sqrt(25)+50

        """)

    # -----------------------------------------------------

    # -----------------------------------------------------

    @staticmethod
    def algebra_ui():

        # noinspection PyGlobalUndefined
        global result
        st.subheader("📚 Algebra")

        expression = st.text_input(
            "Expression",
            "x**2+5*x+6",
            key="alg_expr"
        )

        operation = st.selectbox(

            "Operation",

            [

                "Simplify",

                "Expand",

                "Factor",

                "Solve",

                "Differentiate",

                "Integrate",

                "Evaluate"

            ],

            key="alg_operation"

        )

        if st.button(

                "Run Algebra",

                key="alg_btn",

                use_container_width=True

        ):

            try:

                if operation == "Simplify":

                    result = Algebra.simplify_expression(
                        expression
                    )

                elif operation == "Expand":

                    result = Algebra.expand_expression(
                        expression
                    )

                elif operation == "Factor":

                    result = Algebra.factor_expression(
                        expression
                    )

                elif operation == "Solve":

                    result = Algebra.solve_equation(
                        expression
                    )

                elif operation == "Differentiate":

                    result = Algebra.differentiate(
                        expression
                    )

                elif operation == "Integrate":

                    result = Algebra.integrate(
                        expression
                    )

                elif operation == "Evaluate":

                    result = Algebra.evaluate(
                        expression
                    )

                st.success("Success")

                st.code(str(result))

                HistoryManager.add(

                    f"{operation}: {expression}",

                    str(result)

                )

                st.download_button(

                    "Download",

                    data=str(result),

                    file_name="algebra.txt",

                    mime="text/plain",

                    key="alg_download"

                )

            except Exception as e:

                st.error(str(e))

    # -----------------------------------------------------

    # noinspection PyGlobalUndefined
    @staticmethod
    def matrix_ui():

        global matrixB, result
        st.subheader("🔢 Matrix Calculator")

        col1, col2 = st.columns(2)

        with col1:

            matrix_a = st.text_area(
                "Matrix A",
                value="1 2\n3 4",
                height=150
            )

        with col2:

            matrix_b = st.text_area(
                "Matrix B",
                value="5 6\n7 8",
                height=150
            )

        operation = st.selectbox(

            "Operation",

            [

                "Addition",
                "Subtraction",
                "Multiplication",
                "Transpose",
                "Inverse",
                "Determinant",
                "Rank",
                "Trace",
                "Eigenvalues",
                "Eigenvectors"

            ]

        )

        if st.button(

                "Calculate Matrix",

                key="matrix_calculate",

                type="primary",

                use_container_width=True

        ):

            try:

                A = [

                    list(map(float, row.split()))

                    for row in matrix_a.splitlines()

                    if row.strip()

                ]

                matrixA = MatrixCalculator.create(A)

                if operation in [

                    "Addition",
                    "Subtraction",
                    "Multiplication"

                ]:
                    B = [

                        list(map(float, row.split()))

                        for row in matrix_b.splitlines()

                        if row.strip()

                    ]

                    matrixB = MatrixCalculator.create(B)

                if operation == "Addition":

                    result = MatrixCalculator.add(

                        matrixA,

                        matrixB

                    )

                elif operation == "Subtraction":

                    result = MatrixCalculator.subtract(

                        matrixA,

                        matrixB

                    )

                elif operation == "Multiplication":

                    result = MatrixCalculator.multiply(

                        matrixA,

                        matrixB

                    )

                elif operation == "Transpose":

                    result = MatrixCalculator.transpose(

                        matrixA

                    )

                elif operation == "Inverse":

                    result = MatrixCalculator.inverse(

                        matrixA

                    )

                elif operation == "Determinant":

                    result = MatrixCalculator.determinant(

                        matrixA

                    )

                elif operation == "Rank":

                    result = MatrixCalculator.rank(

                        matrixA

                    )

                elif operation == "Trace":

                    result = MatrixCalculator.trace(

                        matrixA

                    )

                elif operation == "Eigenvalues":

                    result = MatrixCalculator.eigenvalues(

                        matrixA

                    )

                elif operation == "Eigenvectors":

                    result = MatrixCalculator.eigenvectors(

                        matrixA

                    )

                st.success("Calculation Successful")

                st.subheader("Result")

                st.code(str(result))

                HistoryManager.add(

                    operation,

                    str(result)

                )

                st.download_button(

                    "📥 Download Result",

                    data=str(result),

                    file_name="matrix_result.txt",

                    mime="text/plain",

                    key="matrix_download"

                )

            except Exception as e:

                st.error(f"Error : {e}")

        st.divider()

        st.markdown("### Example Matrix")

        st.code("""
    Matrix A

    1 2
    3 4

    Matrix B

    5 6
    7 8
    """)

    # -----------------------------------------------------

    def graph_ui(self):

        st.subheader("📈 Graph Plotter")

        expression = st.text_input(

            "Function",

            value=st.session_state.graph_expression,

            placeholder="x**2"

        )

        c1, c2 = st.columns(2)

        with c1:

            xmin = st.number_input(

                "X Min",

                value=-10.0

            )

        with c2:

            xmax = st.number_input(

                "X Max",

                value=10.0

            )

        grid = st.checkbox(

            "Show Grid",

            value=True

        )

        if st.button(

                "Plot Graph",

                key="plot_btn",

                use_container_width=True

        ):

            try:

                st.session_state.graph_expression = expression

                fig = self.graph.plot(

                    expression,

                    xmin,

                    xmax,

                    grid=grid

                )

                st.pyplot(fig)

                image = self.graph.temporary_image(fig)

                with open(image, "rb") as file:

                    st.download_button(

                        "Download PNG",

                        data=file.read(),

                        file_name="graph.png",

                        mime="image/png",

                        key="graph_download"

                    )

                self.graph.close(fig)

                HistoryManager.add(

                    f"Graph: {expression}",

                    "Graph Generated"

                )

            except Exception as e:

                st.error(str(e))

        st.divider()

        st.markdown("### Sample Functions")

        st.code("""

    x**2

    x**3

    sqrt(x)

    sin(x)

    cos(x)

    tan(x)

    exp(x)

    log(x)

    1/x

    abs(x)

    x**2+5*x+6

    sin(x)+cos(x)

    x**4-10*x**2

    """)

    # -----------------------------------------------------

    # noinspection PyGlobalUndefined
    @staticmethod
    def statistics_ui():

        global result
        st.subheader("📊 Statistics")

        numbers = st.text_area(

            "Enter Numbers (comma separated)",

            "10,20,30,40,50"

        )

        operation = st.selectbox(

            "Operation",

            [

                "Mean",

                "Median",

                "Mode",

                "Variance",

                "Population Variance",

                "Standard Deviation",

                "Population Standard Deviation",

                "Maximum",

                "Minimum",

                "Range",

                "Quartiles",

                "Interquartile Range",

                "Total",

                "Count"

            ],

            key="stats_operation"

        )

        if st.button(

                "Calculate Statistics",

                key="stats_btn",

                use_container_width=True

        ):

            try:

                data = [

                    float(x.strip())

                    for x in numbers.split(",")

                    if x.strip()

                ]

                if operation == "Mean":

                    result = StatisticsCalculator.mean(data)

                elif operation == "Median":

                    result = StatisticsCalculator.median(data)

                elif operation == "Mode":

                    result = StatisticsCalculator.mode(data)

                elif operation == "Variance":

                    result = StatisticsCalculator.variance(data)

                elif operation == "Population Variance":

                    result = StatisticsCalculator.population_variance(data)

                elif operation == "Standard Deviation":

                    result = StatisticsCalculator.standard_deviation(data)

                elif operation == "Population Standard Deviation":

                    result = StatisticsCalculator.population_standard_deviation(data)

                elif operation == "Maximum":

                    result = StatisticsCalculator.maximum(data)

                elif operation == "Minimum":

                    result = StatisticsCalculator.minimum(data)

                elif operation == "Range":

                    result = StatisticsCalculator.data_range(data)

                elif operation == "Quartiles":

                    result = StatisticsCalculator.quartiles(data)

                elif operation == "Interquartile Range":

                    result = StatisticsCalculator.interquartile_range(data)

                elif operation == "Total":

                    result = StatisticsCalculator.total(data)

                elif operation == "Count":

                    result = StatisticsCalculator.count(data)

                st.success("Calculation Successful")

                st.code(str(result))

                HistoryManager.add(

                    operation,

                    str(result)

                )

                st.download_button(

                    "Download Result",

                    str(result),

                    file_name="statistics.txt",

                    mime="text/plain",

                    key="stats_download"

                )

            except Exception as e:

                st.error(str(e))

    # -----------------------------------------------------

    @staticmethod
    def finance_ui():

        global result
        st.subheader("💰 Financial Calculator")

        operation = st.selectbox(

            "Financial Operation",

            [

                "Simple Interest",
                "Compound Interest",
                "EMI",
                "GST",
                "Discount",
                "Profit",
                "Loss",
                "Profit Percentage",
                "Loss Percentage"

            ],

            key="finance_operation"

        )

        value1 = st.number_input(

            "Value 1",

            min_value=0.0,

            value=1000.0

        )

        value2 = st.number_input(

            "Value 2",

            min_value=0.0,

            value=10.0

        )

        value3 = 1.0

        if operation in [

            "Simple Interest",

            "Compound Interest",

            "EMI"

        ]:
            value3 = st.number_input(

                "Value 3",

                min_value=1.0,

                value=12.0

            )

        if st.button(

                "Calculate",

                key="finance_btn",

                type="primary",

                use_container_width=True

        ):

            try:

                if operation == "Simple Interest":

                    result = FinanceCalculator.simple_interest(

                        value1,

                        value2,

                        value3

                    )

                elif operation == "Compound Interest":

                    result = FinanceCalculator.compound_interest(

                        value1,

                        value2,

                        value3

                    )

                elif operation == "EMI":

                    result = FinanceCalculator.emi(

                        value1,

                        value2,

                        int(value3)

                    )

                elif operation == "GST":

                    result = FinanceCalculator.gst(

                        value1,

                        value2

                    )

                elif operation == "Discount":

                    result = FinanceCalculator.discount(

                        value1,

                        value2

                    )

                elif operation == "Profit":

                    result = FinanceCalculator.profit(

                        value1,

                        value2

                    )

                elif operation == "Loss":

                    result = FinanceCalculator.loss(

                        value1,

                        value2

                    )

                elif operation == "Profit Percentage":

                    result = FinanceCalculator.profit_percentage(

                        value1,

                        value2

                    )

                elif operation == "Loss Percentage":

                    result = FinanceCalculator.loss_percentage(

                        value1,

                        value2

                    )

                st.success("Calculation Successful")

                st.metric(

                    "Result",

                    f"{result:.4f}"

                )

                HistoryManager.add(

                    operation,

                    str(result)

                )

                st.download_button(

                    "📥 Download Result",

                    data=f"{operation}: {result}",

                    file_name="finance_result.txt",

                    mime="text/plain",

                    key="finance_download"

                )

            except Exception as e:

                st.error(str(e))

    # -----------------------------------------------------

    def history_panel(self):

        st.divider()

        st.subheader("📜 Calculation History")

        history = HistoryManager.get_all()

        if self.search.strip():
            history = HistoryManager.search(
                self.search
            )

        if not history:
            st.info("No calculations found.")

            return

        # -------------------------
        # Statistics
        # -------------------------

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Calculations",
            len(history)
        )

        latest = history[-1]

        c2.metric(
            "Latest Result",
            latest["result"]
        )

        c3.metric(
            "Latest Expression",
            latest["expression"]
        )

        st.divider()

        # -------------------------
        # History Items
        # -------------------------

        for index, item in enumerate(history):

            with st.expander(

                    f"#{index + 1}  {item['expression']}"

            ):

                st.write(
                    f"**Expression:** {item['expression']}"
                )

                st.write(
                    f"**Result:** {item['result']}"
                )

                st.write(
                    f"**Time:** {item['timestamp']}"
                )

                c1, c2 = st.columns(2)

                with c1:
                    st.download_button(

                        "📥 Download",

                        data=f"""
    Expression

    {item['expression']}

    Result

    {item['result']}

    Time

    {item['timestamp']}
    """,

                        file_name=f"result_{index + 1}.txt",

                        mime="text/plain",

                        key=f"download_{index}"

                    )

                with c2:
                    if st.button(

                            "🗑 Delete",

                            key=f"delete_{index}"

                    ):
                        HistoryManager.delete(index)

                        st.rerun()

        st.divider()

        # -------------------------
        # Export
        # -------------------------

        if self.export_type == "TXT":

            export = Exporter.export_txt(history)

            filename = "history.txt"

            mime = "text/plain"

        elif self.export_type == "CSV":

            export = Exporter.export_csv(history)

            filename = "history.csv"

            mime = "text/csv"

        elif self.export_type == "JSON":

            export = Exporter.export_json(history)

            filename = "history.json"

            mime = "application/json"

        else:

            export = Exporter.export_markdown(history)

            filename = "history.md"

            mime = "text/markdown"

        st.download_button(

            "📥 Download Complete History",

            export,

            filename,

            mime,

            use_container_width=True

        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            if st.button(

                    "🗑 Clear History",

                    use_container_width=True

            ):
                HistoryManager.clear()

                st.rerun()

        with col2:

            st.info(

                f"Stored Items : {len(history)}"

            )

