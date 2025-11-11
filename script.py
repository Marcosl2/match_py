nota = 10

classificacao = ""

match nota:
    case 1:
        classificacao = "mau"
    case 2:
        classificacao = "satisfaz"
    case 3:
        classificacao = "bom"
    case 4:
        classificacao = "muito bom"
    case 5:
        classificacao = "excelente"
    case _:
        classificacao = "invalida"
print(classificacao)
