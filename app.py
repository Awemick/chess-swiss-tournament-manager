from flask import Flask, render_template, redirect, request, url_for, session, flash
from collections import defaultdict
import random

app = Flask(__name__)
app.secret_key = 'supersecretkey'

# ---------- Tournament Logic ----------
class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.opponents = []

    def __repr__(self):
        return f"{self.name} ({self.score})"

class Tournament:
    def __init__(self):
        self.players = []
        self.rounds = []
        self.current_round = 0

    def add_player(self, name):
        if any(p.name == name for p in self.players):
            return False
        self.players.append(Player(name))
        return True

    def pair_players(self):
        self.current_round += 1
        sorted_players = sorted(self.players, key=lambda p: (-p.score, p.name))
        pairs = []
        used = set()
        leftover = []

        if len(sorted_players) % 2 != 0:
            # assign bye to the lowest non-bye player
            for p in reversed(sorted_players):
                if "BYE" not in p.opponents:
                    p.score += 1
                    p.opponents.append("BYE")
                    used.add(p.name)
                    pairs.append((p, None))
                    break

        for p in sorted_players:
            if p.name in used:
                continue
            for opp in sorted_players:
                if opp.name not in used and opp.name != p.name and opp.name not in p.opponents:
                    pairs.append((p, opp))
                    p.opponents.append(opp.name)
                    opp.opponents.append(p.name)
                    used.add(p.name)
                    used.add(opp.name)
                    break
            else:
                leftover.append(p)

        while len(leftover) >= 2:
            p1 = leftover.pop(0)
            p2 = leftover.pop(0)
            pairs.append((p1, p2))
            p1.opponents.append(p2.name)
            p2.opponents.append(p1.name)

        self.rounds.append({'round': self.current_round, 'pairings': pairs, 'results': []})
        return pairs

    def enter_results(self, results):
        current = self.rounds[-1]
        for match in results:
            p1 = next(p for p in self.players if p.name == match['p1'])
            p2_name = match.get('p2')
            result = match['result']
            p2 = next((p for p in self.players if p.name == p2_name), None) if p2_name else None

            if result == '1':
                p1.score += 1
            elif result == '-1' and p2:
                p2.score += 1
            else:
                p1.score += 0.5
                if p2:
                    p2.score += 0.5

            current['results'].append((p1.name, p2_name, result))

    def calculate_buchholz(self, player):
        return sum(next(p for p in self.players if p.name == opp).score
                   for opp in player.opponents if opp != "BYE")

    def get_standings(self):
        standings = [(p.name, p.score, self.calculate_buchholz(p)) for p in self.players]
        standings.sort(key=lambda x: (-x[1], -x[2], x[0]))
        return standings

# ---------- Create Global Tournament ----------
tournament = Tournament()

# 🔁 Global context processor: makes `tournament` available in all templates
@app.context_processor
def inject_tournament():
    return dict(tournament=tournament)

# ---------- Routes ----------
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name'].strip()
        if not name:
            flash("Player name cannot be empty.", "error")
        elif not tournament.add_player(name):
            flash("Player already exists!", "error")
        else:
            flash(f"Player {name} added.", "success")
        return redirect(url_for('index'))

    return render_template('index.html', players=tournament.players)

@app.route('/pairings', methods=['GET'])
def pairings():
    if len(tournament.players) < 2:
        flash("Need at least two players to create pairings.", "error")
        return redirect(url_for('index'))

    pairs = tournament.pair_players()
    return render_template('pairings.html', pairs=pairs)

@app.route('/submit_results', methods=['POST'])
def submit_results():
    results = []
    for key in request.form:
        if key.startswith("result_"):
            match_id = key.split("_")[1]
            p1 = request.form.get(f"p1_{match_id}")
            p2 = request.form.get(f"p2_{match_id}") or None
            result = request.form[key]
            if result not in ['1', '0', '-1']:
                flash("Invalid result entry.", "error")
                return redirect(url_for('pairings'))
            results.append({'p1': p1, 'p2': p2, 'result': result})
    tournament.enter_results(results)
    return redirect(url_for('standings'))

@app.route('/standings')
def standings():
    standings = tournament.get_standings()
    return render_template('standings.html', standings=standings)

# ---------- Run ----------
if __name__ == '__main__':
    app.run(debug=True)
