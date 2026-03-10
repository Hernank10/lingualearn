# 🌍 LinguaLearn - Aprende Idiomas Jugando

![LinguaLearn Banner](https://img.shields.io/badge/LinguaLearn-Flask-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.12-green?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-2.3.3-red?style=for-the-badge)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=for-the-badge)

## 📝 Descripción

**LinguaLearn** es una aplicación web educativa desarrollada con Flask que permite aprender idiomas a través de juegos interactivos. La aplicación incluye 6 juegos diferentes y más de 100 flashcards para practicar vocabulario y gramática en 11 idiomas diferentes.

![Vista previa](https://via.placeholder.com/800x400/4361ee/ffffff?text=LinguaLearn+Preview)

## ✨ Características Principales

### 🎮 6 Juegos Interactivos
| Juego | Descripción |
|-------|-------------|
| **Ahorcado** | Adivina palabras letra por letra |
| **Sopa de Letras** | Encuentra palabras ocultas |
| **Dominó de Palabras** | Conecta palabras relacionadas |
| **Bingo de Palabras** | Marca palabras en tu cartón |
| **Cadena de Palabras** | Forma cadenas de palabras |
| **Memoria de Palabras** | Encuentra pares de palabras |

### 🃏 Flashcards Studio
- 📚 **100 ejercicios** interactivos
- 🎯 Vocabulario y gramática esencial
- 📊 Seguimiento de progreso personalizado
- 🔄 4 modos de estudio diferentes
- 🏷️ Filtros por categoría y dificultad

### 🌐 11 Idiomas Soportados
| | | |
|---|---|---|
| 🇪🇸 Español | 🇬🇧 Inglés | 🇨🇳 Chino |
| 🇯🇵 Japonés | 🇷🇺 Ruso | 🇮🇱 Hebreo |
| 🇸🇦 Árabe | 🇮🇳 Hindi | 🇰🇷 Coreano |
| 🇮🇩 Indonesio | 🇵🇭 Filipino | |

## 🚀 Tecnologías Utilizadas
ackend: Flask 2.3.3 (Python)
Frontend: Bootstrap 5, jQuery, Font Awesome
Almacenamiento: Session-based, LocalStorage
Estilos: CSS3 personalizado, Diseño responsive

text

## 📦 Instalación Rápida

```bash
# 1. Clona el repositorio
git clone https://github.com/Hernank10/lingualearn.git
cd lingualearn

# 2. Crea y activa entorno virtual
python -m venv venv
source venv/bin/activate  # En Linux/Mac
# venv\Scripts\activate   # En Windows

# 3. Instala dependencias
pip install -r requirements.txt

# 4. Ejecuta la aplicación
python app.py

# 5. Abre tu navegador en http://localhost:5000
🎯 Cómo Usar
Selecciona un idioma de la lista principal

Elige un juego de los 6 disponibles

¡Comienza a aprender mientras te diviertes!

Revisa tu progreso en la sección de estadísticas

Practica con flashcards para reforzar el aprendizaje

📁 Estructura del Proyecto
text
lingualearn/
├── app.py                 # Aplicación principal Flask
├── config.py              # Configuración
├── requirements.txt       # Dependencias
├── data/
│   ├── languages.json     # 11 idiomas disponibles
│   ├── words.json         # Palabras para juegos
│   └── exercises.json     # 100 flashcards
├── static/
│   ├── css/
│   │   └── style.css      # Estilos personalizados
│   └── js/
│       └── main.js        # JavaScript principal
└── templates/
    ├── base.html          # Template base
    ├── index.html         # Página principal
    ├── progress.html      # Progreso del usuario
    ├── flashcards.html    # Flashcards Studio
    └── games/             # 6 plantillas de juegos
        ├── hangman.html
        ├── wordsearch.html
        ├── domino.html
        ├── bingo.html
        ├── wordchain.html
        └── memory.html
📊 Capturas de Pantalla
<div align="center"> <img src="https://via.placeholder.com/400x250/4361ee/ffffff?text=Menú+Principal" width="400"/> <img src="https://via.placeholder.com/400x250/3f37c9/ffffff?text=Juego+de+Ahorcado" width="400"/> <br/> <img src="https://via.placeholder.com/400x250/4895ef/ffffff?text=Flashcards+Studio" width="400"/> <img src="https://via.placeholder.com/400x250/4361ee/ffffff?text=Progreso" width="400"/> </div>
🤝 Cómo Contribuir
Haz un Fork del proyecto

Crea tu rama de características (git checkout -b feature/AmazingFeature)

Haz commit de tus cambios (git commit -m 'Add some AmazingFeature')

Haz Push a la rama (git push origin feature/AmazingFeature)

Abre un Pull Request

📄 Licencia
Distribuido bajo la Licencia MIT. Ver LICENSE para más información.

📧 Contacto
Hernank10 - @Hernank10

Link del proyecto: https://github.com/Hernank10/lingualearn

🙏 Agradecimientos
Flask

Bootstrap

Font Awesome

jQuery
