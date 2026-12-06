algoritmo "SequenciaFibonacciEnquanto"

var
   A, B, Proximo, C, Quantidade: Inteiro

inicio
   A <- 0
   B <- 1
   C <- 1

   Escreva("Quantos numeros da sequencia deseja ver? ")
   Leia(Quantidade)

   Enquanto (C <= Quantidade) faca
      Escreva(A, " ")

      Proximo <- A + B
      A <- B
      B <- Proximo

      C <- C + 1
   FimEnquanto

fimalgoritmo
