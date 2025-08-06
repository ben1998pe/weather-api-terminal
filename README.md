# 🌤️ Weather API Terminal

Script en Python para obtener información del clima actual de cualquier ciudad utilizando la API de OpenWeatherMap.

## 📋 Características

- ✅ Consulta el clima actual de cualquier ciudad
- ✅ Muestra temperatura en Celsius
- ✅ Descripción del clima en español
- ✅ Información de humedad
- ✅ Manejo de errores (ciudad no encontrada, errores de red)
- ✅ API key segura usando variables de entorno
- ✅ Interfaz amigable con emojis

## 🚀 Instalación

1. **Clona o descarga este proyecto**

2. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configura tu API key:**
   - Ve a [OpenWeatherMap](https://openweathermap.org/api) y regístrate
   - Obtén tu API key gratuita
   - Crea un archivo `.env` en la raíz del proyecto con:
     ```
     OPENWEATHER_API_KEY=tu_api_key_aqui
     ```

## 📖 Uso

Ejecuta el script:
```bash
python weather.py
```

### Ejemplo de uso:
```
🌤️  Consulta del Clima - OpenWeatherMap API
==================================================
Ingrese una ciudad: Lima

📍 Lima
🌡️  Temperatura: 23.4°C
🌤️  Clima: cielo claro
💧 Humedad: 60%
```

## 🔧 Dependencias

- `requests`: Para realizar peticiones HTTP a la API
- `python-dotenv`: Para cargar variables de entorno desde archivo .env

## 📝 Notas

- La API key gratuita de OpenWeatherMap tiene un límite de 1000 peticiones por día
- El script maneja automáticamente errores de red y ciudades no encontradas
- La temperatura se muestra en grados Celsius
- Las descripciones del clima se obtienen en español

## 🐛 Solución de problemas

**Error: "No se encontró la API key"**
- Asegúrate de crear el archivo `.env` con tu API key
- Verifica que el archivo esté en la misma carpeta que `weather.py`

**Error: "No se encontró la ciudad"**
- Verifica el nombre de la ciudad
- Intenta con el nombre en inglés si no funciona en español

**Error de conexión**
- Verifica tu conexión a internet
- La API de OpenWeatherMap puede estar temporalmente no disponible 