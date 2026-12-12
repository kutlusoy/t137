#include <stdint.h>
#include <stddef.h>
#include <string.h>
#define MAX_LEAVES 64
#define WIDTH 32
struct leaf { uint32_t index; uint8_t hash[WIDTH]; };
typedef void (*hash_fn)(const uint8_t *, size_t, uint8_t *);
int verify(const uint8_t root[32], unsigned height, const struct leaf *leaves, size_t n, const uint8_t *proof, size_t count, hash_fn hash) {
    struct leaf a[MAX_LEAVES];
    uint8_t buf[65]; size_t pos=0;
    if (!root || !leaves || !hash || (!proof && count) || height<1 || height>20 || n<1 || n>MAX_LEAVES || count>height*n) return 0;
    for(size_t i=0;i<n;i++) if(leaves[i].index >= (1u<<height) || (i && leaves[i-1].index>=leaves[i].index)) return 0;
    memcpy(a,leaves,n*sizeof(*a)); buf[0]=1;
    for(unsigned level=0;level<height;level++) {
        size_t out=0;
        for(size_t k=0;k<n;) {
            uint32_t i=a[k].index; const uint8_t *x=a[k++].hash,*y;
            if (!(i&1) && k<n && a[k].index==i+1) y=a[k++].hash;
            else { if(pos==count) return 0; y=proof+32*pos++; }
            memcpy(buf+1,(i&1)?y:x,32); memcpy(buf+33,(i&1)?x:y,32);
            a[out].index=i/2; hash(buf,sizeof(buf),a[out++].hash);
        }
        n=out;
    }
    return pos==count && n==1 && memcmp(a[0].hash,root,32)==0;
}
