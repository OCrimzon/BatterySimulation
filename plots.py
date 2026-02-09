#Plots
import matplotlib.pyplot as plt

def plotResults(time, voltage, soc):
    fig, ax1 = plt.subplots()

    ax1.plot(time, voltage, label = "Voltage (V)")
    ax1.set_xlabel("Time (s)")
    ax1.set_ylabel("Voltage (V)")

    ax2 = ax1.twinx()
    ax2.plot(time, soc, linestyle = "--", label = "SoC")
    ax2.set_ylabel("SoC")

    plt.title("Battery Discharge Simulation (Constant Current)")
    plt.show()
