When a CPU is multiplexed (shared) by more than one thread of execution and the scheduler provides preemption, when the scheduler does preempt a thread in order to dispatch another, it must save state information associated with the currentlyl executing thread (e.g. register values including PC) so that this thread can later be dispatched again to restore its thread of execution without a state error.

---

## In Plain English
Picture pausing a video game right in the middle of a level so a friend can play their save file on the same console. For your friend to play correctly, the console has to remember *exactly* your health, position, and inventory — and for you to resume later without anything being broken, it has to put all of that back exactly as it was. A **Context Switch** is the console doing that save-and-restore work in between turns.

## Breaking It Down
- **Multiplexed (shared) CPU** — only one CPU core, but many threads taking turns on it.
- **Register values including PC** — the small set of "in progress" values the CPU was working with, including the bookmark (Program Counter) of the next instruction to run.
- **"Without a state error"** — the whole point of saving everything carefully: when the thread comes back, it must behave as if it was never interrupted at all.

## How It Fits In
A Context Switch is the *middle step* sandwiched between two other concepts:
1. [[preemption]] — the scheduler decides to stop the current thread and saves its state.
2. **Context Switch** (this note) — the actual save/restore of register and PC state happens here.
3. [[Dispatch]] — the *next* thread's saved state is restored and it resumes (or starts) running.

```mermaid
stateDiagram-v2
    Running --> Saved_State: Preemption begins Context Switch
    Saved_State --> Ready_Queue: Thread's Kernel Task updated
    Ready_Queue --> Restored_State: Dispatch begins Context Switch
    Restored_State --> Running: Thread resumes at saved PC
```