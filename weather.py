#!/usr/bin/env python3
"""
Script para obtener información del clima actual de una ciudad
utilizando la API de OpenWeatherMap.

Autor: [Tu nombre]
Fecha: [Fecha actual]
"""

import os
import requests
import sys
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

def obtener_clima(ciudad):
    """
    Obtiene la información del clima actual para una ciudad específica.
    
    Args:
        ciudad (str): Nombre de la ciudad
    
    Returns:
        dict: Información del clima o None si hay error
    """
    # Obtener la API key desde las variables de entorno
    api_key = os.getenv('OPENWEATHER_API_KEY')
    
    if not api_key:
        print("❌ Error: No se encontró la API key de OpenWeatherMap.")
        print("   Asegúrate de crear un archivo .env con OPENWEATHER_API_KEY=tu_api_key")
        return None
    
    # URL base de la API de OpenWeatherMap
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    # Parámetros de la petición
    params = {
        'q': ciudad,
        'appid': api_key,
        'units': 'metric',  # Para obtener temperatura en Celsius
        'lang': 'es'        # Para obtener descripción en español
    }
    
    try:
        # Realizar la petición HTTP
        print(f"🔍 Buscando información del clima para {ciudad}...")
        response = requests.get(base_url, params=params, timeout=10)
        
        # Verificar si la petición fue exitosa
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            print(f"❌ Error: No se encontró la ciudad '{ciudad}'.")
            return None
        else:
            print(f"❌ Error en la API: {response.status_code}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")
        return None
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return None

def mostrar_clima(datos_clima):
    """
    Muestra la información del clima de forma amigable en consola.
    
    Args:
        datos_clima (dict): Datos del clima obtenidos de la API
    """
    try:
        # Extraer información relevante
        ciudad = datos_clima['name']
        temperatura = datos_clima['main']['temp']
        descripcion = datos_clima['weather'][0]['description']
        humedad = datos_clima['main']['humidity']
        
        # Mostrar información formateada
        print(f"\n📍 {ciudad}")
        print(f"🌡️  Temperatura: {temperatura}°C")
        print(f"🌤️  Clima: {descripcion}")
        print(f"💧 Humedad: {humedad}%")
        
    except KeyError as e:
        print(f"❌ Error al procesar datos del clima: {e}")
    except Exception as e:
        print(f"❌ Error inesperado al mostrar datos: {e}")

def main():
    """
    Función principal del script.
    """
    print("🌤️  Consulta del Clima - OpenWeatherMap API")
    print("=" * 50)
    
    # Solicitar ciudad al usuario
    ciudad = input("Ingrese una ciudad: ").strip()
    
    if not ciudad:
        print("❌ Error: Debes ingresar el nombre de una ciudad.")
        return
    
    # Obtener información del clima
    datos_clima = obtener_clima(ciudad)
    
    if datos_clima:
        mostrar_clima(datos_clima)
    else:
        print("❌ No se pudo obtener la información del clima.")

if __name__ == "__main__":
    main() 