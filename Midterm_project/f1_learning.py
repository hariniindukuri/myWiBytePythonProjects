
import csv

print("Welcome to F1 Learning Academy")
print("We are going to do some analysis on Formula 1 Grand Prix winners to help you learn your f1 facts :).")
print("Please see the file analysis.dat for the results")


def readcsvdata(tournament_name):

    filename = tournament_name + '.csv'

    with open(filename, mode='r') as file:
        csvFile = csv.DictReader(file)
        tournament_data = list(csvFile)

    return tournament_data


def initialize():

    filename = 'analysis.dat'

    with open(filename, mode='w') as file:
        file.write('Analysis Results\n')
        file.write('🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️\n\n')


def print_line(report_line):

    filename = 'analysis.dat'

    with open(filename, mode='a') as file:
        file.write(report_line)


def print_table(table):

    filename = 'analysis.dat'

    with open(filename, mode='a') as file:

        if len(table) == 0:
            file.write("No data available.\n\n")
            return

        all_keys = list(table[0].keys())

        keys_line = ''

        for key in all_keys:
            keys_line = keys_line + key + (20 - len(key))*' '

        file.write(keys_line + '\n')

        for data in table:

            values_line = ''

            for values in data.values():
                values_line = values_line + str(values) + (20 - len(str(values)))*' '

            file.write(values_line + '\n')


def print_set(winner_set):

    filename = 'analysis.dat'

    with open(filename, mode='a') as file:

        for winner in winner_set:
            file.write(winner + ' , ')

        file.write('\n\n')


def analyze(tname, tdata):

    winners_list = []

    for winner in tdata:
        winners_list.append(winner['Champion'])

    winners_set = set(winners_list)

    print_line("\nReporting for " + tname + ":\n")
    print_line('\n')

    print_line("Total wins: " + str(len(winners_list)) + "\n")
    print_line("Unique winners: " + str(len(winners_set)) + "\n\n")

    winners_info_list = []

    for player in winners_set:

        player_info = {}

        selected = [chosen for chosen in tdata if chosen['Champion'] == player]

        player_info['Name'] = player
        player_info['Country'] = selected[0]['Country']
        player_info['Wins'] = len(selected)

        player_info['Years won'] = []

        for kk in selected:
            player_info['Years won'].append(kk['Year'])

        winners_info_list.append(player_info)

    print_table(winners_info_list)

    print_line('\n\n')

    mto_winners_set = set()

    for player in winners_set:
        mto_winners_set.add(player)

    for player in winners_set:

        selected = [chosen for chosen in winners_info_list if chosen['Name'] == player]

        if selected[0]['Wins'] == 1:
            mto_winners_set.remove(player)

    return winners_set, mto_winners_set


def comparative_analysis(winner_set1, winner_set2):

    winner_eitheror = winner_set1 | winner_set2
    winners_both = winner_set1 & winner_set2

    winner_only1 = winner_set1 - winner_set2
    winner_only2 = winner_set2 - winner_set1

    winners_onlyone_notboth = winner_set1 ^ winner_set2

    print_line("\nTWO-WAY COMPARATIVE ANALYSIS\n")
    print_line("-------------------------------------------\n")

    print_line("Winners who have won either Grand Prix: " + str(len(winner_eitheror)) + "\n")
    print_set(winner_eitheror)

    print_line("Winners who have won both Grand Prix: " + str(len(winners_both)) + "\n")
    print_set(winners_both)

    print_line("Winners who have won only the first Grand Prix: " + str(len(winner_only1)) + "\n")
    print_set(winner_only1)

    print_line("Winners who have won only the second Grand Prix: " + str(len(winner_only2)) + "\n")
    print_set(winner_only2)

    print_line("Winners who have won only one of the Grand Prix: " + str(len(winners_onlyone_notboth)) + "\n")
    print_set(winners_onlyone_notboth)



def comparative_analysis_3(monaco, british, italian):

    winners_all_three = monaco & british & italian

    only_monaco = monaco - (british | italian)
    only_british = british - (monaco | italian)
    only_italian = italian - (monaco | british)

    both_monaco_british = (monaco & british) - italian
    both_british_italian = (british & italian) - monaco
    both_italian_monaco = (italian & monaco) - british

    print_line("\nTHREE-WAY COMPARATIVE ANALYSIS\n")
    print_line("-------------------------------------------\n")

    print_line("Winners who have won ALL THREE Grand Prix: " + str(len(winners_all_three)) + "\n")
    print_set(winners_all_three)

    print_line("Winners who have won ONLY Monaco GP: " + str(len(only_monaco)) + "\n")
    print_set(only_monaco)

    print_line("Winners who have won ONLY British GP: " + str(len(only_british)) + "\n")
    print_set(only_british)

    print_line("Winners who have won ONLY Italian GP: " + str(len(only_italian)) + "\n")
    print_set(only_italian)

    print_line("Winners who have won BOTH Monaco and British GP: " + str(len(both_monaco_british)) + "\n")
    print_set(both_monaco_british)

    print_line("Winners who have won BOTH British and Italian GP: " + str(len(both_british_italian)) + "\n")
    print_set(both_british_italian)

    print_line("Winners who have won BOTH Italian and Monaco GP: " + str(len(both_italian_monaco)) + "\n")
    print_set(both_italian_monaco)



def analyze_teams(all_data):
    team_wins = {}
    for race in all_data:
        team = race['Team']
        if team in team_wins:
            team_wins[team] = team_wins[team] + 1

        else:
            team_wins[team] = 1

    team_info_list = []

    for team in team_wins:

        team_info = {}

        team_info['Team'] = team
        team_info['Total Wins'] = team_wins[team]

        team_info_list.append(team_info)
    
    team_info_list.sort(key=lambda x: x['Total Wins'], reverse=True)

    print_line("\n\nTEAM ANALYSIS\n")
    print_line("-------------------------------------------\n")

    print_line("Total number of winning teams: " + str(len(team_wins)) + "\n\n")

    print_table(team_info_list)




# Creating a function to analyze and display all wins of the team as number of wins under each principal.
def team_wins_under_all_principals(all_data):
    #team_wins_by_principal is going to contain a key of each team name with their values as a nested dictionary of each principal and the wins under them.
    team_wins_by_principal = {}
    for race in all_data:
        team = race['Team']
        principal = race['Team Principal']
        #Check if the team is in the dictionary, or else, add it as a key with an empty dictionary as its value.
        if team not in team_wins_by_principal:
            team_wins_by_principal[team] = {}         

        if principal not in team_wins_by_principal[team]:
            team_wins_by_principal[team][principal] = 1
        else:
            team_wins_by_principal[team][principal] = team_wins_by_principal[team][principal] + 1 
    return team_wins_by_principal


       
def analyze_team_principals(all_data):

    principal_wins = {}

    for race in all_data:

        principal = race['Team Principal']

        if principal in principal_wins:
            principal_wins[principal] = principal_wins[principal] + 1

        else:
            principal_wins[principal] = 1

    principal_info_list = []

    for principal in principal_wins:

        principal_info = {}

        principal_info['Team Principal'] = principal
        principal_info['Total Wins'] = principal_wins[principal]

        principal_info_list.append(principal_info)

    
    principal_info_list.sort(key=lambda x: x['Total Wins'], reverse=True)

    print_line("\n\nTEAM PRINCIPAL ANALYSIS\n")
    print_line("-------------------------------------------\n")

    print_line("Total number of Team Principals: " + str(len(principal_wins)) + "\n\n")

    print_table(principal_info_list)



initialize()


monacoGP_data = readcsvdata('MonacoGP')
britishGP_data = readcsvdata('BritishGP')

monacoGP_winners, monacoGP_mto_winners = analyze('Monaco GP', monacoGP_data)

britishGP_winners, britishGP_mto_winners = analyze('British GP', britishGP_data)

comparative_analysis(monacoGP_winners, britishGP_winners)

all_data = monacoGP_data + britishGP_data

choice = input("\nWould you like to include the Italian Grand Prix? (Yes/No): ")

choice = choice.strip().lower()


if choice == 'yes' or choice == 'y':

    print("\nIncluding Italian Grand Prix analysis...")

    italianGP_data = readcsvdata('ItalianGP')

    italianGP_winners, italianGP_mto_winners = analyze('Italian GP', italianGP_data)

    # THREE-WAY ANALYSIS

    comparative_analysis_3(
        monacoGP_winners,
        britishGP_winners,
        italianGP_winners
    )

    # ADD ITALIAN DATA TO THE COMPLETE DATASET

    all_data = all_data + italianGP_data

    print("\nThree-way analysis completed!")


else:

    print("\nItalian Grand Prix analysis skipped.")


choice2 = input("\nWould you like further analysis on Teams and Team Principals? (Yes/No): ")

choice2 = choice2.strip().lower()


if choice2 == 'yes' or choice2 == 'y':

    print("\nPerforming Team and Team Principal analysis...")

    analyze_teams(all_data)

    analyze_team_principals(all_data)

    print("\nTeam and Team Principal analysis completed!")

else:

    print("\nTeam and Team Principal analysis skipped.")

choice3 = input("\nWould you like to see the number of wins for each team under each principal? (Yes/No): ")

if choice3 == 'yes' or choice3 == 'y':

    print("\nPerforming analysis of team wins under each principal...")

    team_principal_wins = team_wins_under_all_principals(all_data)

    print_line("\n\nTEAM WINS UNDER EACH PRINCIPAL ANALYSIS\n")
    print_line("-------------------------------------------\n")

    for team, principals in team_principal_wins.items():
        print_line(f"Team: {team}\n")
        for principal, wins in principals.items():
            print_line(f"  Principal: {principal}, Wins: {wins}\n")
        print_line("\n")

    print("\nTeam wins under each principal analysis completed!")
else:
    
    print("\nTeam wins under each principal analysis skipped.")


print("\nAll analysis completed!")
print("Please check analysis.dat for the results.")
print("Thank you for using F1 Learning Academy. We hope you enjoyed learning your F1 facts!")
