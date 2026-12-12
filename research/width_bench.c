#include <openssl/evp.h>
#include <stdio.h>
#include <time.h>
int main(void) {
 const EVP_MD *md[]={EVP_sha256(),EVP_sha384(),EVP_sha512()};
 unsigned char in[129]={1},out[64]; unsigned int len;
 EVP_MD_CTX *c=EVP_MD_CTX_new(); if(!c)return 1;
 for(int r=0;r<3;r++) for(int j=0;j<3;j++) {
 int w=32+16*j; clock_t t=clock();
 for(int i=0;i<500000;i++) {
 if(!EVP_DigestInit_ex(c,md[j],NULL)||!EVP_DigestUpdate(c,in,1+2*w)||!EVP_DigestFinal_ex(c,out,&len)||len!=(unsigned)w)return 1;
 in[1]=out[0]; }
 printf("%d %d %.1f\n",r,w,1e9*(clock()-t)/CLOCKS_PER_SEC/500000); }
 EVP_MD_CTX_free(c); return 0;
}
