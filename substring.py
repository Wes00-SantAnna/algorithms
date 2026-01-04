# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///


def main() -> None:

    s = input("")                                             # recebe a string de entrada

    char_set = set()                                          # valores únicos
    left = 0                                                  # controle
    max_length = 0                                            # contador 


    for rigth in range(len(s)):                               # loop para iterar sobre a string de entrada 
        while s[rigth] in char_set:                           # loop que de verificação para caso da letra já tenha sido mapeada
            char_set.remove(s[left])
            left += 1                                         # incremento da janela

        char_set.add(s[rigth])                                # adiciona o char que não está na cahr_set
        max_length = max(max_length, rigth - left + 1)        # cálculo que vai retornar o valor máximo da substring


    print(max_length)


if __name__ == "__main__":
    main()
