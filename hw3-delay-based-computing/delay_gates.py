import random
import math
import matplotlib.pyplot as plt
import matplotlib
from matplotlib import collections as matcoll
import numpy as np

PULSE = 1
NO_PULSE = 0
OUT_NAME = "out"


class Gate:
    ID = 0

    def __init__(self, name, ports, use_id=True):
        if use_id:
            self.id = name + str(Gate.fresh_id())
        else:
            self.id = name
        self.ports = ports

    def reset(self):
        raise Exception("overrideme: reset state of gate <%s>" % self.id)

    def execute(self, time, inputs):
        raise Exception("override me: process input pulse and returns if the gate produces a pulse or not")

    def delay(self):
        return 1e-10

    @classmethod
    def fresh_id(cls):
        ident = Gate.ID
        Gate.ID += 1
        return ident


class LastArrival(Gate):

    def __init__(self):
        Gate.__init__(self, "LA", ["A", "B"])
        self.first_arrival = False
        self.second_arrival = False

    def reset(self):
        self.first_arrival = False
        self.second_arrival = False
        # raise NotImplementedError

    def execute(self, time, inputs):
        in0, in1 = inputs["A"], inputs["B"]
        # raise NotImplementedError
        # return PULSE
        # return NO_PULSE
        if self.second_arrival:
            return NO_PULSE
        elif in0 == PULSE and in1 == PULSE:
            self.second_arrival = True
            return PULSE
        elif (in0 == PULSE or in1 == PULSE) and not self.first_arrival:
            self.first_arrival = True
            return NO_PULSE
        elif (in0 == PULSE or in1 == PULSE) and self.first_arrival:
            return PULSE
        else:
            return NO_PULSE

class FirstArrival(Gate):

    def __init__(self):
        Gate.__init__(self, "FA", ["A", "B"])
        self.arrived_pulse = False

    def reset(self):
        self.arrived_pulse = False
        # raise NotImplementedError

    def execute(self, time, inputs):
        in0, in1 = inputs["A"], inputs["B"]
        # raise NotImplementedError

        if self.arrived_pulse:
            return NO_PULSE
        elif (in0 == PULSE or in1 == PULSE) and not self.arrived_pulse:
            self.arrived_pulse = True
            return PULSE
        else:   
            return NO_PULSE


class Inhibition(Gate):

    def __init__(self):
        Gate.__init__(self, "INH", ["A", "B"])
        self.emit_pulse = False

    def reset(self):
        self.emit_pulse = False

    def execute(self, time, inputs):
        inA, inB = inputs["A"], inputs["B"]
        
        if inA == PULSE and inB == PULSE:
            self.emit_pulse = True
            if random.random() < 0.5:
                return PULSE
            else:
                return NO_PULSE
        if inA == PULSE:
            self.emit_pulse = True
            return NO_PULSE
        if inB == PULSE and not self.emit_pulse:
            self.emit_pulse = True
            return PULSE

        return NO_PULSE



class DigitalReadOutGate(Gate):

    def __init__(self):
        Gate.__init__(self, "DRO", ["A"])
        self.has_pulse = False

    def reset(self):
        self.has_pulse = False
        # raise NotImplementedError

    def delay(self):
        return 1e-10

    def execute(self, time, inputs):
        inp = inputs["A"]
        if inp == PULSE and not self.has_pulse:
            self.has_pulse = True


class DelayGate(Gate):

    def __init__(self, delay_ns):
        Gate.__init__(self, "DEL", ["A"])
        self.delay_ns = delay_ns
        self.emit_time = 0 
        self.start_count_down = False
        self.emit_pulse = False
        # pass

    def reset(self):
        self.emit_time = 0 
        self.start_count_down = False
        self.emit_pulse = False

    def delay(self):
        return 1e-10

    def execute(self, time, inputs):
        inp = inputs["A"]

        if inp == PULSE and not self.start_count_down:
            self.start_count_down = True
            self.emit_time = time + self.delay_ns
            return NO_PULSE
        if self.start_count_down and (time >= self.emit_time) and not self.emit_pulse   :
            self.emit_pulse = True
            return PULSE

        return NO_PULSE

class Input(Gate):

    def __init__(self, name):
        Gate.__init__(self, "IN.%s" % name, [], use_id=False)
        self.name = name

    def set_no_pulse(self):
        self.no_pulse = True
        self.pulse_window = (None, None)

    def set_pulse_window(self, tmin, tmax):
        self.pulse_window = (tmin, tmax)
        self.no_pulse = False

    def reset(self):
        self.generated_pulse = False
        if not self.no_pulse:
            tmin, tmax = self.pulse_window
            self.pulse_time = np.random.uniform(tmin, tmax)

    def execute(self, time, inputs):
        if self.generated_pulse or self.no_pulse:
            return NO_PULSE

        if time >= self.pulse_time:
            self.generated_pulse = True
            return PULSE

        return NO_PULSE
