#include <stdio.h>
#include <stdlib.h>

void skor_degis(int *ev_sahibi, int *deplasman);

int uzunluk_bul(char *kullanici_adi);

int main(void){

    int besiktas_gol = 2;
    int galatasaray_gol = 4;

    skor_degis(&besiktas_gol, &galatasaray_gol);

    printf("Besiktas %i-%i Galatasaray\n", besiktas_gol, galatasaray_gol);

    if (besiktas_gol>galatasaray_gol)
    {
        printf("Besiktas Sampiyon!\n");
    }
    else{
        printf("Italiano istifa!\n");
    }

// ********************************************************************* 
    int n;
    int not;
    double toplam = 0;
    double ortalama;

        printf("Ogrenci sayisini giriniz: ");
            scanf("%i",&n);

    int *notlar = malloc(n * sizeof(int));

    if(notlar == NULL)
    {
        printf("Bir Not Girmediniz.\n");
        return 3;
    }

    for (int i=0 ; i<n; i++)
    {
        printf("%i. Ogrencinin notunu giriniz: ", i+1);
            scanf("%i", &not);

            if (not>100 || not<0)
            {
                printf("Gecerli bir not giriniz!\n");
                i--;
            }
            else
            {
                notlar[i] = not;
                toplam += not;
            }
    }

    ortalama = toplam/n;

        free(notlar);

    printf("Sinif Ortalamasi: %.1lf \n",ortalama);

// *******************************************************************
char nick[30];
int uzunluk = 0;

    printf("Kullanici adinizi giriniz: ");
        scanf("%29s", nick);
    
    uzunluk = uzunluk_bul(nick);
    
    if (uzunluk<4)
    {
        printf("kullanici adiniz cok kisa!");
    }
    else if (uzunluk>20)
    {
        printf("kullanici adiniz cok uzun!");
    }
    else{
        printf("kayit başarili!");
    }

int sayi;

    printf("Kaç tane ayakkabın var? ");
        scanf("%i", &sayi);

    printf("%i kadar ayakkabin var", sayi);

    return 0;
}

void skor_degis(int *ev_sahibi, int *deplasman){
    
    int temp = 0;

    temp = *ev_sahibi;
    *ev_sahibi = *deplasman;
    *deplasman = temp;
    }

int uzunluk_bul(char *kullanici_adi){

int sayac = 0;

    while (*kullanici_adi != '\0'){
        sayac++;
        kullanici_adi++;
    }
    return sayac;
}