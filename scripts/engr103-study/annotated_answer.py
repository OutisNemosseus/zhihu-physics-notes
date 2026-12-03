"""Pair only the teaching changes with the ICA lines they replace.

Each pair contains unique statement prefixes from the matching ICA and HW.
Mechanical renames, labels, metadata and removed examples stay out of the diff.
"""
from io import StringIO
from tokenize import NEWLINE, generate_tokens

PAIRS = {
    "5_1": [("def dotproduct", "def poldist"), ("return scalar", "return sqrt")],
    "5_2": [("def prohvt", "def cylsav"), ("return h, v, t", "return 2 * np.pi")],
    "5_3": [("def prohvt", "def ellipse"), ("t = np.linspace", "x = np.linspace"), ("return h, v, t", "return x, y")],
    "6_1": [("v0, angle, g =", "a, b ="), ("t = np.linspace", "x = np.linspace"), ("y = v0", "y = a *"), ("return line, point", "return line, point, label"), ("animation = FuncAnimation", "animation = FuncAnimation")],
    "6_2": [("def us2metlen", "def convtemp"), ('if in_unit == "in"', 'if in_unit == "F"'), ("meters = x * 0.0254", "kelvin = (t +"), ("return meters / 1e-9", "return kelvin * 9 / 5 -")],
    "6_3": [("def met2uslen", "def convtemp"), ('case "cm": meters', 'case "C": kelvin'), ('case "in": return', 'case "F": return')],
    "7_1": [("def hcdcalc", "def triarea"), ("return ((values", "for a, b, angle")],
    "7_2": [("def rowcol", "def pasm"), ("matrix = np.empty", "matrix = np.ones"), ("matrix[i - 1, j - 1] =", "matrix[i, j] =")],
    "7_3": [("def fib", "def sumdig"), ("values.append", "return num %")],
    "8_1": [("def file_write2", "def filewrite"), ("f.write(f'{t[i]},", "f.write(f'{theta[i]"), ("def file_read", "def fileread"), ("ax1 = plt.subplot", "ax1 = plt.subplot")],
    "8_2": [("def file_write_csv", "def filewritecsv"), ("def file_read_csv", "def filereadcsv")],
    "8_3": [("def file_write_excel", "def filewriteexcel"), ("def file_read_excel", "def filereadexcel")],
    "8_4": [("def file_write_excel_mult", "def filewriteexcelm"), ("def file_read_excel_mult", "def filereadexcelm"), ("ax1 = plt.subplot", "ax1 = plt.subplot")],
    "9_1": [("A = np.array", "A = np.array"), ("B = np.array", "B = np.array")],
    "9_2": [("N = ", "N = "), ("ts = np.linspace", "ts = np.linspace"), ("xs = ", "xs = "), ("deriv = ", "deriv = ")],
    "9_3": [("f = lambda", "f = lambda"), ("intf = lambda", "intf = lambda"), ("a = ", "a = "), ("b = ", "b = ")],
    "9_4": [("df = pd.read_csv", "df = pd.read_csv"), ("degree = ", "degree = ")],
}
SAMPLES = [("t = np.linspace", "theta = np.linspace"), ("v1 = 8 *", "y1 = 3 *"), ("v2 = 12 *", "y2 = 7 *")]


def annotated_answer(ica, hw, key):
    old, new = ica.splitlines(True), hw.splitlines(True)
    ends = [t.end[0] for t in generate_tokens(StringIO(ica).readline) if t.type == NEWLINE]
    insertions = {}
    for before, after in PAIRS[key] + (SAMPLES if key.startswith("8_") else []):
        start, = (i for i, line in enumerate(old) if line.lstrip().startswith(before))
        dest, = (i for i, line in enumerate(new) if line.lstrip().startswith(after))
        end = next(n for n in ends if n > start)
        indent = old[start][:len(old[start]) - len(old[start].lstrip())]
        insertions[dest] = "".join(indent + "# " + line[len(indent):] for line in old[start:end])
    return "".join(insertions.get(i, "") + line for i, line in enumerate(new))
