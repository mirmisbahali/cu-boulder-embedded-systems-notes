Symmetric Multi Processing - Multiple CPU cores with common shared memory (uniform access) and *One OS* level interrupt handler mapping and task load balancing.

---

## In Plain English
Now imagine one big open-plan office instead of separate shops: a single manager (one OS) oversees every worker (every core), and everyone reaches into the same shared filing cabinet (shared memory) at roughly the same speed no matter who they are. The manager can freely move any task to whichever worker is free. That's **SMP** — one operating system transparently spreading work across all the cores it controls.

## Breaking It Down
- **Common shared memory (uniform access)** — every core sees the same memory and (ideally) takes the same amount of time to reach any part of it. Compare with [[NUMA]], where that's *not* true.
- **One OS** — a single operating system instance is aware of and controls all the cores, unlike [[AMP]]'s multiple separate instances.
- **Interrupt handler mapping** — the OS decides which core handles which hardware interrupt, and can move that around.
- **Task load balancing** — the OS automatically shifts threads between cores to keep them all roughly equally busy, rather than leaving one core idle while another is overloaded.

## How It Fits In
SMP is the everyday model behind most desktop/server multi-core systems and is the direct contrast to [[AMP]]. It can be combined with [[NUMA]] memory (common in big multi-socket servers) or with uniform memory. [[SMT]] is a different, complementary trick that makes a *single* SMP core look like two to the scheduler.