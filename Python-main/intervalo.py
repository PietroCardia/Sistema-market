from datetime import datetime, timedelta

def intervalo_tempo(data_inicial: datetime, data_final: datetime) :

    intervalo = data_final - data_inicial
    return intervalo


abacaxi = intervalo_tempo(datetime(2024, 6, 1), datetime(2024, 6, 15))
print(f"Dias de intervalo: {abacaxi}")