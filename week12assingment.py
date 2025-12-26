data="""Ronaldo,AlNassr,12,4
Messi,InterMiami,10,8
Suarez,InterMiami,8,5
Neymar,AlHilal,10,20
Bad,Data,Entry,Here
Benzema,AlIttihad,15,5
Modric,RealMadrid,2,10"""

with open("soccer_stats.txt", "w") as file:
    file.write(data)

def process_league_stats(filename):
    team_contribution={}
    mvp=[]
    with open("soccer_stats.txt", "r") as file:
        for line in file:
            my_list=line.split(",")
            try:
                team=my_list[1]
                goals=float(my_list[2])
                assists=float(my_list[3])
                contribution=goals+assists
                team_contribution[team]=team_contribution.get(team, 0)+contribution
                if contribution>15:
                    mvp.append((my_list[0], contribution))
            except (ValueError, IndexError):
                continue
    return team_contribution, mvp
def generate_season_summary(team_totals, mvp_list):
    with open("season_summary.txt", "w") as f:
        f.write("TEAM PERFORMANCE (Total Contributions)\n")
        f.write("--------------------------------------\n")
        for team, total in team_totals.items():
            f.write(f"{team}: {total}\n")
        f.write("\nMVP CANDIDATES (> 15 contribs)\n")
        f.write("--------------------------------------\n")
        for player, points in mvp_list:
            f.write(f"{player}: {points}\n")
team_totals, mvp_list = process_league_stats("soccer_stats.txt")
generate_season_summary(team_totals, mvp_list)
        