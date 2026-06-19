Non-Uniform Memory Access - Each CPU has local and non-local memory with different access latencies (e.g. Intel Xeon with QPI).

---

## In Plain English
Imagine your own desk drawer right next to you (grab something instantly) versus a supply closet down the hall that you share with the whole floor (have to walk over, and maybe wait if someone's already there). Both store useful stuff, but one is clearly faster to reach. **NUMA** describes a computer where memory works the same way: each CPU has some memory that's "close" (fast) and some that's "far" (slower, because it physically belongs to a different CPU/socket and has to be reached over an interconnect).

## Breaking It Down
- **Local memory** — RAM physically attached to *this* CPU; fastest to access.
- **Non-local memory** — RAM attached to a *different* CPU; still accessible, just slower, because the request has to travel over an interconnect (the note mentions Intel's QPI — QuickPath Interconnect — as a real example of that "hallway" link between CPUs).
- **Different access latencies** — the key consequence: the *same* memory instruction can take different amounts of time depending on *which* CPU issued it and *which* memory it's reaching for.

## How It Fits In
NUMA matters a lot for real-time systems: if a thread randomly gets moved (load-balanced) by [[SMP]] to a different core, its memory accesses might suddenly become slower (now "non-local"), hurting predictability — exactly the kind of surprise real-time systems try to avoid. This is part of why [[AMP]]-style thread pinning (keeping a thread's memory access pattern consistent) is appealing for time-critical work.