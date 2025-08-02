#include <stdio.h>
#include <string.h>

int main() {
    char senha_correta[] = "1234";
    char entrada_usuario[100];
    int tentativas = 0;
    int limite_tentativas = 3;

    printf("Bem-vindo ao sistema de acesso!\n");

    while (tentativas < limite_tentativas) {
        printf("Digite a senha (ou 'sair' para desistir): ");
        fgets(entrada_usuario, sizeof(entrada_usuario), stdin);
        entrada_usuario[strcspn(entrada_usuario, "\n")] = 0;

        if (strlen(entrada_usuario) == 0) {
            printf("Entrada vazia. Por favor, digite algo.\n");
            continue;
        }

        if (strcmp(entrada_usuario, "sair") == 0) {
            printf("Você desistiu do acesso. Volte sempre!\n");
            break;
        }

        if (strcmp(entrada_usuario, senha_correta) == 0) {
            printf("Acesso permitido! Bem-vindo!\n");
            break;
        } else {
            tentativas++;
            printf("Senha incorreta. Tentativas restantes: %d\n", (limite_tentativas - tentativas));
        }
    }

    if (tentativas == limite_tentativas) {
        printf("Número de tentativas excedido. Acesso bloqueado por segurança.\n");
    }

    return 0;
}
