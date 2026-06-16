<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Poppins&weight=700&size=40&duration=3000&pause=1000&color=FF0000&center=true&vCenter=true&width=600&lines=Moodify" />
</p>

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?color=FFFFFF&size=18&center=true&vCenter=true&width=600&lines=AI-powered+movie+experience;Mood-based+recommendations;Multi-API+system;Smart+caching+engine;Now+powered+by+Django" />
</p>

## 🎞️ Una experiencia, no una aplicación

Moodify actúa como un director invisible que convierte tu estado emocional en una historia completa.

No eliges solo una película…  
>defines el tono de una experiencia.

A partir de tres decisiones:

- 😄 Cómo te sientes  
- 🌍 Dónde estás  
- ❤️ Con quién estás  

El sistema construye una narrativa que combina:

- 🎬 Cine  
- 🌦 Contexto real  
- 🎧 Música  
- 🍔 Sensaciones  

✨ Cada sesión es única  
✨ Cada resultado tiene intención  

>Moodify no muestra contenido… **dirige momentos**.

---

## 🎬 Cómo funciona (detrás de cámaras)

```text
Usuario → Input → Backend (Django) → APIs → Caché → Experiencia final
```

```text
🎭 El usuario define el tono
        ↓
🎬 El sistema interpreta
        ↓
🌐 Se conectan múltiples APIs
        ↓
⚙️ Se optimiza (caché)
        ↓
🍿 Se renderiza la experiencia
```

>Lo que parece simple… está cuidadosamente orquestado.

---

## 🎥 Motor de APIs

### 🎬 TMDB — La historia

* Tendencias
* Detalles de películas
* Trailers
* Recomendaciones por género

>El núcleo cinematográfico.



### 🌦 OpenWeather — El escenario

* Clima en tiempo real

>Da contexto a la experiencia.



### 🎧 Deezer — La emoción

* Música según mood
* Preview reproducible

>Hace que la experiencia cobre vida.



### 🍔 TheMealDB — El toque final

* Sugerencias de comida

>Completa la experiencia fuera de la pantalla.

---

## ⚙️ Rutas de APIs utilizadas

### 🎬 TMDB
Base: `https://api.themoviedb.org/3`

* `/trending/movie/week` → películas en tendencia (Explore)
* `/movie/{id}?language=es` → detalles de película (modal)
* `/movie/{id}/videos` → trailers de YouTube (modal)
* `/discover/movie?with_genres={genre}` → recomendaciones por mood (Vibes)

### 🌦 OpenWeather
Base: `https://api.openweathermap.org/data/2.5`

* `/weather?q={city}&units=metric&lang=es` → clima en tiempo real (Result)

### 🎧 Deezer
Base: `https://api.deezer.com`

* `/search?q={mood}` → música según estado emocional (Result)

### 🍔 TheMealDB
Base: `https://www.themealdb.com/api/json/v1/1`

* `/search.php?s={food}` → sugerencias de comida (Result)

---

## 🔗 Cómo se conectan

| Entrada   | Resultado                  |
| --------- | -------------------------- |
| Mood 🎭   | Película + Música + Comida |
| Ciudad 🌍 | Clima                      |

>Todo está diseñado para crear una experiencia coherente.<br>
>💡 Esta combinación permite transformar datos aislados en una experiencia completa basada en el contexto del usuario: el cine marca el tono, el clima da el escenario real, la música pone la emoción y la comida completa el plan de la noche.

---

## ⚡ Rendimiento inteligente (Caché)

Moodify usa el sistema de **caché integrado de Django** (`LocMemCache`) para guardar las peticiones repetidas y reducir las llamadas a las APIs externas.

* 🎬 Películas → caché 1 hora (`movie_{mood}`)
* 🌦 Clima → caché 30 minutos (`weather_{city}`)
* 🎧 Música → caché 1 hora (`music_{query}`)
* 🍔 Comida → caché 1 hora (`food_{query}`)

>Si pides lo mismo dos veces, la segunda respuesta sale de la caché y no se vuelve a llamar a la API. Reduce llamadas y mejora el rendimiento.

---

## 🖥️ Interfaz — Una narrativa visual

* `/` → Inicio
* `/explore/` → Descubrimiento
* `/vibes/` → Emoción
* `/generate/` → Genera la experiencia (POST del formulario)
* `/history/` → Historial de experiencias (guardado en base de datos)
* `/docs/` → Detrás de cámaras
* `/admin/` → Panel de administración (Django)

>No navegas… avanzas en una historia.<br>
>El usuario interactúa mediante selección de moods, exploración de contenido y reproducción de trailers en tiempo real.

---

## 🔌 Uso de APIs en la interfaz

Las APIs se integran directamente en la experiencia del usuario:

* 🎬 **Explore**

  * TMDB → muestra películas en tendencia
  * TMDB → carga detalles en modal
  * TMDB → reproduce trailers

* 🎧 **Vibes**

  * TMDB → genera películas según emoción
  * TMDB → permite ver detalles y trailers

* 🍿 **Result**

  * TMDB → película recomendada
  * OpenWeather → clima en tiempo real
  * Deezer → música con preview
  * MealDB → comida sugerida

>Cada parte de la interfaz refleja datos reales de APIs externas.

---

# 🎥 Experiencia Moodify

<p align="center">
  <b>Inspirado en plataformas de streaming y narrativa cinematográfica</b>
</p>

### 🏠 Home — El comienzo

<p align="center">
  <img src="https://github.com/user-attachments/assets/433bdee9-6440-42bc-879e-3d8d46f1cdca" width="800"/>
</p>

<p align="center">
  Aquí defines el tono de tu historia.
</p>

---

### 🎬 Explore — Descubrimiento interactivo

<p align="center">
  <img src="https://github.com/user-attachments/assets/10b623e3-8c1e-48b0-94d9-59548e011a4c" width="800"/>
</p>

<p align="center">
  Explora películas en tendencia con una experiencia visual tipo streaming.
</p>

#### 🎥 Interacciones disponibles

* Navegación por contenido en tiempo real
* Apertura de detalles en modal
* Descripción completa de películas
* ⭐ Valoraciones
* ▶️ Reproducción de trailers

>Explore no solo muestra… **te deja descubrir**.

---

### 🎧 Vibes — Recomendación emocional

<p align="center">
  <img src="https://github.com/user-attachments/assets/29007690-2439-4bb9-83b7-2e58ea421e33" width="800"/>
</p>

<p align="center">
  Selecciona tu mood y deja que el sistema reaccione.
</p>

#### 🎬 Interacciones disponibles

* Selección de estados emocionales (vibes)
* Generación automática de películas según el mood
* Visualización de resultados en grid dinámico
* Apertura de detalles en modal
* 📝 Visualización de descripción breve de la película

>Vibes no recomienda… **siente contigo**.

---

### 🍿 Result — El clímax

<p align="center">
  <img src="https://github.com/user-attachments/assets/7b17b126-9722-4562-9451-d6d3f9a710d2" width="800"/>
</p>

<p align="center">
  Todo converge en una experiencia única: cine, clima, música y comida.
</p>

---

### 📜 History — Tu historial
<p align="center">
  <img src="https://github.com/user-attachments/assets/4ae7b18d-5b26-4f7c-b8de-5a53efa52d77" width="800"/>
</p>

<p align="center">
  Cada noche que creas se guarda en la base de datos y puedes consultarla aquí.
</p>

---

### ⚙️ Docs — Detrás de cámaras

<p align="center">
  <img src="https://github.com/user-attachments/assets/ca5780c8-4fd5-4077-b687-f1e7bd3ab49f" width="800"/>
</p>

<p align="center">
  Donde la lógica se convierte en magia.
</p>

---

## 🔑 Configuración (API Keys)

Para que las películas y el clima funcionen, necesitas dos claves API gratuitas.

**1. Crea un archivo `.env`** en la raíz del proyecto (junto a `manage.py`).

**2. Pega tus claves dentro:**

```env
SECRET_KEY=una-clave-secreta-cualquiera
TMDB_API_KEY=tu_api_key_de_tmdb
OPENWEATHER_API_KEY=tu_api_key_de_openweather
```

| Clave | Dónde se obtiene | Para qué |
|-------|------------------|----------|
| `TMDB_API_KEY` | https://www.themoviedb.org/settings/api (API Key v3) | Películas y trailers |
| `OPENWEATHER_API_KEY` | https://home.openweathermap.org/api_keys | Clima |

>Deezer y TheMealDB **no necesitan clave**.<br>
>⚠️ Las claves API no se incluyen en el repositorio por seguridad (el archivo `.env` está en `.gitignore`).

---

## ▶️ Ejecución

```bash
# 1. Crear y activar el entorno virtual
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac / Linux

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Preparar la base de datos
python manage.py migrate

# 4. (Opcional) Crear usuario para el panel /admin
python manage.py createsuperuser

# 5. Arrancar el servidor
python manage.py runserver
```

Abrir en:

```
http://localhost:8000
```

---

## 🧠 Tecnologías

* Python
* Django
* Requests
* SQLite (base de datos)
* Caché LocMemCache (Django)
* APIs externas (TMDB · OpenWeather · Deezer · TheMealDB)

---

## 🎬 Conclusión

Moodify no es solo una aplicación técnica.

Es una experiencia que:

* interpreta emociones
* conecta servicios
* construye narrativa

>No se trata de datos…
>se trata de lo que sientes.

---

## 👩‍💻 Quién está detrás

<p align="center">
  <img src="https://github.com/user-attachments/assets/d549c019-35bb-4af8-8e61-8d6885c6cd9b" width="200">
</p>

**Oumniya — Developer & Designer**

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Poppins&weight=600&size=22&duration=3000&pause=1000&color=FF0000&center=true&vCenter=true&width=450&lines=Lights+off.+Mood+on.;Let+the+experience+begin." />
</p>
