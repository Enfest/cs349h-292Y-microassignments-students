### Part A: Image Processing with Cellular Non-linear Networks [1 pt each, Q6 is 2 pts]

The `cnn.py` builds a cellular non-linear network for image processing problems, where an NxM cell cellular non-linear network
proesses an NxM image. The greyscale image is set with the `U` matrix, where 

You will be editing the `run_cnn()` function, which sets up the cellular non-linear network to process a random image from the 
MNIST dataset. The image is saved to `cnn_input.png`, and an animation of the CNN cell evolution over time is saved to `cnn.gif`.

Q1. Try the CNN with the A1, B1, and z1 parameters on the input image. What does the CNN do with the current parameter configuration? Does the result appear instantaneously?

![zero initialization Q1](E1-cnn.gif)

The CNN does edge detection in the input image. The result does not appear instantaneously. The edges become clearer over time as the network evolves.

 
----

Q2. Currently the cells initial values are all set to zero. How does the behavior change if they are randomly instantiated to a value between 0-0.1?

![random noise Q2](E1-cnn-random.gif)

When the cells are initialized with random values between 0 and 0.1, the CNN’s output result  is still edge detection, and the final output looks essentially the same as Q1. The initial random variations are small relative to the full grayscale range, which may explain why they have little visible effect on the final output.

----

Q3. Next, enable `EXERCISE=2` this introduces 20% relative mismatch into the parameters. What happens when all three are perturbed -- do you still get the same result? Which of these parameters has the most significant impact when perturbed?

![Exercise=2](E2-cnn.gif)
![Only perturb A1](E2-cnn-onlyA1.gif)
![Only perturb B1](E2-cnn-onlyB1.gif)
![Only perturb Z1](E2-cnn-onlyZ1.gif)

With a 20% relative mismatch in all three parameters, the CNN’s output differs from the results in Q1 and Q2. The output more closely converges the input image.

To determine which parameter had the greatest impact, we perturbed one parameter at a time. Of the three parameters, only perturbing B1 changed both the speed and direction of convergence in different regions of the image. Based on these observation, B1 had the greatest impact.

---

Q4. Now, enable `EXERCISE=3` which uses a different set of parameters A2, B2, and z2. What does this parameterization of the CNN do?

![Exercise=3](E3-cnn.gif)

The CNN still performs edge detection, but some edges in the input image are missing from the output.

---

Q5. Now enable `EXERCISE=4` which introduces 20% relative mismatch to the parameters. What happens when all three are perturbed? How does this compare to 
when the template parameters A1, B1, z1 were mismatched.

![Exercise=4](E4-cnn.py)

The mismatch does not change the function of the cnn. It still perform edge detection. This gives us the idea that this parameterization is more perturbation-tolerant. Different from Q3, its functionality does not get changed. 

---

Q6. Currently the CNN uses the clip function for saturation. What happens if your nonlinearity is imperfect, and actually implements a sigmoid? What happens? Do this by changing the `clip` function invocations to sigmoid function invocations and then rerunning some experiments. Make sure the sigmoid is properly centered so it performs the same operation as the clip function, but with smoother edges.

![E1 with sigmoid](E1-cnn-sigmoid.gif)
![E2 with sigmoid](E2-cnn-sigmoid.gif)
![E3 with sigmoid](E3-cnn-sigmoid.gif)
![E4 with sigmoid](E4-cnn-sigmoid.gif)

Replacing the clip function with a centered sigmoid had no noticeable effect on the outputs of E1 and E3. In E2 and E4, the sigmoid took longer to converge.

---
Q7. Multiply the right-hand side of the differential equation by 10. This can be done by modifying the diffeqs function. What happens to the system? 

![E1 with x10](E1-cnn-x10.gif)
![E2 with x10](E2-cnn-x10.gif)
![E3 with x10](E3-cnn-x10.gif)
![E4 with x10](E4-cnn-x10.gif)

The system converges much faster, while the final results stay about the same.


### Part B: Phase-Domain Oscillator-Based Computing [1pt/question]


We will next play with oscillator-based computing. I have written the code necessary to simulate the oscillator-based computing paradigm. The simulator
will generate the time-series plots of the phase over time, the frequency over time, and an animation of the oscillators in the `images-obc` directory.

We will first experiment with oscillators that have the same natural frequency, but start off with random phases. The experimental setup is in the 
`simple_osc_phaseonly` function. The natural frequency of the oscillators is 1 khz or 1000 hz, and the phase is randomly instantiated to be between 0 and 2\pi. You can change the exercise you're doing by setting the `EXERCISE` variable.

Q1. Run the function unmodified -- this will simulate a set of free-running oscillators. How do the phase and the frequency change over time? Do the oscillators synchronize? Does the phase ever stop changing? How do frequency and phase relate?

![A1-freq](images-obc/A1-freq.png)
![A1-phase](images-obc/A1-phase.png)

Each oscillator’s phase increases at a constant rate throughout the simulation, and its frequency stays constant. Because all the oscillators have the same frequency, their phase curves have the same slope, so the initial phase differences remain constant. The oscillators therefore never synchronize with one another, and their phases keep changing. The slope of the phase curve is the angular frequency.

---

Q1b. How do frequency and phase relate? How does frequency relate to the slope of the phase trajectories?

An oscillator’s frequency indicates how quickly its phase changes over time. When phase is measured in radians, the slope of the phase trajectory is the angular frequency, \(\omega = 2\pi f\), where \(f\) is the frequency in hertz. One full cycle corresponds to \(2\pi\) radians.

-----

Q2. Enable `EXERCISE=2`, which couples all the oscillators together. What happens to the frequency as the system evolves? What happens to the phase as the system evolves? How can you tell when the frequency is synchronized (look at `freq.png`), how can you tell when phase is synchronized (look at `phase.png`).

![A2-freq](images-obc/A2-freq.png)
![A2-phase](images-obc/A2-phase.png)

At first, the oscillators’ frequencies spread apart. Over time, they move closer together, though they still fluctuate slightly. In A2-freq.png, sustained frequency synchronization occurs when the frequency curves come together and stay nearly overlapped. Brief crossings show that the frequencies match at those moments.

The phases gradually converge and then continue to increase at the same rate. In A2-phase.png, phase synchronization occurs when the phase trajectories overlap and stay together.

----

Q3. Enable `EXERCISE=3`, which couples all the oscillators together, but makes the coupling strength between oscillators 1/2 very weak. How does the phase evolution of this system compare to the phase evolution from the previous configuration? Do the oscillators all synchronize by the end of the simulation?

![A3-freq](images-obc/A3-freq.png)
![A3-phase](images-obc/A3-phase.png)

The phases initially move closer together, then briefly drift apart before converging again. Compared with Exercise 2, where the phases converged more steadily, the oscillators take longer to synchronize. By the end of the simulation, all the phase trajectories overlap.

----

Q4. Enable `EXERCISE=4`, which couples oscillators 0-1, and 2-3 together and negatively couples oscillators 1-2 together. How does the phase evolve over time in this problem setting? Which oscillators synchronize? Which oscillators do not?

![A4-freq](images-obc/A4-freq.png)
![A4-phase](images-obc/A4-phase.png)

Over time, all four oscillators reach a common frequency. The phases of oscillators 0 and 1 converge, and the phases of oscillators 2 and 3 converge. The two pairs continue to advance at the same rate with a phase offset between them, so phase synchronization only occurs within each pair. 


### Part C: Frequency-Domain Oscillator-Based Computing with Non-idealities [1pt/question]

Next, we implement a modified version of the frequency-domain oscillator-based computing network from the "A Nanotechnology-Ready Computing Scheme based on a Weakly Coupled Oscillator Network" paper. This network has two "core" oscillators that operate at 5.6 and 5.8 Hz and one "input" oscillator A that can be set to anywhere between 5-6.8 Hz. The coupling strength between core oscillators is 0.4 and the coupling strength between the core and input oscillator is 1.2. The core oscillators will tend to synchronize when the input oscillator is in a certain frequency range. 

Q1. Enable `EXERCISE=1` -- this disconnects the input oscillator "A" from the network. What happens to the frequency of the core oscillators when this happens?

![B1-freq](images-obc/B1-freq-3.0.png)

The frequencies of the core oscillators will converge to their average.

---

Q2. In Exercise 1, do the oscillators that synchronize in frequency also take on the same phase?

![B1-phase](images-obc/B1-phase-3.0.png)

Yes, the two core oscillators do synchronize in phase.


---

Q3. Enable `EXERCISE=2` -- this sets the frequency of oscillator "A" to a medium frequency (5.8) and reconnects input oscillator "A" to the system. What happens to the oscillator network? Which oscillators synchronize in frequency? Which oscillators synchronize in phase? 

![B2-freq](images-obc/B2-freq-5.8.png)
![B2-phase](images-obc/B2-phase-5.8.png)

All oscillators synchronize in frequency and phase.


----

Q4. Enable `EXERCISE=3` -- this sets the frequency of oscillator "A" to a low frequency (1.0) and reconnects oscillator "A". What happens to the oscillator network? Which oscillators synchronize in frequency? Which oscillators synchronize in phase?

![B3-freq](images-obc/B3-freq-1.0.png)
![B3-phase](images-obc/B3-phase-1.0.png)

The core oscillators synchronize in frequency and phase, while the oscillator A behaves differently and never obtains cores' common frequency and phase.

----

Q5. Enable `EXERCISE=4` -- this sets the frequency of oscillator "A" to a high frequency (11.0). Again what happens?

![B4-freq](images-obc/B4-freq-11.0.png)
![B4-phase](images-obc/B4-phase-11.0.png)

The result is similar to Q4. The core oscillators synchronize in both frequency and phase, while the oscillator A never obtains the common frequency or phase.

----

Q6. Enable `EXERCISE=5` - -this sets the frequency of oscillator "A" to a low frequency that is closer to 5.6-5.8. What is the synchronization behavior you observe?

![B5-freq](images-obc/B5-freq-3.0.png)
![B5-phase](images-obc/B5-phase-3.0.png)

All three oscillators synchronize in frequency, while only the core oscillators synchronize in phase and the oscillator A has an offset in phase.

### Part D: Grade Optimization with Integer Linear Programming [6 pts]

Next we will use integer linear programming to optimize your grace days to maximize your grade. Look at `grade_optimizer.py`, which has the scaffold and an example grade report. The scaffold code has comments indicating where you should add constraints and modify expressions.

Q1. What are the variables in this constraint problem? Are they integer or real variables? [1 pt]

The variables in the constraint problem are grace{assign} for each assignment and they are presented as integers.

---

Q2. Fill in the constraints / update the necessary expressions and run the solver. Don't worry about handling the fact that we can't apply grace days to the final proposal deadline. What's the optimal assignment of grace days for the example grade report? What grade is achieved? [5 pts]

The optimal assignment of grace days is
gracebib = 0 grace days
gracefinal = 1 grace days
gracehw1 = 0 grace days
gracehw2 = 0 grace days
gracehw3 = 0 grace days
gracehw4 = 0 grace days
gracepropdraft = 0 grace days
gracesurvey = 2 grace days.

The achieved grade is 0.8930000000000002.





