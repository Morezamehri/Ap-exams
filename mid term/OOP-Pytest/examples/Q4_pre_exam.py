teams = [
    ["Lions", 10, 2 , 3],
    ["Tigers", 8, 5, 2],
    ["Bears", 6, 7, 2],
    ["Wolves", 4, 8, 3],
    ["Sharks", 3, 9, 3],
    ["Eagles", 2, 10, 3],
    ["Hawks", 1, 11, 3],
    ["Falcons", 0, 12, 3]
]
def cal_point(team):
    return team[1] * 3 + team[2] * 1

for team in teams:
    team.append(cal_point(team))

sorted_teams = sorted(teams, key=lambda x: (x[4], x[1]) , reverse=True)

for team in sorted_teams:
    print(f"{team[0]} - {team[4]} points (W:{team[1]}, D:{team[2]}, L:{team[3]})")