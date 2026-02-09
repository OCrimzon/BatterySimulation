#Nominal Battery Parameters
from dataclasses import dataclass

@dataclass
class BatteryParameters:
    capacityAh: float           # nominal capacity (Ampere hours)
    nominalVoltage: float       # nominal voltage (For reference only)
    rInternal: float            # Internal resistance (ohms)
    socInit: float              # 0-1
    socMin: float               # Cutoff State of Charge


#Practice default parameters: Will be able to input custom parameters, or select from a list of given batteries in the future (Will be taken directly from datasheets)
defaultParameters = BatteryParameters(
    capacityAh = 2.6,
    nominalVoltage = 3.7,
    rInternal = 0.05,
    socInit = 1.0,
    socMin = 0.1,
)