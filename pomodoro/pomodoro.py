import time
from playsound3 import playsound
pomo = 0
resposta = input('Deseja iniciar o pomodoro? ')
tempo = int(input('quanto tempo seu pomodori vai durar? '))
pausa = int(input('quanto tempo sua pausa vai durar? '))

while resposta == 's':
    for i in range(4):
        resposta = input('Deseja iniciar o pomodori? ')
        if resposta == 's':
            print(f'inicio do {i+1} pomodori')
            for i in range(tempo):
                time.sleep(60)
                print(f'{i+1} minuto se passou')
            playsound(r"C:\Users\pc\Downloads\[Five Nights at Freddy's] - 6 AM [RLadrIPM3dM].mp3")
            pomo += 1
            print(f'inicio da pausa')
            for j in range(pausa):
                time.sleep(60)
                print(f'{j+1} minuto se passou')
            print(f'fim da pausa')
            playsound(r"C:\Users\pc\Downloads\talking angela - amiga linda [bsQwbUfhZ3Q].mp3")
        else: 
            break
    if resposta != 's':
        break
    else:
        print(f'{pomo//4} ciclos completos \niniciando pausa longa')
        time.sleep(5)
        resposta = input('Deseja iniciar novo ciclo? ')

print(f'fim do período de estudo. \npomodoris concluídos: {pomo} \nciclos completos: {pomo//4}')
playsound(r"C:\Users\pc\Downloads\ah querida arrasou bonita [jSAFN5umRA8].mp3")
