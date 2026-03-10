from flask import Flask, render_template, session, request, jsonify, redirect, url_for
from flask_session import Session
import json
import random
import os
from datetime import datetime

app = Flask(__name__)
app.config.from_object('config.Config')

# Initialize session
sess = Session()
sess.init_app(app)
# Load language data
def load_languages():
    with open('data/languages.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def load_words():
    with open('data/words.json', 'r', encoding='utf-8') as f:
        return json.load(f)

LANGUAGES = load_languages()
WORDS = load_words()

# Initialize session data
@app.before_request
def initialize_session():
    if 'user_progress' not in session:
        session['user_progress'] = {
            'total_games': 0,
            'correct_answers': 0,
            'learning_streak': 0,
            'words_learned': 0,
            'languages': {},
            'last_played': None,
            'game_history': []
        }
    
    if 'current_game' not in session:
        session['current_game'] = None

# Routes
@app.route('/')
def index():
    return render_template('index.html', languages=LANGUAGES)

@app.route('/language/<lang_code>')
def select_language(lang_code):
    if lang_code in LANGUAGES:
        session['current_language'] = lang_code
        return jsonify({
            'success': True,
            'language': LANGUAGES[lang_code]
        })
    return jsonify({'success': False, 'error': 'Language not found'}), 404

@app.route('/game/<game_name>')
def play_game(game_name):
    if 'current_language' not in session:
        return redirect(url_for('index'))
    
    lang_code = session['current_language']
    language = LANGUAGES.get(lang_code, {})
    
    return render_template(f'games/{game_name}.html', 
                         language=language,
                         language_code=lang_code,
                         game_name=game_name)

@app.route('/api/hangman/start', methods=['POST'])
def start_hangman():
    data = request.json
    lang_code = data.get('language', session.get('current_language', 'spanish'))
    
    # Get words for the selected language
    words = WORDS.get(lang_code, WORDS['spanish'])
    word_data = random.choice(words)
    
    game_state = {
        'word': word_data['word'],
        'meaning': word_data.get('meaning', ''),
        'pronunciation': word_data.get('pronunciation', ''),
        'guessed_letters': [],
        'incorrect_guesses': 0,
        'max_incorrect': 6,
        'status': 'active'
    }
    
    session['current_game'] = {
        'type': 'hangman',
        'state': game_state
    }
    
    return jsonify({
        'success': True,
        'game_state': {
            'display': get_display_word(game_state),
            'incorrect_guesses': game_state['incorrect_guesses'],
            'max_incorrect': game_state['max_incorrect'],
            'guessed_letters': game_state['guessed_letters'],
            'meaning': game_state['meaning'],
            'pronunciation': game_state['pronunciation']
        }
    })

@app.route('/api/hangman/guess', methods=['POST'])
def hangman_guess():
    data = request.json
    letter = data.get('letter', '').lower()
    
    if not session.get('current_game') or session['current_game']['type'] != 'hangman':
        return jsonify({'success': False, 'error': 'No active game'}), 400
    
    game_state = session['current_game']['state']
    
    if letter in game_state['guessed_letters']:
        return jsonify({
            'success': False,
            'error': 'Letter already guessed',
            'game_state': get_hangman_state(game_state)
        })
    
    game_state['guessed_letters'].append(letter)
    
    if letter in game_state['word']:
        message = '¡Correcto!'
    else:
        game_state['incorrect_guesses'] += 1
        message = 'Incorrecto'
    
    # Check game status
    if '_' not in get_display_word(game_state):
        game_state['status'] = 'won'
        update_progress('hangman', True)
    elif game_state['incorrect_guesses'] >= game_state['max_incorrect']:
        game_state['status'] = 'lost'
        update_progress('hangman', False)
    
    session['current_game']['state'] = game_state
    
    return jsonify({
        'success': True,
        'message': message,
        'game_state': get_hangman_state(game_state)
    })

@app.route('/api/hangman/new', methods=['POST'])
def new_hangman():
    return start_hangman()

@app.route('/progress')
def view_progress():
    return render_template('progress.html', 
                         progress=session['user_progress'],
                         languages=LANGUAGES)

@app.route('/api/progress/update', methods=['POST'])
def api_update_progress():
    data = request.json
    game_type = data.get('game_type')
    won = data.get('won', False)
    
    update_progress(game_type, won)
    
    return jsonify({
        'success': True,
        'progress': session['user_progress']
    })

@app.route('/api/progress/reset', methods=['POST'])
def reset_progress():
    session['user_progress'] = {
        'total_games': 0,
        'correct_answers': 0,
        'learning_streak': 0,
        'words_learned': 0,
        'languages': {},
        'last_played': None,
        'game_history': []
    }
    return jsonify({'success': True})

# Helper functions
def get_display_word(game_state):
    word = game_state['word']
    guessed = game_state['guessed_letters']
    return ' '.join([c if c in guessed else '_' for c in word])

def get_hangman_state(game_state):
    return {
        'display': get_display_word(game_state),
        'incorrect_guesses': game_state['incorrect_guesses'],
        'max_incorrect': game_state['max_incorrect'],
        'guessed_letters': game_state['guessed_letters'],
        'status': game_state['status'],
        'meaning': game_state['meaning'],
        'pronunciation': game_state['pronunciation'],
        'word': game_state['word'] if game_state['status'] != 'active' else None
    }

def update_progress(game_type, won):
    progress = session['user_progress']
    lang_code = session.get('current_language', 'spanish')
    
    # Update general stats
    progress['total_games'] += 1
    
    if won:
        progress['correct_answers'] += 1
        progress['words_learned'] += 1
    
    # Update language-specific progress
    if lang_code not in progress['languages']:
        progress['languages'][lang_code] = {
            'games_played': 0,
            'words_learned': 0,
            'score': 0
        }
    
    progress['languages'][lang_code]['games_played'] += 1
    if won:
        progress['languages'][lang_code]['words_learned'] += 1
        progress['languages'][lang_code]['score'] += 10
    
    # Update learning streak
    today = datetime.now().date().isoformat()
    if progress['last_played'] != today:
        progress['learning_streak'] += 1
        progress['last_played'] = today
    
    # Add to game history
    progress['game_history'].append({
        'date': today,
        'game_type': game_type,
        'language': lang_code,
        'won': won
    })
    
    # Keep only last 50 games
    if len(progress['game_history']) > 50:
        progress['game_history'] = progress['game_history'][-50:]
    
    session['user_progress'] = progress
@app.route('/flashcards')
def flashcards():
    if 'current_language' not in session:
        return redirect(url_for('index'))
    
    lang_code = session['current_language']
    language = LANGUAGES.get(lang_code, {})
    
    # Load exercises
    with open('data/exercises.json', 'r', encoding='utf-8') as f:
        exercises = json.load(f)
    
    return render_template('flashcards.html', 
                         language=language,
                         language_code=lang_code,
                         exercises=exercises)
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
