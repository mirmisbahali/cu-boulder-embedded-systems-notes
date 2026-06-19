when an RTOS scheduler selects a thread ready to run, restores state associated with the thread, and transfers execution control back to the thread's last PC if it was [[preempted]] earlier (or to its entry point if the thread is ready to run for the first time.)

---

## In Plain English
Think of a relay race. When it's a runner's turn to take the baton, the coach (the scheduler) hands it to them at *exactly* the spot they need to start from — either picking up right where a previous leg left off, or, if it's their very first leg, starting them fresh at the starting line. **Dispatch** is the coach handing over the baton and saying "go."

## Breaking It Down
- **Selects a thread ready to run** — the scheduler picks the next thread to execute, usually the highest-priority one waiting in the ready queue.
- **Restores state associated with the thread** — pulls the saved register/PC values back out of that thread's [[Kernel Task]] card.
- **Transfers execution control back to the thread's last PC** — if the thread was [[preemption|preempted]] before, resume exactly where it stopped.
- **Or to its entry point** — if this is the thread's very first run, start at the beginning of its function instead, since there's no "last spot" yet.

## How It Fits In
Dispatch is the final step of the cycle: [[preemption]] stops the old thread → [[Context Switch]] saves/restores the state → **Dispatch** actually hands the CPU to the new thread and lets it run.