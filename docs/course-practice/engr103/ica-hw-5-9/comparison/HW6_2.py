# Lecture references (original excerpts and page images are on the study page):
# L06, PDF pages 16, 17.
# L05, PDF pages 5, 9, 12.
# Assignment formulas/parameters: HW 6, p. 2; adapted from ICA 6.2.
# """Tong Su | ENGR 103 ICA 6-2 | US lengths to metric, using if/elif."""
"""Tong Su | ENGR 103 HW 6-2 | Temperature conversion via if/elif."""


# def us2metlen(x, in_unit="in", out_unit="cm"):
def convtemp(t, in_unit="F", out_unit="C"):
    # """Convert x from in/ft/yd/mi/nmi to nm/um/mm/cm/m/km."""
    """Convert among F, C, K, R via absolute Kelvin temperature."""
    # if in_unit == "in":
    if in_unit == "F":
        # meters = x * 0.0254
        kelvin = (t + 459.67) * 5 / 9
    # elif in_unit == "ft":
    elif in_unit == "C":
        # meters = x * 0.3048
        kelvin = t + 273.15
    # elif in_unit == "yd":
    elif in_unit == "K":
        # meters = x * 0.9144
        kelvin = t
    # elif in_unit == "mi":
    elif in_unit == "R":
        # meters = x * 1609.344
    # elif in_unit == "nmi":
        # meters = x * 1852.0
        kelvin = t * 5 / 9
    else:
        raise ValueError(f"Unknown input unit: {in_unit}")
    if kelvin < 0:
        # raise ValueError(f"Unsupported US unit: {in_unit}")
        raise ValueError("Temperature cannot be below absolute zero.")
    # if out_unit == "nm":
    if out_unit == "F":
        # return meters / 1e-9
        return kelvin * 9 / 5 - 459.67
    # elif out_unit == "um":
    elif out_unit == "C":
        # return meters / 1e-6
        return kelvin - 273.15
    # elif out_unit == "mm":
    elif out_unit == "K":
        # return meters / 1e-3
        return kelvin
    # elif out_unit == "cm":
    elif out_unit == "R":
        # return meters / 1e-2
        return kelvin * 9 / 5
    # elif out_unit == "m":
        # return meters
    # elif out_unit == "km":
        # return meters / 1e3
    # raise ValueError(f"Unsupported metric unit: {out_unit}")
    raise ValueError(f"Unknown output unit: {out_unit}")


if __name__ == "__main__":
    # print(f"12 in = {us2metlen(12):.2f} cm")
    print(f"32 F = {convtemp(32):.2f} C")
