### Introduction to Scheduling Theory for Real-Time Systems
### Learning Objectives
- CPU Scheduling Overview
	- Linux CFS (Completely Fair Scheduler)
	- Linux CFQ (Completely Fair Queue for I/O)
	- We really want an "unfair" scheduler for Real-Time
- RTOS Schedulers and POSIX RT - Linux, FreeRTOS, VxWorks
- RT Services - How to Define?
- Linux POSIX RT Thread Analysis and Debug
	- [[AMP]] - Cooperative Single Cores - Asymmetric Multi-processing
	- [[SMP]] - Multi-Core Load Balanced Symmetric Multi-processing
	- SCHED_FIFO
	- Synchronization
	- Issues from "Fair" Operating Systems vs. Same in "Unfair" RTOS.

#### Key Terminology
- [[Kernel Task]]
- [[RTP or Process]]
- [[Context Switch]]
- [[preemption]]
- [[Dispatch]]
- [[AMP]]
- [[NUMA]]
- [[SMT]]
- [[Flynn's Taxonomy]]

### Fair vs. Unfair Scheduling
#### CFS (Completely Fair Scheduler) in Linux - Fair!
- Linux 2.6.23 Introduction of CFS
- Fundamental concepts of Fair Scheduler - "Eveyone Get's a Slice of Pie (Time). Some Just Get Slices More Often".
- Requires PIT (Programmable Interval Timer) to Raise Time Based Interrupts - The Quantum
- Scheduling Changes Can be Made at Each Quantum "Tick"
- All Tasks (Threads) Should Make Progress - Fair
- Does Not Provide Predictable Response.
#### Priority Preemptive Run-to-Completion ROTS - Unfair!
- Tasks (Threads) Run at Priority Until:
	- Complete and Exit
	- Yield, Sleep, Activate Higher Priority Task or Block on Secondary Resource (System Call)
	- Interrupt Raised.
### Flynn's Computer Architecture Taxonomy
![[flynns_computer_architecture_taxonomy.png]]
- GPC has become MIMD with SIMD Instruction Sets and SIMD Offload (GP-GPU)
	- [[NUMA]] Vs. [[UMA]] (Trend away from [[UMA]] to [[NUMA]] or [[MCH]] vs. [[IOH]])
	- [[SMP]] with One OS (Shared Memory, CPU-balanced Interrupt Handling. Process Load Balancing. Multi-User, Multi-Application, CPU Affinity Possible).
	- MIMO - Single Program Multi-Data vs. Multi-Program Multi-Data
- Embedded has traditionally been SISD or MIMD AMP
	- Need for SMP in Embedded?
	- SIMD Offload and Acceleration Quite Useful (DSP, Image Processing, Error Correction Codes, Encryption, etc.)
- GP-GPU is a new class SPMD - Single Program, Multiple Data (thread gridding) - not covered in this course.