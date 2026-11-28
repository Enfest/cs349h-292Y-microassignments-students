from delay_gates import *
from delay_circuit import *


def summarize_outputs(outputs):
    print("------")
    for (gate,port), value, settle, segment, abs_t, rel in outputs:
        print("%s port:%s = %s" % (gate,port,value))
        print("   settling time =\t%e" % (settle))
        print("   relative delay =\t%e" % (rel))
        print("   absolute delay =\t%e" % (abs_t))
        print("   segment time =\t%e" % (segment) )
        print("")


def test_input():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    inx = circ.add_gate(Input("Y"))
    inx = circ.add_gate(Input("Z"))
    timing, traces = circ.simulate({"X":4, "Y":7, "Z":2})
    circ.render("test_input.png",timing,traces)
    circ.render_circuit("test_input_circ")
    summarize_outputs(circ.get_outputs(timing,traces))


def test_last_arrival_gate():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    iny = circ.add_gate(Input("Y"))
    la = circ.add_gate(LastArrival())
    circ.add_wire(inx,la,"A")
    circ.add_wire(iny,la,"B")

    timing,traces = circ.simulate({"X":4,"Y":7})
    circ.render("test_la.png",timing,traces)
    circ.render_circuit("test_la_circ")
    summarize_outputs(circ.get_outputs(timing,traces))


def test_first_arrival_gate():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    iny = circ.add_gate(Input("Y"))
    fa = circ.add_gate(FirstArrival())
    circ.add_wire(inx,fa,"A")
    circ.add_wire(iny,fa,"B")

    timing,traces = circ.simulate({"X":4,"Y":7})
    circ.render("test_fa.png",timing,traces)
    circ.render_circuit("test_fa_circ")
    summarize_outputs(circ.get_outputs(timing,traces))


def test_delay_gate():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    delay = circ.add_gate(DelayGate(2*circ.segment_time))
    circ.add_wire(inx,delay,"A")

    circ.render_circuit("test_del_circ")
    timing,traces = circ.simulate({"X":4})
    circ.render("test_del1.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

    timing,traces = circ.simulate({"X":6})
    circ.render("test_del2.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))


def test_inh_gate():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    iny = circ.add_gate(Input("Y"))
    inh = circ.add_gate(Inhibition())
    circ.add_wire(inx,inh,"A")
    circ.add_wire(iny,inh,"B")

    circ.render_circuit("test_inh_circ")
    timing,traces = circ.simulate({"X":4,"Y":7})
    circ.render("test_inh1.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

    timing,traces = circ.simulate({"X":7,"Y":4})
    circ.render("test_inh2.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

def test_max_circuit():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    iny = circ.add_gate(Input("Y"))
    inconst = circ.add_gate(Input("C"))
    la = circ.add_gate(LastArrival())
    inh = circ.add_gate(Inhibition())
    delay_const = circ.add_gate(DelayGate(0.*circ.segment_time))
    circ.add_wire(inx,la,"A")
    circ.add_wire(iny,la,"B")
    circ.add_wire(inconst, delay_const, "A")
    circ.add_wire(delay_const, inh, "A")
    circ.add_wire(la, inh, "B")

    circ.render_circuit("test_max_circ")
    timing,traces = circ.simulate({"X":7,"Y":4, "C": 5})
    circ.render("test_max1.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

    timing,traces = circ.simulate({"X":2,"Y":3, "C": 5})
    circ.render("test_max2.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

    timing,traces = circ.simulate({"X":1,"Y":4, "C": 5})
    circ.render("test_max3.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

def test_greater_than_circuit():
    circ = DelayBasedCircuit()
    inx = circ.add_gate(Input("X"))
    iny = circ.add_gate(Input("Y"))
    inx1 = circ.add_gate(Input("X1"))
    iny1 = circ.add_gate(Input("Y1"))
    inconst = circ.add_gate(Input("C"))
    la = circ.add_gate(LastArrival())
    la1 = circ.add_gate(LastArrival())
    inh = circ.add_gate(Inhibition())
    delay_const = circ.add_gate(DelayGate(0.*circ.segment_time))
    delay_max = circ.add_gate(DelayGate(0.*circ.segment_time))
    la2 = circ.add_gate(LastArrival())
    circ.add_wire(inx,la,"A")
    circ.add_wire(iny,la,"B")
    circ.add_wire(inx1,la1,"A")
    circ.add_wire(iny1,la1,"B")
    circ.add_wire(inconst, delay_const, "A")
    circ.add_wire(la, inh, "A")
    circ.add_wire(delay_const, inh, "B")
    circ.add_wire(la1, delay_max, "A")
    circ.add_wire(delay_max, la2, "A")
    circ.add_wire(inh, la2, "B")

    circ.render_circuit("test_greater_than_circ")
    timing,traces = circ.simulate({"X":7,"Y":4, "X1":7,"Y1":4, "C": 5})
    circ.render("test_greater_than1.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

    timing,traces = circ.simulate({"X":2,"Y":3, "X1":2,"Y1":3, "C": 5})
    circ.render("test_greater_than2.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

    timing,traces = circ.simulate({"X":6,"Y":7, "X1":6,"Y1":7, "C": 5})
    circ.render("test_greater_than3.png",timing,traces)
    summarize_outputs(circ.get_outputs(timing,traces))

def test_addition_circuit():
    # Include both sides of zero to show the symmetric curve.
    x = np.linspace(-3, 3, 1001)
    y = -x

    # Stable evaluation of -log(exp(-x) + exp(-y)).
    ideal = -np.logaddexp(-x, -y)

    # Fixed branch parameters: 0.05, 0.10, ..., 0.95.
    p_values = np.linspace(0, 1, 21)[1:-1]

    branches = [x, y]
    for p in p_values:
        branch = np.maximum(x + np.log(p),
                            y + np.log(1-p))
        branches.append(branch)

    approximate = np.min(branches, axis=0)
    error = approximate - ideal

    fig, axes = plt.subplots(1, 1, figsize=(8, 6))

    axes.plot(x, ideal, label="Ideal")
    axes.plot(x, approximate, "--", label="Approximation")
    axes.set_ylabel("Encoded output z'")
    axes.legend()

    # axes[1].plot(x, error)
    # axes[1].set_xlabel("Encoded input x' (y' = -x')")
    # axes[1].set_ylabel("Approx. − ideal")

    # for ax in axes:
    #     ax.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig("log_addition.png", dpi=200)
    # plt.show()

    # print(f"Maximum sampled error: {np.max(np.abs(error)):.6f}")
    

# test_input()
# test_first_arrival_gate()
# test_last_arrival_gate()
# test_inh_gate()
# test_delay_gate()
# test_max_circuit()
# test_greater_than_circuit()
test_addition_circuit()