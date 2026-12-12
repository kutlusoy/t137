#include <openssl/evp.h>
#include <stdio.h>
#include <time.h>
int main(void){unsigned char in[65]={1},out[32]; unsigned int len; EVP_MD_CTX *c=EVP_MD_CTX_new(); for(int a=0;a<2;a++){clock_t t=clock();for(int i=0;i<500000;i++){if(!EVP_DigestInit_ex(c,a?EVP_shake256():EVP_sha256(),NULL)||!EVP_DigestUpdate(c,in,65))return 1;if(a){if(!EVP_DigestFinalXOF(c,out,32))return 1;}else if(!EVP_DigestFinal_ex(c,out,&len))return 1;in[1]=out[0];}printf("%s %.1f ns/hash\n",a?"SHAKE256":"SHA256",1e9*(clock()-t)/CLOCKS_PER_SEC/500000);}EVP_MD_CTX_free(c);}
