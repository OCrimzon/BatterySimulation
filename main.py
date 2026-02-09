#Main program

from simulate import runDischarge
from plots import plotResults

if __name__ == "__main__":
    time, voltage, soc = runDischarge(current = 1)
    plotResults(time, voltage, soc)