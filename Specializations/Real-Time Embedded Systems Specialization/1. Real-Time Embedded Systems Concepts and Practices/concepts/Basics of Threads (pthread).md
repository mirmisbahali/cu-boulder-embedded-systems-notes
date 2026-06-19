
```C
#include <stdlib.h>
#include <stdio.h>
#include <unistd.h>
#include <pthread.h> // Include this to work with threads

// create a function to pass in the pthread_create function.
void *routine() {
	printf("Test from thread\n");
	sleep(3);
	printf("Ending thread\n");
}

int main(int argc, char* argv[]) {
	pthread_t t1, t2; // datatype for thread
	
	pthread_create(&t1, NULL, &routine, NULL); // create thread t1
	pthread_create(&t2, NULL, &routine, NULL); // create thread t2
	pthread_join(t1, NULL); // wait for thread t1 to finish
	pthread_join(t2, NULL); // wait for thread t2 to finish
	return 0;
}
```

---

## In Plain English
`main()` here is like a supervisor who hires two workers (`t1`, `t2`), hands each of them the *same* job instructions (the `routine` function), then stands by the door waiting for both of them to clock out before locking up (`return 0`). Both workers start their job at roughly the same time and work independently — that's the whole point of threads: doing things concurrently instead of one strictly after the other.

## Walking Through the Code
- **`pthread_t t1, t2;`** — declares two variables of a special type that will act as "handles" (like employee ID badges) for the two threads we're about to create.
- **`pthread_create(&t1, NULL, &routine, NULL);`** — creates a brand-new thread and immediately starts it running the `routine` function. The arguments are: where to store the new thread's handle (`&t1`), thread attributes (`NULL` = use defaults), which function the thread should run (`&routine`), and what argument to pass into that function (`NULL` = none). This call returns *immediately* — it does not wait for the thread to finish; the new thread just starts running independently, in the background.
- **`pthread_create(&t2, ...)`** — same thing again, for a second, separate thread. Now there are 3 threads alive at once: `main`'s own thread, plus `t1` and `t2`.
- **`routine()`** — prints a message, sleeps for 3 seconds (simulating it doing some work), then prints another message before ending. Both `t1` and `t2` are running this *same* function body, but as two separate, independent executions.
- **`pthread_join(t1, NULL);`** — pauses (blocks) `main`'s own thread until `t1` has completely finished running. Without this, `main` could reach `return 0` and the whole program could exit *before* the threads finish their work.
- **`pthread_join(t2, NULL);`** — same idea, now waiting for `t2` to finish too.
- **`return 0;`** — only reached after *both* threads have completed, so the program exits cleanly with no work left hanging.

## How It Fits In
Each thread created by `pthread_create` gets its own [[Kernel Task]] (its own stack, registers, and PC) but shares the same memory and file handles as the rest of the program, because all three threads (`main`, `t1`, `t2`) live inside one [[RTP or Process]]. That's why `t1` and `t2` can run "at the same time" without needing to copy the whole program — see [[RTP or Process]] for the process-vs-thread comparison.

