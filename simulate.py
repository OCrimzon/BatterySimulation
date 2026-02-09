import numpy as np
from Battery.model import Battery
from Battery.parameters import defaultParameters

def runDischarge (current: float, dt: float = 1.0):
    batt = Battery(defaultParameters)

    time = []
    voltage = []
    soc = []

    t = 0.0

    while batt.soc > batt.params.socMin:
        v = batt.step(current, dt)

        time.append(t)
        voltage.append(v)
        soc.append(batt.soc)

        t += dt

    return np.array(time), np.array(voltage), np.array(soc)
