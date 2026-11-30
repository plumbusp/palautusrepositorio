What
Refactors viikko 5/tennis. Extracts a Player class (name, points, won_point(), score()). TennisGame now holds player_1 and player_2 instead of m_score1 and m_score2. Score-name constants (love, fifteen, thirty, forty) replace some magic numbers in get_score().

API change
TennisGame.won_point(player_name) is removed. Callers now use game.player_1.won_point() and game.player_2.won_point(). index.py and the play_game test helper are updated accordingly. No test assertions changed.

Dependencies
TennisGame uses Player. index.py uses TennisGame.

Why
Separate per-player state from game scoring logic and improve readability.

Testing
Ran pytest after each step; all tests pass.

Other
uv.lock changed (explain why).