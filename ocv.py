#Open Circuit Voltage approximation:
def ocv_from_soc(soc: float) -> float:
    """
    Open Circuit voltage as a function of SoC
    Simple linear approximation
    """
    soc = max(0.0, min(1.0, soc)) #clamp
    vMin = 3.0
    vMax = 4.2
    return vMin + soc * (vMax - vMin)