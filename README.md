# Bot Humano para Solo Leveling Arise

Este bot utiliza **ADB** para automatizar el farmeo en Solo Leveling Arise con lógica de **humanización** para reducir el riesgo de baneo.

## Características
- **ADB Control:** Simulación de pulsaciones reales sin modificar la memoria del juego.
- **Humanización de Coordenadas:** Cada clic tiene una variación aleatoria de +/- 10 píxeles.
- **Tiempos Aleatorios:** Las esperas entre clics varían aleatoriamente entre rangos (ej. 2s a 4s).
- **Lógica de Estados:** Ciclo infinito de Lobby -> Selección de Fase -> Combate -> Resultados.

## Requisitos
1. **Python 3**
2. **Android Debug Bridge (ADB)**
3. Un dispositivo Android con **Depuración USB** habilitada.
4. (Opcional) Emulador con ADB activado.

## Instalación
En Termux (o cualquier PC con Python):
```bash
git clone https://github.com/TU_USUARIO/bot_humano.git
cd bot_humano
pkg install android-tools -y  # Solo en Termux
```

## Uso
1. Conecta tu dispositivo vía USB o red ADB.
2. Abre el juego **Solo Leveling Arise** y quédate en el lobby.
3. Ejecuta el bot:
```bash
python bot_humano.py
```

## Configuración
Edita `config.json` para ajustar las coordenadas (X, Y) según tu resolución de pantalla. Puedes obtener las coordenadas activando "Mostrar ubicación del puntero" en las Opciones de Desarrollador de tu Android.

---
**Nota:** El uso de bots viola los términos de servicio de Netmarble. Úsalo bajo tu propia responsabilidad.
