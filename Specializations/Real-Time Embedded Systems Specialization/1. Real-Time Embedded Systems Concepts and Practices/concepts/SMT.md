Simultaneous Multi-threading - Super-scalar CPU micro-parallelism designed to support threads of execution.

---

## In Plain English
Picture one very skilled chef who, instead of cooking one dish completely before starting the next, juggles two dishes at the same time using the same kitchen and tools — whenever one dish needs the oven (busy) the chef quietly works on chopping for the other dish instead. From the dining room, it looks like two chefs are working, but it's really one chef working efficiently. That's **SMT** (you've probably heard the Intel marketing name: "Hyperthreading") — one physical CPU core pretending to be two "logical" cores by filling in its own idle moments with a second thread's work.

## Breaking It Down
- **Super-scalar CPU** — a CPU core that already has multiple internal execution units (it can do several small operations per clock cycle, not just one).
- **Micro-parallelism** — SMT exploits the tiny gaps where the core's execution units would otherwise sit idle (e.g. waiting on slow memory) by feeding them instructions from a *second* thread.
- **Designed to support threads of execution** — the hardware itself (not the OS) is built to track two threads' states at once and interleave their instructions on the same physical core.

## How It Fits In
Don't confuse this with [[SMP]]: SMP is about *multiple separate physical cores*; SMT is a trick *within a single physical core* to better use its internal hardware. An SMP system built from SMT-capable cores will show the OS *more logical cores than physical ones* (e.g. 4 physical cores → 8 logical cores), but the real-time guarantees are weaker, since the two logical "cores" on one physical core are still competing for the same underlying hardware resources.