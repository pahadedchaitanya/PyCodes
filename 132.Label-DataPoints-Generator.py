import json
import random
import math
import os


class DataGenerator:
    def __init__(self, x_min, x_max, y_min, y_max, n):
        self.x_min = x_min
        self.x_max = x_max
        self.y_min = y_min
        self.y_max = y_max
        self.n = n
        self.curve_name, self._raw_boundary = self._random_curve()
        self._b_min, self._b_max = self._scan_boundary()
        self.data = []

    def _random_curve(self):
        a = random.uniform(0.1, 2.0)
        b = random.uniform(0.1, 2.0)
        c = random.uniform(-5, 5)

        curves = [
            ("Linear:        y = {:.2f}x + {:.2f}".format(a, c),
             lambda x, a=a, c=c: a * x + c),

            ("Quadratic:     y = {:.2f}x² + {:.2f}".format(a, c),
             lambda x, a=a, c=c: a * x ** 2 + c),

            ("Cubic:         y = {:.2f}x³".format(a / 100),
             lambda x, a=a: (a / 100) * x ** 3),

            ("Quartic:       y = {:.2f}x⁴".format(a / 100),
             lambda x, a=a: (a / 100) * x ** 4),

            ("Quintic:       y = {:.2f}x⁵".format(a / 100),
             lambda x, a=a: (a / 100) * x ** 5),

            ("Sinusoidal:    y = {:.2f}·sin({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.sin(b * x)),

            ("Cosine:        y = {:.2f}·cos({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.cos(b * x)),

            ("Tangent:       y = {:.2f}·tanh({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.tanh(b * x)),

            ("Exponential:   y = {:.2f}·e^(x/{:.2f})".format(a, 10 * b),
             lambda x, a=a, b=b: a * math.exp(x / (10 * b))),

            ("Decay:         y = {:.2f}·e^(-x/{:.2f})".format(a, 10 * b),
             lambda x, a=a, b=b: a * math.exp(-x / (10 * b))),

            ("Square Root:   y = {:.2f}·√|x|".format(a),
             lambda x, a=a: a * math.sqrt(abs(x))),

            ("Cube Root:     y = {:.2f}·∛x".format(a),
             lambda x, a=a: a * math.copysign(abs(x) ** (1 / 3), x)),

            ("Logarithmic:   y = {:.2f}·log(|x|+1)".format(a),
             lambda x, a=a: a * math.log(abs(x) + 1)),

            ("Reciprocal:    y = {:.2f}/x".format(a),
             lambda x, a=a: a / x if x != 0 else float("nan")),

            ("Inverse Square: y = {:.2f}/x²".format(a),
             lambda x, a=a: a / (x ** 2) if x != 0 else float("nan")),

            ("Absolute:      y = {:.2f}·|x|".format(a),
             lambda x, a=a: a * abs(x)),

            ("Power:         y = {:.2f}·|x|^{:.2f}".format(a, b),
             lambda x, a=a, b=b: a * abs(x) ** b),

            ("Gaussian:      y = {:.2f}·e^(-x²/{:.2f})".format(a, 10 * b),
             lambda x, a=a, b=b: a * math.exp(-(x ** 2) / (10 * b))),

            ("Sigmoid:       y = {:.2f}/(1+e^(-{:.2f}x))".format(a, b),
             lambda x, a=a, b=b: a / (1 + math.exp(-b * x))),

            ("Hyperbolic Sinh:y = {:.2f}·sinh({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.sinh(b * x)),

            ("Hyperbolic Cosh:y = {:.2f}·cosh({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.cosh(b * x)),

            ("Mixed:         y = {:.2f}·sin(x) + {:.2f}x".format(a, b),
             lambda x, a=a, b=b: a * math.sin(x) + b * x),

            ("Damped Sine:   y = {:.2f}·e^(-|x|)·sin({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.exp(-abs(x)) * math.sin(b * x)),

            ("Sinc:          y = {:.2f}·sin(x)/x".format(a),
             lambda x, a=a: a * math.sin(x) / x if x != 0 else a),

            ("Parabolic Shift:y = {:.2f}(x-{:.2f})²".format(a, b),
             lambda x, a=a, b=b: a * (x - b) ** 2),

            ("V-Shaped Shift:y = {:.2f}·|x-{:.2f}|".format(a, b),
             lambda x, a=a, b=b: a * abs(x - b)),

            ("Sin²:          y = {:.2f}·sin²({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.sin(b * x) ** 2),

            ("Cos²:          y = {:.2f}·cos²({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.cos(b * x) ** 2),

            ("Logistic:      y = {:.2f}/(1+e^(-{:.2f}x))".format(a, b),
             lambda x, a=a, b=b: a / (1 + math.exp(-b * x))),

            ("Arctan:        y = {:.2f}·atan({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.atan(b * x)),

            ("Sine Cubed:    y = {:.2f}·sin³({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.sin(b * x) ** 3),

            ("Cosine Cubed:  y = {:.2f}·cos³({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.cos(b * x) ** 3),

            ("Sin Cos:       y = {:.2f}·sin({:.2f}x)·cos(x)".format(a, b),
             lambda x, a=a, b=b: a * math.sin(b * x) * math.cos(x)),

            ("Sin 2x:        y = {:.2f}·sin({:.2f}x²)".format(a, b),
             lambda x, a=a, b=b: a * math.sin(b * x ** 2)),

            ("Cos 2x:        y = {:.2f}·cos({:.2f}x²)".format(a, b),
             lambda x, a=a, b=b: a * math.cos(b * x ** 2)),

            ("Damped Cosine: y = {:.2f}·e^(-|x|)·cos({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.exp(-abs(x)) * math.cos(b * x)),

            ("Gaussian Shift: y = {:.2f}·e^(-(x-{:.2f})²)".format(a, b),
             lambda x, a=a, b=b: a * math.exp(-(x - b) ** 2)),

            ("Gaussian Wide:  y = {:.2f}·e^(-x²/{:.2f})".format(a, 10 * b),
             lambda x, a=a, b=b: a * math.exp(-(x ** 2) / (10 * b))),

            ("Lorentzian:     y = {:.2f}/(1+x²)".format(a),
             lambda x, a=a: a / (1 + x ** 2)),

            ("Cauchy Shift:   y = {:.2f}/(1+(x-{:.2f})²)".format(a, b),
             lambda x, a=a, b=b: a / (1 + (x - b) ** 2)),

            ("Exponential Decay:y = {:.2f}·e^(-{:.2f}|x|)".format(a, b),
             lambda x, a=a, b=b: a * math.exp(-b * abs(x))),

            ("Double Exp:     y = {:.2f}·e^(-{:.2f}x²)".format(a, b),
             lambda x, a=a, b=b: a * math.exp(-b * x ** 2)),

            ("Softplus:       y = log(1+e^({:.2f}x))".format(b),
             lambda x, b=b: math.log(1 + math.exp(b * x))),

            ("ELU:            y = {:.2f}·x (x≥0)".format(a),
             lambda x, a=a: a * x if x >= 0 else a * (math.exp(x) - 1)),

            ("ReLU:           y = {:.2f}·max(0,x)".format(a),
             lambda x, a=a: a * max(0, x)),

            ("Leaky ReLU:     y = {:.2f}·max(x,.01x)".format(a),
             lambda x, a=a: a * (x if x >= 0 else 0.01 * x)),

            ("Sign:           y = {:.2f}·sign(x)".format(a),
             lambda x, a=a: a * (1 if x > 0 else -1 if x < 0 else 0)),

            ("Step:           y = {:.2f}·H(x)".format(a),
             lambda x, a=a: a if x >= 0 else 0),

            ("Smooth Step:    y = {:.2f}·(3x²-2x³)".format(a),
             lambda x, a=a: a * (3 * x ** 2 - 2 * x ** 3)),

            ("Arcsin:         y = {:.2f}·asin(x)".format(a),
             lambda x, a=a: a * math.asin(max(-1, min(1, x)))),

            ("Arccos:         y = {:.2f}·acos(x)".format(a),
             lambda x, a=a: a * math.acos(max(-1, min(1, x)))),

            ("Arctan:         y = {:.2f}·atan({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.atan(b * x)),

            ("Sinh:           y = {:.2f}·sinh({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.sinh(b * x)),

            ("Cosh:           y = {:.2f}·cosh({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.cosh(b * x)),

            ("Coth:           y = {:.2f}·coth({:.2f}x)".format(a, b),
             lambda x, a=a, b=b:
                 a / math.tanh(b * x) if x != 0 else float("nan")),

            ("Inverse:        y = {:.2f}/x".format(a),
             lambda x, a=a: a / x if x != 0 else float("nan")),

            ("Inverse Cubic:  y = {:.2f}/x³".format(a),
             lambda x, a=a: a / x ** 3 if x != 0 else float("nan")),

            ("Inverse Root:   y = {:.2f}/√|x|".format(a),
             lambda x, a=a: a / math.sqrt(abs(x)) if x != 0 else float("nan")),

            ("Rational:       y = {:.2f}x/(1+x²)".format(a),
             lambda x, a=a: a * x / (1 + x ** 2)),

            ("Rational Cubic: y = {:.2f}x³/(1+x²)".format(a),
             lambda x, a=a: a * x ** 3 / (1 + x ** 2)),

            ("Fractional:     y = {:.2f}x/(1+|x|)".format(a),
             lambda x, a=a: a * x / (1 + abs(x))),

            ("Softsign:       y = {:.2f}x/(1+|x|)".format(a),
             lambda x, a=a: a * x / (1 + abs(x))),

            ("Sigmoid Shift:  y = {:.2f}/(1+e^(-x))+{:.2f}".format(a, b),
             lambda x, a=a, b=b: a / (1 + math.exp(-x)) + b),

            ("Tanh Shift:     y = {:.2f}·tanh(x)+{:.2f}".format(a, b),
             lambda x, a=a, b=b: a * math.tanh(x) + b),

            ("Sine Envelope:  y = {:.2f}x·sin(x)".format(a),
             lambda x, a=a: a * x * math.sin(x)),

            ("Cos Envelope:   y = {:.2f}x·cos(x)".format(a),
             lambda x, a=a: a * x * math.cos(x)),

            ("Quadratic Sin:  y = {:.2f}x²·sin(x)".format(a),
             lambda x, a=a: a * x ** 2 * math.sin(x)),

            ("Oscillating Exp: y = {:.2f}e^(x/{:.2f})sin(x)".format(a, 10 * b),
             lambda x, a=a, b=b: a * math.exp(x / (10 * b)) * math.sin(x)),

            ("Modulated Sine: y = {:.2f}sin(x)cos({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.sin(x) * math.cos(b * x)),

            ("Absolute Sine:  y = {:.2f}|sin({:.2f}x)|".format(a, b),
             lambda x, a=a, b=b: a * abs(math.sin(b * x))),

            ("Absolute Cos:   y = {:.2f}|cos({:.2f}x)|".format(a, b),
             lambda x, a=a, b=b: a * abs(math.cos(b * x))),

            ("Sawtooth:       y = {:.2f}(x-floor(x))".format(a),
             lambda x, a=a: a * (x - math.floor(x))),

            ("Triangle Wave:  y = {:.2f}|2(x-floor(x+.5))|".format(a),
             lambda x, a=a: a * abs(2 * (x - math.floor(x + 0.5)))),

            ("Polynomial Mix: y = {:.2f}x³+{:.2f}x".format(a, b),
             lambda x, a=a, b=b: a * x ** 3 + b * x),

            ("Quadratic Mix:  y = {:.2f}x²+{:.2f}x".format(a, b),
             lambda x, a=a, b=b: a * x ** 2 + b * x),

            ("Cubic Shift:    y = {:.2f}(x-{:.2f})³".format(a, b),
             lambda x, a=a, b=b: a * (x - b) ** 3),

            ("Sin + Cos:      y = {:.2f}sin(x)+{:.2f}cos(x)".format(a, b),
             lambda x, a=a, b=b: a * math.sin(x) + b * math.cos(x)),

            ("Sin + Exp:      y = {:.2f}sin(x)+e^({:.2f}x)".format(a, b),
             lambda x, a=a, b=b: a * math.sin(x) + math.exp(b * x)),

            ("Log + Linear:   y = {:.2f}log(|x|+1)+{:.2f}x".format(a, b),
             lambda x, a=a, b=b: a * math.log(abs(x) + 1) + b * x),

            ("Root + Linear:  y = {:.2f}√|x|+{:.2f}x".format(a, b),
             lambda x, a=a, b=b: a * math.sqrt(abs(x)) + b * x)
        ]

        return random.choice(curves)

    def _scan_boundary(self):
        samples = [self.x_min + (self.x_max - self.x_min) * i / 499 for i in range(500)]
        values = []
        for x in samples:
            try:
                v = self._raw_boundary(x)
                if math.isfinite(v):
                    values.append(v)
            except (ValueError, OverflowError, ZeroDivisionError):
                pass
        if not values:
            return self.y_min, self.y_max
        return min(values), max(values)

    def boundary(self, x):
        try:
            raw = self._raw_boundary(x)
            if not math.isfinite(raw):
                return (self.y_min + self.y_max) / 2
            if self._b_max == self._b_min:
                return (self.y_min + self.y_max) / 2
            normalized = (raw - self._b_min) / (self._b_max - self._b_min)
            return self.y_min + normalized * (self.y_max - self.y_min)
        except (ValueError, OverflowError, ZeroDivisionError):
            return (self.y_min + self.y_max) / 2

    def _label(self, x, y):
        return 1 if y > self.boundary(x) else 0

    def _check_balance(self):
        ones  = sum(1 for d in self.data if d["label"] == 1)
        zeros = len(self.data) - ones
        ratio = ones / len(self.data)
        return ones, zeros, ratio

    def generate(self):
        self.data = [
            {
                "x": round(x := random.uniform(self.x_min, self.x_max), 4),
                "y": round(y := random.uniform(self.y_min, self.y_max), 4),
                "label": self._label(x, y)
            }
            for _ in range(self.n)
        ]
        ones, zeros, ratio = self._check_balance()
        print(f"Label Balance → 1s: {ones}  |  0s: {zeros}  |  Ratio: {ratio:.2%}")

    def save(self, filename="E:\\CP Vault\\Buffer\\Datasets\\JSON\\labelpoints.json"):
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        with open(filename, "w") as f:
            json.dump(self.data, f, indent=4)
        print(f"Saved {self.n} data points to '{filename}'")

    def __str__(self):
        return (f"DataGenerator(\n"
                f"  x       = [{self.x_min}, {self.x_max}]\n"
                f"  y       = [{self.y_min}, {self.y_max}]\n"
                f"  points  = {self.n}\n"
                f"  curve   = {self.curve_name}\n"
                f")")

    def __repr__(self):
        return self.__str__()


def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid. Enter a numeric value.")


def get_int(prompt, min_val=None):
    while True:
        try:
            val = int(input(prompt))
            if min_val and val < min_val:
                print(f"Must be at least {min_val}.")
            else:
                return val
        except ValueError:
            print("Invalid. Enter an integer.")


def main():
    print("===== Separable Data Point Generator =====")
    print()

    x_min = get_float("Enter X min: ")
    x_max = get_float("Enter X max: ")
    while x_max <= x_min:
        print("X max must be greater than X min.")
        x_max = get_float("Enter X max: ")

    y_min = get_float("Enter Y min: ")
    y_max = get_float("Enter Y max: ")
    while y_max <= y_min:
        print("Y max must be greater than Y min.")
        y_max = get_float("Enter Y max: ")

    n = get_int("Enter number of data points (minimum 100): ", min_val=100)

    generator = DataGenerator(x_min, x_max, y_min, y_max, n)

    print()
    print(generator)
    print()

    generator.generate()
    generator.save()


main()
