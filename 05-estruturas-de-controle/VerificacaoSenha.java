import java.util.Scanner; // Importa a classe Scanner para ler a entrada do usuário

public class VerificacaoSenha {

    public static void main(String[] args) {
        String senhaCorreta = "1234"; // A senha definida para acesso
        int tentativas = 0;           // Contador de tentativas do usuário
        int limiteTentativas = 3;     // Número máximo de tentativas permitidas

        // Cria um objeto Scanner para capturar a entrada do teclado
        Scanner scanner = new Scanner(System.in);

        System.out.println("Bem-vindo ao sistema de acesso!");

        // Loop principal que continua enquanto as tentativas não excederem o limite
        while (tentativas < limiteTentativas) {
            System.out.print("Digite a senha (ou 'sair' para desistir): ");
            String entradaUsuario = scanner.nextLine(); // Lê a linha completa digitada pelo usuário

            // Verifica se o usuário quer desistir
            if (entradaUsuario.equalsIgnoreCase("sair")) { // .equalsIgnoreCase() ignora maiúsculas/minúsculas
                System.out.println("Você desistiu do acesso. Volte sempre!");
                break; // Sai do loop imediatamente
            }

            // Compara a entrada do usuário com a senha correta
            if (entradaUsuario.equals(senhaCorreta)) { // .equals() é usado para comparar strings em Java
                System.out.println("Acesso permitido! Bem-vindo!");
                break; // Sai do loop, pois a senha está correta
            } else {
                tentativas++; // Incrementa o contador de tentativas
                // Informa ao usuário que a senha está incorreta e quantas tentativas restam
                System.out.println("Senha incorreta. Tentativas restantes: " + (limiteTentativas - tentativas));
                // O 'continue' aqui é opcional, mas explicitamente pula para a próxima iteração do loop
                continue;
            }
        }

        // Verifica se o loop terminou porque as tentativas foram excedidas
        if (tentativas == limiteTentativas) {
            System.out.println("Número de tentativas excedido. Acesso bloqueado por segurança.");
        }

        scanner.close(); // É importante fechar o Scanner para liberar recursos
    }
}