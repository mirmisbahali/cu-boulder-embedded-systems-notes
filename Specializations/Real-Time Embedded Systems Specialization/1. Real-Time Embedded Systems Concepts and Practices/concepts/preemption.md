when the current thread executing on a CPU is placed back on the ready queue by the scheduler and state information saved so that a different thread can be allocated the CPU

---

## In Plain English
Imagine a manager walks up to a worker who is mid-task and says "stop right here, I'm giving the CPU to someone more important." The manager notes exactly where the worker stopped, sends them back to the waiting line (the **ready queue**), and waves the higher-priority worker in. That tap-on-the-shoulder is **preemption** — it's an action the *scheduler* takes, not something the thread chooses to do itself.

## Breaking It Down
- **Ready queue** — the waiting line of threads that are able to run but aren't currently using the CPU.
- **State information saved** — the thread's [[Kernel Task]] "card" is updated with exactly where it stopped, so it can pick back up later without losing its place.
- **Allocated the CPU** — handed the chance to actually execute on a core.

## How It Fits In
Preemption is the *trigger*. Once the scheduler decides to preempt, the actual act of saving the old thread's state and loading the new thread's state is the [[Context Switch]]. The very last step — handing control to the new thread and letting it actually run — is [[Dispatch]].

```mermaid
stateDiagram-v2
    [*] --> Ready
    Ready --> Running: Dispatch
    Running --> Ready: Preemption
    Running --> [*]: Thread completes
```