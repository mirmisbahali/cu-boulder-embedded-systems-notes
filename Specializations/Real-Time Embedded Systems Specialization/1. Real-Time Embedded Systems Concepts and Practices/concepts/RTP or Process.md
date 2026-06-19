a thread of execution with stack, register state and PC state along with significant additional software state such as copies of all I/O descriptors (much more than a task TCB for example) including a protected memory data segment (protected from writes by other processes).

---

## In Plain English
If a [[Kernel Task]] (a thread) is one employee's desk, an **RTP (Real-Time Process)** is the *entire private office* that desk sits in — with its own locked door, its own filing cabinet, and its own phone line, none of which any other office can touch. A process always has at least one thread inside it, but it carries a lot more baggage around with it than a thread does.

## Breaking It Down
- **Stack, register state, PC state** — same idea as a thread/[[Kernel Task]]: a bookmark and scratch paper for where execution is.
- **I/O descriptors** — handles to open files, sockets, and devices. A process keeps its *own full set* of these (much more to track than a bare thread).
- **Protected memory data segment** — the process's private memory, fenced off so no *other* process can accidentally (or maliciously) read or write it. Threads *inside the same process*, by contrast, freely share this memory with each other — that's exactly what makes threads lighter-weight but also riskier (one thread's bug can corrupt another thread's data).

## Process vs. Thread, side by side

| | Process (RTP) | Thread ([[Kernel Task]]) |
|---|---|---|
| Memory | Has its own protected memory, isolated from other processes | Shares memory with other threads in the same process |
| Cost to create | Expensive (OS sets up a whole new protected address space) | Cheap (just a new stack + register set inside existing memory) |
| Communication with peers | Needs explicit IPC (pipes, sockets, shared memory) | Can read/write shared variables directly |
| Crash impact | A bug usually only crashes that one process | A bug can corrupt the whole process, including other threads |

## How It Fits In
The example in [[Basics of Threads (pthread)]] creates two threads (`t1`, `t2`) that live *inside the same process* (the running program) and share its memory — that's the practical difference this note is describing.