# Assignment: Delay-Based Computing

In this assignment, we will implement numerous delay-based computing gates in `delay_gates.py`. To implement each gate, you need to fill in the `reset` and the `execute` functions:

 - The `reset` function should reset the state of the gate before execution. Recall delay-based computing gates are stateful and "remember" pulse information, and pulses are stored during a loading stage then released during execution. The reset function should define and reset whatever flags are necessary to correctly implement the operation of the gate.
 - The `execute` function should determine if the gate produces a pulse at a given timestep. The execute function takes as input the current time step (in nanoseconds), and a dictionary of input-value pairs. In this implementation, each port may have two values: PULSE (1) or NO_PULSE (0).

A `delay_circuit.py` Python file is provided to simulate a delay-based computing circuit and render the results, and a `delay_tester.py` Python file is provided to construct some simple single-gate circuits and simulate them for you. Each test function in the `delay_tester.py` produces a visualization of each simulation and a visualization of the circuit architecture. The measured time window is shaded.

## Part X: Understanding Delay-Based Encodings [8 points]

Execute the `delay_tester.py` file as is to investigate the behavior of delay-based input over time. The `test_input` function simulates the propagation of three constant delay-based values with labels ('X', 'Y', 'Z') through an empty circuit and outputs a pulse trace (`test_input.png`) and a summary of all the pulse arrivals/departures to console.

1. What does each numbered segment in the input image represent? What does it mean when a pulse (vertical line) is contained within a numbered segment?

Each numbered segment represents a time interval associated with a numerical value. A pulse appearing in that interval encodes the corresponding value.

2. What kind of value does an earlier pulse encode, what kind of value does a later pulse encode?

A pulse encodes an integer from 0 to 9. An earlier pulse encodes a smaller integer, while a later pulse encodes a larger integer. The encoded value increases with the arrival time of a pulse.

3. Run the simulation multiple times. Do you observe any variations in the plots from execution to execution?

Across multiple runs, the arrival times of the pulses vary within their respective time intervals, but the values they encode remain unchanged.

4. Look at the pulse summary printed to console. How is a gate's numerical values computed from the relative delay and segment time? How is the relative delay computed from the absolute delay and the gate's settling time? The settling time for a given port is the time required for the pulse to reach a particular port.

The encoded numerical value is computed from floor(relative delay/segment time). The relative delay is calculated by absolute delay - the settling time.

The pulse summary: 

IN.X port:out = 4
   settling time =      1.000000e-10
   relative delay =     3.660000e-10
   absolute delay =     4.660000e-10
   segment time =       9.090909e-11

IN.Y port:out = 7
   settling time =      1.000000e-10
   relative delay =     6.850000e-10
   absolute delay =     7.850000e-10
   segment time =       9.090909e-11

IN.Z port:out = 2
   settling time =      1.000000e-10
   relative delay =     2.200000e-10
   absolute delay =     3.200000e-10
   segment time =       9.090909e-11

# Part Y: Implementing the Delay Gates [8 pts]

Next, we will implement the simulations of first arrival, last arrival, delay, and inhibition gates associated with delay-based computing. Each delay gate is reset before execution, and then "executed" at each time step. The reset and execute functions may instantiate and change the gate's internal state, feel free to instantiate any internal variables needed.

1. Implement the reset and execute functions for the first arrival (`FirstArrival`) gate. Describe any internal state maintained by the gate, and what the reset operation and execution functions do for this gate. Uncomment the `test_first_arrival_gate` function in `delay_tester.py` to test the operation of the first arrival gate.

The gate maintains a Boolean internal state called arrived_pulse, which records whether an input pulse has already arrived. During execution, if arrived_pulse is False, the gate emits a pulse and sets arrived_pulse to True. Any subsequent input pulses are ignored until the gate is reset. The reset function sets arrived_pulse back to False, allowing the gate to respond to the next arriving pulse.


2. Implement the reset and execute functions for the last arrival (`LastArrival`) gate. Describe any internal state maintained by the gate, and what the reset operation and execution functions do for this gate. Uncomment the `test_last_arrival_gate` function in `delay_tester.py` to test the operation of the last arrival gate.

The gate maintains two Boolean state variables, first_arrival and second_arrival, both initially set to False. During execution, the first input pulse sets first_arrival to True without producing an output. The second input pulse causes the gate to emit a pulse and sets second_arrival to True. Any subsequent pulses are ignored until reset. The reset function sets both variables back to False.


3. Implement the reset and execute functions for the delay (`Delay`) gate. Describe any internal state maintained by the gate, and what the reset operation and execution functions do for this gate. Uncomment the `test_delay_gate` function in `delay_tester.py` to test the operation of the delay gate. What does the circuit described in the `test_delay_gate` function do to the input value? 

The gate maintains three internal state variables: emit_time, start_count_down, and emit_pulse. When the input pulse arrives, the gate sets emit_time to the input pulse’s arrival time plus delay_ns and sets start_count_down to True. Once the current time reaches or exceeds emit_time, the gate emits a pulse and sets emit_pulse to True, preventing further emissions until reset.

The reset function sets start_count_down and emit_pulse to False and restores emit_time to its initial value.

The circuit in test_delay_gate delays the input pulse by two segment durations. This adds 2 to the encoded input value, provided the result remains within the supported encoding range.


4. Implement the reset and execute functions for the inhibition (`Inhibition`) gate. If two pulses arrive at the same time (which is unlikely in practice), you can assume that the gate emits a pulse with 50% probability. Describe any internal state maintained by the gate, and what the reset operation and execution functions do for this gate. Uncomment the `test_inh_gate` function in `delay_tester.py` to test the operation of the inhibition gate.

The gate maintains one Boolean state variable, emit_pulse, initially set to False. It indicates whether the gate has already emitted a pulse or has been inhibited.

During execution, if A arrives first, the gate sets emit_pulse to True without emitting a pulse, blocking any subsequent pulse from B. If B arrives first, the gate emits a pulse and sets emit_pulse to True. Once this variable is True, subsequent pulses are ignored. If A and B arrive simultaneously, the gate emits a pulse with 50% probability and sets emit_pulse to True regardless of the outcome.

The reset function sets emit_pulse back to False.

# Part Z: Using Delay-Based Computing [6 pts + 6 extra credit]

Implement a circuit that computes the numerical function.

    if max(X,Y) < 5:
        return max(X,Y)
    else:
        <no pulse>

You can use the `add_wire(src_gate,dst_gate,port)` function to add wires between gates, and the `add_gate(gate)` function to add a gate to the circuit. Feel free to use the `render_circuit("filename")` function to visualize the circuit that you built. As a reminder, in the simulation, the wire does not incur any delay but the gate introduces delay, and you need to make sure the inputs to the same gate have aligned delays. Reference the functions in `delay_tester.py` for examples of how to build and render a circuit. You do not need to worry about the `max(X,Y)=5` case. Test your circuit on a few values to verify that it computes the function correctly.

1. What is the structure of the circuit you implemented? Include a diagram of the circuit in your writeup. [4 pts]

![circuit diagram](test_max_circ.png)
![result 1](test_max1.png)
![result 2](test_max2.png)
![result 3](test_max3.png)

The circuit has three inputs: X, Y, and C, where C encodes the constant 5. A LastArrival gate computes max(X,Y), since the later pulse encodes the larger value. Its output connects to port B of an Inhibition gate, while C passes through a Delay gate with a configured delay of 0 before connecting to port A.

The zero-delay gate compensates for the propagation delay introduced by the LastArrival gate, aligning the delays of two inputs for the Inhibition gate. If max(X,Y) < 5, the pulse at B arrives first and is emitted. If max(X,Y) > 5, the constant pulse at A arrives first and inhibits the output. 

2. What if the `<` operation is replaced with `>`? What is the structure of the circuit you implemented? Include a diagram of the circuit in your writeup. [4 extra credit]

![circuit diagram](test_greater_than_circ.png)
![result 1](test_greater_than1.png)
![result 2](test_greater_than2.png)
![result 3](test_greater_than3.png)

The code setting assumes each gate’s output can connect to only one wire. We use duplicate inputs (X, X1) and (Y, Y1), with each pair encoding the same value. Two LastArrival gates independently compute max(X,Y).

The first maximum connects to port A of an Inhibition gate, while a constant pulse encoding 5 connects to port B. This gate emits the constant pulse encoding 5 only when max(X,Y) > 5.

The Inhibition gate’s output and the second maximum then feed a final LastArrival gate. If max(X,Y) > 5, both pulses arrive, and the later pulse encodes the maximum. If max(X,Y) < 5, the constant pulse is inhibited, so the final gate receives only one pulse and produces no output. Delay gates align the propagation delays of the paths entering each gate.

Researchers have recently explored using delay-based computing in the log domain. With this method, instead of computing directly over numeric values, a value `x` is encoded into `x'=-ln(x)` as a delay (you need not worry about encoding of negative values in this question), delay-based computing is used to implement the computation, and then you raise the delay-based value `x=e^{-x'}` to recover the original value. This method can encode a broader value range using the same delay range, and obtain results faster compared to naive encoding, especially when dealing with large values.

2. The log domain encoding also enables operations that are difficult to implement in the original value domain. Describe how you can implement multiplication and constant value scaling in log domain. [2 pts]

Multiplication and constant scaling are closely related. Multiplication combines two variable inputs, whereas constant scaling multiplies one variable input by a fixed constant.

For positive inputs A and B, the identity ln(AB) = ln(A) + ln(B) means that multiplication can be implemented by adding their log-encoded values. In delay-based computing, this requires adding the delays representing ln(A) and ln(B). If only fixed-delay gates are available and B takes values from a finite set, a multiplexer can select the appropriate delay corresponding to ln(B).

Scaling A by a positive constant c is simpler because ln(cA) = ln(A) + ln(c). Thus, scaling can be implemented by adding a fixed delay corresponding to ln(c), provided that delay is nonnegative.

3. One downside of computing in log domain though is that addition and substraction become more difficult. However, there are effective appraoches to approximate them. For example, substraction of two values `z=x-y` is `z'=-ln(e^{-x'}-e^{-y'})` in the log domain, but it can be approximated using delay logic as `z'=min(inhibit(x'+E0,y'+F0), ...,inhibit(x'+En,y'+Fn))`, where `Ei`'s and `Fi`'s are specially picked constants. Refer to `nLDE_approximation.png` in the folder for a visualization where `x'+y'=0`. Could you devise a similar approximation approach for addition? You may also focus on the case where `x'+y'=0`. Write the expression you use for the approximation, using only `min`, `max`, `inhibit` operations. Include a figure to show how good the approximation is in your writeup. [2 extra credit]

The addition will be `z'=-ln(e^{-x'}+e^{-y'})`. We can approximate it using `z'=-ln(e^{-x'}+e^{-y'})=x-x-ln(e^{-x'}+e^{-y'})=x-ln(e^{-x}/(e^{-x}+e^{-y}))=y-ln(e^{-y}/(e^{-x}+e^{-y}))`. Then, we can compute z by using `z'=min(max(x-ln(1/2),y-ln(1/2)), max(x-ln(1/3),y-ln(2/3)), max(x-ln(1/4), y-ln(3/4), ...)`.

The approximation is stored in log_addition.png.
![Addition Approximation](log_addition.png)

# Part W: Digital Logic with Delay-Based Computing [14 pts]

Move to the `delay_digital.py` file. The file uses race-based computing to execute `(X | not Y) and (Z | X) and (Z | Y)`. I have already implemented the scaffold for this part of the project which builds the logic circuit, and convenience functions for performing the dual-rail encoding. The delay-signal visualization in this part may be too dense to read due to many number of gates, but you may read the text output for debugging.

1. Implement the `and` gate using delay logic. How did you implement this gate?

The true rail is implemented as LastArrival(A, B), which emits a pulse only after both true input rails have received pulses.

By De Morgan’s law, ¬(A ∧ B) = ¬A ∨ ¬B. Therefore, the false rail is implemented as FirstArrival(¬A, ¬B), which emits a pulse when either false input rail receives a pulse.

2. Implement the `or` gate using delay logic. How did you implement this gate?

The true output rail is implemented as FirstArrival(A, B), which emits a pulse when either true input rail receives a pulse.

By De Morgan’s law, ¬(A ∨ B) = ¬A ∧ ¬B. Therefore, the false output rail is implemented as LastArrival(¬A, ¬B), which emits a pulse only when both false input rails have received pulses.

3. Implement the `not` gate using delay logic. How did you implement this gate?

The NOT gate is implemented by connecting the true input rail to the false output rail and the false input rail to the true output rail. No logic gates are needed.

4. Implement the digital readout gate in `delay_gates.py` (see class `DigitalReadOutGate`). This gate should remember if it saw a pulse or not.

The gate maintains a Boolean state variable, self.has_pulse, to record whether it has received a pulse since the last reset. The reset function sets this variable to False. During execution, receiving a pulse sets it to True.

5. Execute the completed implementation on a few digital values. What delay-based encoding does a digital "1" output correspond to? What delay-based encoding does the digital "0" output correspond to? What states are invalid in the current digital value encoding?

In dual-rail encoding, digital 1 corresponds to a pulse on the true rail and no pulse on the false rail. Digital 0 corresponds to a pulse on the false rail and no pulse on the true rail. Both rails receiving pulses is invalid because it represents contradictory values. Neither rail receiving a pulse is also invalid once computation has completed, because no value has been produced.
 
6. Currently, the implementation creates a fresh input signal for every usage of every variable instead of re-using the input signal. Why is this necessary? What would happen if you build the same circuit, but then reuse the same input for multiple gates?

Fresh input signals are necessary because this implementation allows each output to connect to only one destination. Creating a separate input signal for each use ensures that every gate receives the required pulse. If the same input were reused for multiple gates, some connections would not receive the pulse, potentially causing missing or incorrect outputs.

7. What would happen if you don't reset the circuit between executions? Why is a circuit reset operation necessary for delay-based digital logic, but not necessary for conventional digital logic?

The delay-based gates maintain internal state recording whether pulses have arrived or outputs have already been emitted. Without resetting between executions, these states retain information from the previous computation, potentially suppressing new output pulses or producing incorrect readouts. Resetting clears this state so that each execution starts independently.

Conventional combinational logic continuously responds to the voltage levels at its inputs. After propagation delays, its outputs reflect the current inputs without requiring a reset between computations. However, conventional sequential logic depends on states from the last cycle and may require a reset.