#include <pthread.h>
#include <stdlib.h>
#include <stdio.h>
#include <sched.h>
#include <syslog.h>
#include <sys/utsname.h>

void *helloThread() {
	syslog(LOG_INFO, "[COURSE:1][ASSIGNMENT:1] Hello World from Thread!");
	return NULL;
}



int main (int argc, char *argv[])
{
	struct utsname sysinfo;
	pthread_t t1;

	// Run uname -a and syslog
	uname(&sysinfo);
	syslog(LOG_INFO, "[COURSE:1][ASSIGNMENT:1] %s %s %s %s %s", 
			sysinfo.sysname,
			sysinfo.nodename,
			sysinfo.release,
			sysinfo.version,
			sysinfo.machine);

	// Log message from main
	syslog(LOG_INFO, "[COURSE:1][ASSIGNMENT:1] Hello World from Main!");

	// Create the thread
	pthread_create(&t1, NULL, &helloThread, NULL);
	
	// wait for the thread to finish
	pthread_join(t1, NULL);
	

   printf("TEST COMPLETE\n");

}
