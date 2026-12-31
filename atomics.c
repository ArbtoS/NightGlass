/* ARMv5 ohne Exklusivbefehle. Die drei vom Compiler angeforderten
 * 32-Bit-Operationen mit derselben POSIX-Sperre serialisieren. */
#include <pthread.h>
static pthread_mutex_t lock=PTHREAD_MUTEX_INITIALIZER;
unsigned exchange32(volatile unsigned *,unsigned) __asm__("__sync_lock_test_and_set_4");
unsigned compare32(volatile unsigned *,unsigned,unsigned) __asm__("__sync_val_compare_and_swap_4");
unsigned subtract32(volatile unsigned *,unsigned) __asm__("__sync_fetch_and_sub_4");
unsigned exchange32(volatile unsigned *p,unsigned v){
    pthread_mutex_lock(&lock);unsigned old=*p;*p=v;pthread_mutex_unlock(&lock);return old;
}
unsigned compare32(volatile unsigned *p,unsigned expect,unsigned v){
    pthread_mutex_lock(&lock);unsigned old=*p;if(old==expect)*p=v;pthread_mutex_unlock(&lock);return old;
}
unsigned subtract32(volatile unsigned *p,unsigned v){
    pthread_mutex_lock(&lock);unsigned old=*p;*p=old-v;pthread_mutex_unlock(&lock);return old;
}
