A thread with normal thread state including stack, registers, PC, but also including signal handlers, task variables, task ID and name, priority, entry point, and a number of state and inter-task communication data contained.

---

## In Plain English
A **Kernel Task** is what the operating system calls the little record card it keeps for every thread it's responsible for running. People often call this card a **TCB** (Task/Thread Control Block). Think of it like a hospital patient's chart: when a nurse (the scheduler) steps away from a patient (a thread) and comes back later — or a *different* nurse picks up the same patient — the chart tells them exactly where things stand, so care can continue without missing a beat.

## Breaking It Down
The "normal thread state" plus the extra bookkeeping data are all just fields written on that card:
- **Stack** — the thread's scratch paper for local variables and function calls in progress.
- **Registers** — the small, fast values the CPU was holding in its "hands" the instant the thread stopped running (numbers it was about to use).
- **PC (Program Counter)** — a bookmark: the exact next instruction the thread should execute when it resumes.
- **Signal handlers** — instructions for "if interrupted by event X, run this code instead."
- **Task variables** — small thread-specific values (like a name tag each thread keeps in its own pocket).
- **Task ID and name** — how the OS and humans refer to this particular thread.
- **Priority** — how important this thread is when the scheduler decides who runs next.
- **Entry point** — the very first instruction to run if this thread has never executed before.
- **Inter-task communication data** — mailboxes/queues/semaphores info used to talk to other threads.

## How It Fits In
The OS uses this card every time it performs a [[Context Switch]]: it *saves* the current thread's card during [[preemption]], and *restores* the next thread's card during [[Dispatch]]. A Kernel Task only describes a single thread of execution — a fuller program with its own protected memory and more state is a [[RTP or Process]], which can contain one or more of these.
