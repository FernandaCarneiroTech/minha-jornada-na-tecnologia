algoritmo "SequenciaFibonacciPara"

var
   A, B, Proximo, C, Quantidade: Inteiro

inicio
   A <- 0
   B <- 1

   Escreva("Quantos numeros da sequencia deseja ver? ")
   Leia(Quantidade)

   Para C de 1 ate Quantidade faca
      Escreva(A, " ")

      Proximo <- A + B
      A <- B
      B <- Proximo
   FimPara

fimalgoritmo
