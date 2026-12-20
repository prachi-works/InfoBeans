class Player:
    total_players = 0
    all_players = []

    def __init__(self, name, role, runs_scored):
        self.name = name
        self.role = role
        self.runs_scored = runs_scored
        Player.total_players += 1
        Player.all_players.append(self)

    def update_runs(self, runs):
        if runs < 0:
            raise ValueError("Runs cannot be negative")
        self.runs_scored += runs

    def display_statistics(self):
        print(self.name, "|", self.role, "| Runs:", self.runs_scored)

    @classmethod
    def highest_scorer(cls):
        if not cls.all_players:
            return None
        highest = cls.all_players[0]
        for player in cls.all_players:
            if player.runs_scored > highest.runs_scored:
                highest = player
        return highest


if __name__ == "__main__":
    p1 = Player("Virat", "Batsman", 80)
    p2 = Player("Jadeja", "All-rounder", 45)
    p3 = Player("Bumrah", "Bowler", 10)
    p2.update_runs(30)
    for player in Player.all_players:
        player.display_statistics()
    top_player = Player.highest_scorer()
    print("Highest scorer:", top_player.name, top_player.runs_scored)
    print("Total players:", Player.total_players)
