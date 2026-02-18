from clases.jugador import Jugador
from clases.enemigo import Enemigo
import random


def main():
    nombre_jugador = input(
        "¡Bienvenido a la aventura en el espacio! por favor, ingresa el nombre: "
    )
    jugador = Jugador(nombre_jugador)

    enemigos = [
        Enemigo("Alien", 50, 10),
        Enemigo("Robot", 50, 10),
        Enemigo("Monstruo", 70, 15),
    ]

    enemigos_derrotados =[]

    print("que comience el juego")


    while enemigos:
        enemigo_actual = random.choice (enemigos)
        if enemigo_actual in enemigos_derrotados:
            continue #saltea el while

        print (f"Te enfrentas a {enemigo_actual.nombre}")

        while  enemigo_actual.salud > 0:
            accion = input ("qque desea hacer? (atacar/huir): ").lower()
            if accion == "atacar":
                dano_jugador = jugador.atacar()
                print (f"has atacado al jugar {enemigo_actual.nombre} y le causaste {dano_jugador} daño")
                enemigo_actual.recibir_dano(dano_jugador)

                if enemigo_actual.salud > 0:
                    dano_enemigo = enemigo_actual.atacar()
                    print (f"el enemigo {enemigo_actual.nombre} te atacó y te causó {dano_enemigo} de daño")
                    jugador.recibir_dano(dano_enemigo)

            elif accion == "huir":
                print ("Has dedicido huir del combate")
                break

        if jugador.salud <= 0:
            print ("¡Has perdido la partida!")
            break

        if enemigo_actual.salud <= 0:
            enemigos_derrotados.append(enemigo_actual)
            enemigos.remove (enemigo_actual)

        jugador.ganar_experiencia(20)
        continuar = input ("¿Quieres seguir explorando (s/n):").lower()

        if continuar != "s":
            print ("Gracias por haber jugado batallas galácticas")
            break

        if not enemigos:
            print ("Has derrotado todos los enemigos")


if __name__ == "__main__": #nos permite ejecutar desde el archivo principal
    main ()

