# Lecture references (original excerpts and page images are on the study page):
# L06, PDF pages 22, 23.
# L05, PDF pages 5, 9, 12.
# Assignment formulas/parameters: HW 6, p. 2; adapted from ICA 6.3.
# """Tong Su | ENGR 103 ICA 6-3 | Metric lengths to US, using match."""
"""Tong Su | ENGR 103 HW 6-3 | Temperature conversion via match."""


# def met2uslen(x, in_unit="cm", out_unit="in"):
def convtemp(t, in_unit="F", out_unit="C"):
    # """Convert x from nm/um/mm/cm/m/km to in/ft/yd/mi/nmi."""
    """Convert among F, C, K, R via absolute Kelvin temperature."""
    match in_unit:
        # case "nm": meters = x * 1e-9
        case "F": kelvin = (t + 459.67) * 5 / 9
        # case "um": meters = x * 1e-6
        case "C": kelvin = t + 273.15
        # case "mm": meters = x * 1e-3
        case "K": kelvin = t
        # case "cm": meters = x * 1e-2
        case "R": kelvin = t * 5 / 9
        # case "m": meters = x
        case _: raise ValueError(f"Unknown input unit: {in_unit}")
        # case "km": meters = x * 1e3
        # case _: raise ValueError(f"Unsupported metric unit: {in_unit}")
    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero.")
    match out_unit:
        # case "in": return meters / 0.0254
        case "F": return kelvin * 9 / 5 - 459.67
        # case "ft": return meters / 0.3048
        case "C": return kelvin - 273.15
        # case "yd": return meters / 0.9144
        case "K": return kelvin
        # case "mi": return meters / 1609.344
        case "R": return kelvin * 9 / 5
        # case "nmi": return meters / 1852.0
        case _: raise ValueError(f"Unknown output unit: {out_unit}")


        # case _: raise ValueError(f"Unsupported US unit: {out_unit}")
if __name__ == "__main__":
    # print(f"30.48 cm = {met2uslen(30.48):.2f} in")
    print(f"0 C = {convtemp(0, 'C', 'F'):.2f} F")
