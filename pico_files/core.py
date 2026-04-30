class Player:
    def __init__(self,team):
        self.health_max = 3
        self.ammo_max = 9
        self.health = self.health_max
        self.ammo = self.ammo_max
        self.team = team
        self.shot_count = 0
        self.got_hit = False
    
    def team_code(self):
        team1_code = 0x0C
        team2_code = 0x18
        if self.team == 1:
            return team1_code
        elif self.team == 2:
            return team2_code
        
class Game:
    def __init__(self):
        self.start = False
        self.start_time = 0
        self.game_over_reported = False
        self.duration_ms = 0