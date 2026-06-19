Asymmetric Multi-Processing - Multiple CPU cores with Local memory and message passing interconnection network with application specific task workloads running on *Multiple OS Instances* or [[SMP]] with Thread Affinity so Threads are "assigned" to core, disabling load balancing for those threads.

---

## In Plain English
Imagine a small mall with several independent shops, each with its own manager, its own staff, and its own cash register — none of them share employees or a cash drawer with the shop next door. If a shop needs to talk to another shop, someone has to physically walk a note over. That's **AMP**: each CPU core (or group of cores) runs its *own* operating system instance, with its *own* memory, handling its *own* specific job, and the only way cores talk to each other is by explicitly passing messages.

## Breaking It Down
- **Multiple CPU cores with local memory** — each core (or cluster) has memory that belongs to it, not a shared pool everyone reaches into.
- **Message passing interconnection network** — since memory isn't shared, cores must explicitly send messages to communicate (like the note carried between shops).
- **Application specific task workloads** — each core is often dedicated to one job (e.g. one core runs the motor controller, another runs the display).
- **Multiple OS instances** — literally separate copies of an operating system (or RTOS) running side-by-side, one per core/group, instead of one OS managing everything.
- **[[SMP]] with Thread Affinity** — alternatively, you *can* run one shared OS ([[SMP]]) but "pin" (assign) specific threads to specific cores and turn off load balancing for them, which makes an SMP system *behave* like AMP for those threads.
- **Disabling load balancing** — normally an OS shuffles threads across cores to keep all cores equally busy; AMP-style pinning turns that shuffling off so a thread always runs on the same dedicated core (useful for predictable real-time timing).

## How It Fits In
AMP is the opposite philosophy from [[SMP]]: AMP favors *predictability and isolation* (good for real-time, since one core's load can't bleed onto another's timing), while SMP favors *flexibility and efficiency* (any core can run any thread). See also [[NUMA]], since AMP's "local memory per core" idea is closely related to non-uniform memory access.