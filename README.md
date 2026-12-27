![Lawish Bhatia · Verilog, RTL design and verification · CircuitSage25](assets/header.svg)

I’m **Lawish Bhatia**, a B.Tech student in Electronics and Communication Engineering at **IIIT Una**. I build digital circuits in **Verilog** and use **SystemVerilog** to check reset behavior, clock domain crossings and bus handshakes.

[**Portfolio**](https://github.com/CircuitSage25/ECE-Engineering-Portfolio) · [Digital logic results](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/DAY_1_RESULTS.md) · [Protocol results](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/DAY_2_RESULTS.md) · [Roadmap](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/PORTFOLIO_ROADMAP.md)

## Hardware / VLSI

[![Verilog](assets/badges/verilog.svg)](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/blob/main/rtl/design.v) [![SystemVerilog](assets/badges/systemverilog.svg)](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/tb/bench.sv) [![FPGA roadmap](assets/badges/fpga.svg)](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/PORTFOLIO_ROADMAP.md#day-6--computer-architecture-and-fpga) [![RTL Design](assets/badges/rtl-design.svg)](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) [![Digital Design](assets/badges/digital-design.svg)](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) [![FSM](assets/badges/fsm.svg)](https://github.com/CircuitSage25/FSM-Design-Collection)

## Portfolio analytics

<picture>
  <source media="(max-width: 600px)" srcset="assets/analytics-mobile.svg">
  <img src="assets/analytics.svg" alt="14 Verilog RTL files and 10 SystemVerilog testbenches. 10 of 50 projects published, 30 simulation runs passed and 30 injected faults detected.">
</picture>

<sub>Days 1–2 · The chart counts HDL files in the ten project repositories. It excludes Python automation. [How the numbers are calculated](scripts/analytics.py)</sub>

## RTL design and hardware protocols

In my [asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design), a read frees space before the writer can see it. I used an independent queue to check that the delay never caused a lost or reordered byte in the [three clock scenarios](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/main/tb/bench.sv).

| Project | What I verified |
|---|---|
| [Asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) | 745 ordered reads across three clock pairs and all 17 occupancy levels |
| [AXI4-Lite](https://github.com/CircuitSage25/AXI4-Lite-Controller) | 288 writes and 576 reads with independent response stalls |
| [SPI and I²C](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers) | 256 SPI exchanges and 48 I²C write attempts, including 24 stretched clocks |
| [UART](https://github.com/CircuitSage25/UART-Controller-RTL) | 258 TX and 259 RX frames, including recovery after a framing error |
| [32-bit ALU](https://github.com/CircuitSage25/ALU32-RTL-Design) | 66,560 vectors across 12 operations and four reserved opcodes |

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

I run the same self-checking testbench in **Icarus Verilog** and **Verilator**, then use **Yosys** to synthesize the design and repeat the tests on its gate-level netlist. GitHub Actions runs the checks on every push.

I also test the testbench. For example, a four-bit adder can produce the correct sum with a broken overflow flag. My [arithmetic testbench](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/blob/main/tb/bench.sv) checks both and [catches the fault](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/blob/main/results/faults.txt) when overflow is forced low.

<details>
<summary><strong>Engineering interests and planned projects</strong></summary>

- **VLSI and verification** · FPGA development, assertions, UVM, CMOS and ASIC physical design
- **Computer architecture** · RISC-V pipelines, memory and clock domain crossing
- **Embedded systems** · Microcontrollers, control systems, analog electronics and PCB design
- **Signals and communications** · DSP, analog communication and digital modulation

Planned projects include a UVM lab, an OpenLane implementation, a pipelined RISC-V processor, an FIR accelerator and an OFDM system.

</details>

## 🌐 Connect With Me

[![LinkedIn](assets/badges/linkedin.svg)](https://www.linkedin.com/in/lawish-bhatia-867608320/) [![Gmail](assets/badges/gmail.svg)](mailto:lawishwork2007@gmail.com) [![GitHub](assets/badges/github.svg)](https://github.com/CircuitSage25)

[Project tracker](https://github.com/CircuitSage25/ECE-Engineering-Portfolio/blob/main/PROJECT_TRACKER.md) · [MIT license](LICENSE)
