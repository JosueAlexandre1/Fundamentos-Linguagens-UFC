#include <stdio.h>

void dobrar_valor(int x) {
    x = x * 2;
    printf("Dentro da função (valor): %d\n", x);
}

void dobrar_referencia(int* x) {
    *x = (*x) * 2;
    printf("Dentro da função (referência): %d\n", *x);
}

int main() {
    int a = 10;
    int b = 10;

    dobrar_valor(a);
    printf("Fora da função (valor): %d\n", a);

    dobrar_referencia(&b);
    printf("Fora da função (referência): %d\n", b);

    return 0;
}
