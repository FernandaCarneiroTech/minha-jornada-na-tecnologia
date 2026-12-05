algoritmo "conteAte10"
var
   valor, contador: Inteiro

inicio
    contador <-10
    Escreva ("Voce quer contar ate quanto usuario ?")
    Leia (valor)
     Se (valor >= 0) e (valor <= 10) entao
    Escreval (" Entao vamos contar ate" , valor )
    Enquanto (contador >= 0) faca
             EscrevaL (contador)
             contador <- contador -1
             FimEnquanto
             
    Escreval ("UFA ! TERMINEI DE CONTAR!")
    
    Senao
     Escreval("ATENCAO: Digite um numero entre 0 e 10!")
      Escreval("Nao foi possivel realizar a contagem.")

FimSe

fimalgoritmo
