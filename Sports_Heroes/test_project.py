import csv

print("Welcome to the Sports Heroes project")
print('We are going to do some analysis on Monaco Grand Prix and British Grand Prix winners.\n')
print('Please see the file analysis.dat for the results')

def readcsvdata(tournament_name):
    filename = tournament_name + '.csv'

    with open(filename, mode='r') as file:
        csvFile = csv.DictReader(file)
        tournament_data = list(csvFile)

    return tournament_data

def initialize():
    filename = 'analysis.dat'

    with open(filename, mode='w') as file:
        file.write('Analysis Results \n')
        file.write('🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️🏎️ \n\n')


def print_line(report_line):
    filename = 'analysis.dat'

    with open(filename, mode='a') as file:
        file.write(report_line)

def print_table(table):
    filename = 'analysis.dat'
    
    with open(filename, mode='a') as file:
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
    print_line('-------------------------------------------\n')
    print_line("Total winners: " + str(len(winners_list)) + "\n")
    print_line("Unique winners: " + str(len(winners_set)) + "\n\n")

    winners_info_list = []

    for player in winners_set:
        player_info = {}
        #All the times the player has won
        selected = [chosen for chosen in tdata if chosen['Champion'] == player]

        # Update the player_info dictionary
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

        if selected[0]['Wins'] ==1:
            mto_winners_set.remove(player)

    return winners_set, mto_winners_set

def comparative_analysis(winner_set1, winner_set2):
    winner_eitheror = winner_set1 | winner_set2
    winners_both = winner_set1 & winner_set2
    winner_only1 = winner_set1 - winner_set2
    winner_only2 = winner_set2 - winner_set1
    winners_onlyone_notboth = winner_set1 ^ winner_set2

    print_line("Winners who have won either one of the Grand Prix: " + str(len(winner_eitheror)) + "\n")
    print_line("These are: \n")
    print_set(winner_eitheror)

    print_line("Winners who have won both Grand Prix: " + str(len(winners_both)) + "\n")
    print_line("These are: \n")
    print_set(winners_both)

    print_line("Winners who have won only Monaco GP: " + str(len(winner_only1)) + "\n")
    print_line("These are: \n")
    print_set(winner_only1)

    print_line("Winners who have won only British GP: " + str(len(winner_only2)) + "\n")
    print_line("These are: \n")
    print_set(winner_only2)

    print_line("Winners who have won only one of the Grand Prix, not both: " + str(len(winners_onlyone_notboth)) + "\n")
    print_line("These are: \n")
    print_set(winners_onlyone_notboth)

initialize()

monacoGP_data = readcsvdata('MonacoGP')
britishGP_data = readcsvdata('BritishGP')

monacoGP_winners, monacoGP_mto_winners = analyze('MonacoGP', monacoGP_data)
britishGP_winners, britishGP_mto_winners = analyze('BritishGP', britishGP_data)

comparative_analysis(monacoGP_winners, britishGP_winners)


