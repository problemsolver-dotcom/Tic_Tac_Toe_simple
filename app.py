from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/check', methods=['POST'])
def check():
    data = request.json
    board = data['board']
    player = data['player']

    winner, win_combo = check_winner(board)
    is_draw = all(cell != '' for cell in board)

    return jsonify({
        'winner': winner,
        'is_draw': is_draw,
        'winCombo': win_combo if winner else []
    })


@app.route('/ai-move', methods=['POST'])
def ai_move():
    data = request.json
    board = data['board']
    index = find_best_move(board, 'O')  # AI is always O
    return jsonify({'index': index})


# --------- Game Logic ----------

def check_winner(board):
    win_combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]

    for combo in win_combos:
        a, b, c = combo
        if board[a] == board[b] == board[c] and board[a] != '':
            return board[a], combo

    return None, []


def find_best_move(board, ai_player):
    opponent = 'X'
    best_score = float('-inf')
    best_move = -1

    for i in range(9):
        if board[i] == '':
            board[i] = ai_player
            score = minimax(board, 0, False, ai_player, opponent)
            board[i] = ''
            if score > best_score:
                best_score = score
                best_move = i

    return best_move


def minimax(board, depth, is_maximizing, ai_player, opponent):
    winner, _ = check_winner(board)
    if winner == ai_player:
        return 10 - depth
    elif winner == opponent:
        return depth - 10
    elif all(cell != '' for cell in board):
        return 0

    if is_maximizing:
        best_score = float('-inf')
        for i in range(9):
            if board[i] == '':
                board[i] = ai_player
                score = minimax(board, depth + 1, False, ai_player, opponent)
                board[i] = ''
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = float('inf')
        for i in range(9):
            if board[i] == '':
                board[i] = opponent
                score = minimax(board, depth + 1, True, ai_player, opponent)
                board[i] = ''
                best_score = min(best_score, score)
        return best_score


# --------- Run App ----------

if __name__ == '__main__':
    app.run(debug=True)
