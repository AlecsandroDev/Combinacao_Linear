import matplotlib.pyplot as plt

def model_geometric(vetores: list):
    print(vetores)

    # Soma vetorial: R = A + B
    x_result = vetores[0][0] + vetores[1][0]
    y_result = vetores[0][1] + vetores[1][1]

    # Descobrir o maior valor antes de desenhar
    max_size = max(abs(vetores[0][0]), abs(vetores[0][1]),
                   abs(vetores[1][0]), abs(vetores[1][1]),
                   abs(x_result), abs(y_result)) + 2

    fig, ax = plt.subplots()
    origem = [0, 0]

    # Vetor A
    ax.quiver(*origem, vetores[0][0], vetores[0][1], angles='xy', scale_units='xy', scale=1, color=vetores[0][2])
    ax.plot(vetores[0][0], vetores[0][1], 'o', color=vetores[0][2])
    ax.text(vetores[0][0]+0.3, vetores[0][1]+0.3, f"A ({vetores[0][0]}, {vetores[0][1]})", fontsize=9)

    # Vetor B (a partir da ponta do A)
    ax.quiver(vetores[0][0], vetores[0][1], vetores[1][0], vetores[1][1], angles='xy', scale_units='xy', scale=1, color=vetores[1][2])
    ax.plot(vetores[0][0] + vetores[1][0], vetores[0][1] + vetores[1][1], 'o', color=vetores[1][2])
    ax.text(vetores[0][0] + vetores[1][0] + 0.3, vetores[0][1] + vetores[1][1] + 0.3,
            f"B ({vetores[1][0]}, {vetores[1][1]})", fontsize=9)

    # Vetor Resultante
    ax.quiver(*origem, x_result, y_result, angles='xy', scale_units='xy', scale=1, color=vetores[2][2])
    ax.plot(x_result, y_result, 'o', color=vetores[2][2])
    ax.text(x_result + 0.3, y_result - 1, f"R ({x_result}, {y_result})", fontsize=10, fontweight='bold')

    # Limites e grid
    ax.set_xlim(-max_size, max_size)
    ax.set_ylim(-max_size, max_size)
    ax.set_xticks(range(-max_size, max_size + 1))
    ax.set_yticks(range(-max_size, max_size + 1))
    ax.grid(True)
    ax.set_aspect('equal')

    try:
        plt.get_current_fig_manager().set_window_title("Soma Vetorial Geométrica")
    except:
        pass

    plt.show()
