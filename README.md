![Lawish Bhatia · RTL design and verification · CircuitSage25](assets/header.svg)

I’m **Lawish Bhatia**, a B.Tech student in Electronics and Communication Engineering at **IIIT Una**. I design digital circuits in **Verilog** and write self-checking SystemVerilog testbenches. I’m especially interested in what happens at a clock edge and how to catch a design error before it reaches hardware.

[**Portfolio**](https://github.com/CircuitSage25/ECE-Engineering-Portfolio) · [Simulation gallery](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/DAY_1_RESULTS.md) · [Project tracker](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/PROJECT_TRACKER.md)

## Two matches in five bits

The input `10101` contains two copies of `101`. The last bit of the first match starts the second. In my [sequence detector](https://github.com/CircuitSage25/FSM-Design-Collection), the Mealy output goes high before the rising edge. The Moore output goes high just after it.

![Simulation from 10 to 65 ns. Highlighted clock edges at 35 and 55 ns separate the Mealy and Moore pulses.](assets/overlap.svg)

**Testing a fault** · When I deliberately made the Moore detector forget the shared bit, the testbench caught the missing match just after the **55 ns** edge.

[Verilog source](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/rtl/design.v) · [Testbench](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/tb/bench.sv) · [Fault log](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/results/faults.txt) · [Waveform](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/results/simulation.png)

## Verilog projects

| Design | What I checked |
|---|---|
| [Finite state machines](https://github.com/CircuitSage25/FSM-Design-Collection) | 2,339 cycles across sequence detectors, traffic lights and a vending machine |
| [Arithmetic circuits](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits) | Carry, borrow and signed overflow across all 1,024 input combinations |
| [Sequential circuits](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) | Latch transparency, register timing and counter rollover over 274 cycles |
| [Digital logic](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) | All 2,048 inputs to the routing, priority and comparison logic |
| [HDLBits solutions](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions) | Five original solutions tested locally over 512 cycles |

**5 of 50 projects published** · [Ten-phase roadmap](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/PORTFOLIO_ROADMAP.md)

## How I verify a design

![Verilog HDL, Icarus, Verilator and Yosys](assets/tools.svg)

I run each testbench with **Icarus Verilog** and **Verilator**, then replay it on the generic netlist produced by **Yosys**. I also introduce three faults per project to check that the tests can detect them. Python and GitHub Actions automate these checks.

<details>
<summary><strong>Engineering interests and planned projects</strong></summary>

- **VLSI and verification** · FPGA development, SystemVerilog assertions, UVM, CMOS and ASIC physical design
- **Computer architecture** · RISC-V pipelines, memory and clock domain crossing
- **Embedded systems** · Microcontrollers, control systems, analog electronics and PCB design
- **Signals and communications** · DSP, analog communication and digital modulation

Future projects include an asynchronous FIFO, a UVM lab, an OpenLane implementation, a pipelined RISC-V processor, an FIR accelerator and an OFDM system.

</details>

[MIT license](LICENSE)
