$$
\{\text{Single Instruction},\ \text{Multi-Instruction}\}
\times
\{\text{Single Data},\ \text{Multi-Data}\}
$$

---

## In Plain English
Flynn's Taxonomy just asks two yes/no questions about a computer: "Is it running **one** stream of instructions or **many**?" and "Is it working on **one** piece of data at a time or **many**?" Multiplying those two yes/no answers together (like the set notation above shows) gives exactly **4 possible kinds of machine**.

## Breaking It Down

| | Single Data | Multiple Data |
|---|---|---|
| **Single Instruction** | **SISD** — one instruction stream works on one data item at a time. *Example: a classic single-core CPU running ordinary code.* | **SIMD** — one instruction stream applies the *same* operation to *many* data items at once. *Example: a GPU shading a million pixels, or vector instructions speeding up image processing.* |
| **Multiple Instruction** | **MISD** — many instruction streams all work on the *same* single data item. *Rare in practice; used in some fault-tolerant systems that run several algorithms on the same input and compare results.* | **MIMD** — many independent instruction streams, each working on its own data. *Example: a multi-core CPU where each core runs a different program/thread — this is what most modern [[SMP]] and [[AMP]] systems are.* |

## How It Fits In
Modern embedded and general-purpose systems are mostly **MIMD** at the CPU level (multiple cores doing independent work, as in [[SMP]] or [[AMP]]), often *with* a SIMD instruction set built in for specific operations (e.g. DSP, encryption, image processing) — so a single real machine can use more than one Flynn category at once, just for different parts of its workload.
