#Battery Model
from Battery.parameters import BatteryParameters
from Battery.ocv import ocv_from_soc

class Battery:
    def __init__(self, params: BatteryParameters):
        self.params = params
        self.soc = params.socInit

    def step(self, current: float, dt: float) -> float:
        """
        Advance the battery state by one timestep
        Returns terminal voltage
        """
        #SoC update (Coloumb Counting)
        deltaSoC = (current * dt) / (self.params.capacityAh * 3600)
        self.soc -= deltaSoC

        #Prevent unphysical SoC
        self.soc = max(self.soc, 0.0)

        #Terminal Voltage
        v_oc = ocv_from_soc(self.soc)
        vTerminal = v_oc - current * self.params.rInternal

        return vTerminal