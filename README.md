![Lawish Bhatia · Verilog, RTL design and verification · CircuitSage25](assets/header.svg)

I’m **Lawish Bhatia**, a B.Tech student in Electronics and Communication Engineering at **IIIT Una**. I build digital circuits in **Verilog** and use **SystemVerilog** to check reset behavior, clock domain crossings and bus handshakes.

[**Portfolio**](https://github.com/CircuitSage25/ECE-Engineering-Portfolio) · [SystemVerilog results](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/SYSTEMVERILOG_RESULTS.md) · [Digital logic results](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/DIGITAL_LOGIC_RESULTS.md) · [Protocol results](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/RTL_PROTOCOL_RESULTS.md) · [Roadmap](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/PORTFOLIO_ROADMAP.md)

## Hardware / VLSI

[![Verilog](assets/badges/verilog.svg)](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/blob/main/rtl/design.v) [![SystemVerilog](assets/badges/systemverilog.svg)](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/tb/bench.sv) [![FPGA roadmap](assets/badges/fpga.svg)](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/PORTFOLIO_ROADMAP.md#fpga) [![RTL Design](assets/badges/rtl-design.svg)](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) [![Digital Design](assets/badges/digital-design.svg)](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) [![FSM](assets/badges/fsm.svg)](https://github.com/CircuitSage25/FSM-Design-Collection)

## Portfolio analytics

<picture>
  <source media="(max-width: 600px)" srcset="assets/analytics-mobile.svg">
  <img src="assets/analytics.svg" alt="23 Verilog files and 26 SystemVerilog files. Key ECE domains include Digital logic and RTL, Serial links, SoC interfaces, CMOS simulation, Design verification.">
</picture>

<sub>The chart counts Verilog and SystemVerilog source files in the design, testbench and synthesis folders. It excludes SPICE netlists and automation scripts. [How the numbers are calculated](scripts/analytics.py)</sub>

## Design verification and CMOS

I built a UVM scoreboard for an 8-bit adder. Both 250 + 5 and 250 + 6 return 255. The scoreboard checks that only the second addition raises the clip flag. [Inspect the waveforms and test limits](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/VERIFICATION_AND_CMOS_RESULTS.md).

| Project | What I checked |
|---|---|
| [UVM adder](https://github.com/CircuitSage25/UVM-Verification-Lab) | 65,536 unique operand pairs, four directed cases and an injected bad response |
| [Dual-port RAM](https://github.com/CircuitSage25/Dual-Port-RAM-Verification) | 2,304 command and address cases, 17 write collisions and all 18 bins |
| [AXI4-Lite verification](https://github.com/CircuitSage25/AXI4-Lite-Protocol-Verification) | 642 writes, 1,284 reads and all 96 combinations of channel order, strobes and stalls |
| [CMOS inverter](https://github.com/CircuitSage25/CMOS-Circuit-Simulation) | 0.9000 V switching point and 0.6655 V noise margins in a 1.8 V Level 1 model |
| [Low-power multiplier](https://github.com/CircuitSage25/Low-Power-RTL-Design) | 69.8% fewer sampled product bit flips at 25% enable duty across 4,096 inputs |

## SystemVerilog verification

A FIFO can return the wrong byte even when every coverage bin has been hit. In my [coverage lab](https://github.com/CircuitSage25/Functional-Coverage-Lab), I check the data against a queue and compare the simulator’s cross coverage with independent counters.

| Project | What I checked |
|---|---|
| [Functional coverage](https://github.com/CircuitSage25/Functional-Coverage-Lab) | All 20 combinations of FIFO command and occupancy, including rejected operations |
| [Constrained-random ALU](https://github.com/CircuitSage25/Constrained-Random-Verification) | Two seeds, all 12 legal operations and byte-for-byte replay of seed 42 |
| [Protocol assertions](https://github.com/CircuitSage25/SystemVerilog-Assertions) | Five injected violations, each caught by its intended assertion |
| [Class-based testbench](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab) | 128 masked writes and 264 reads using virtual methods and a scoreboard |
| [Packet decoder](https://github.com/CircuitSage25/SystemVerilog-Fundamentals) | Every 16-bit word and all 131,072 flattened input combinations after synthesis |

## RTL design and hardware protocols

I tested what happens when a FIFO is full and the read clock stops. The [reset test](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/main/tb/check_v.v) flushes the queue, restarts the reader and checks that the next 128 bytes arrive in order.

| Project | What I verified |
|---|---|
| [Asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) | 745 ordered reads across three clock pairs, plus reset with the read clock stopped |
| [AXI4-Lite](https://github.com/CircuitSage25/AXI4-Lite-Controller) | 288 writes and 576 reads, plus sustained requests under backpressure |
| [SPI and I²C](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers) | 256 SPI exchanges and 256 I²C registers written and read back using repeated START |
| [UART](https://github.com/CircuitSage25/UART-Controller-RTL) | Framing error recovery, baud mismatch and 256 consecutive RX bytes |
| [32-bit ALU](https://github.com/CircuitSage25/ALU32-RTL-Design) | 66,560 vectors at 32 bits and all 4,096 input combinations at four bits |

## Verilog and digital logic

| Project | What the tests check |
|---|---|
| [Finite state machines](https://github.com/CircuitSage25/FSM-Design-Collection) | Overlapping sequence matches, traffic signals and vending payments across 2,339 cycles |
| [Arithmetic circuits](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits) | Carry, borrow and signed overflow for all 1,024 input combinations |
| [Sequential circuits](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) | Latch transparency, register timing and counter rollover across 274 cycles |
| [Digital logic](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) | Routing, priority and unsigned comparison for all 2,048 binary inputs |
| [HDLBits solutions](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions) | Five original solutions tested locally across 512 cycles |

## Design and verification

![Verilog HDL, Icarus Verilog, Verilator and Yosys](assets/tools.svg)

For my first ten Verilog projects, I simulate the RTL with **Icarus Verilog** and **Verilator**. I then use **Yosys** to synthesize the designs and compare 78 output signals against the resulting netlists. [Browse the tested revisions and simulation logs](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/VERIFICATION.md).

My SystemVerilog labs use **Verilator** for classes, assertions and covergroups, with **Z3** for constrained randomization. [See the tests and their limits](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/SYSTEMVERILOG_RESULTS.md).

I also test the testbench. For example, a four-bit adder can produce the correct sum with a broken overflow flag. My [arithmetic testbench](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/blob/main/tb/bench.sv) checks both and [catches the fault](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/blob/main/results/faults.txt) when overflow is forced low.

<details>
<summary><strong>Engineering interests and planned projects</strong></summary>

- **VLSI and verification** · FPGA development, assertions, UVM, CMOS and ASIC physical design
- **Computer architecture** · RISC-V pipelines, memory and clock domain crossing
- **Embedded systems** · Microcontrollers, control systems, analog electronics and PCB design
- **Signals and communications** · DSP, analog communication and digital modulation

Planned projects include an OpenLane implementation, a pipelined RISC-V processor, an FIR accelerator and an OFDM system.

</details>

## 🌐 Connect With Me

[![LinkedIn](assets/badges/linkedin.svg)](https://www.linkedin.com/in/lawish-bhatia-867608320/) [![Gmail](assets/badges/gmail.svg)](mailto:lawishwork2007@gmail.com) [![GitHub](assets/badges/github.svg)](https://github.com/CircuitSage25)

[Project tracker](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/PROJECT_TRACKER.md) · [MIT license](LICENSE)
