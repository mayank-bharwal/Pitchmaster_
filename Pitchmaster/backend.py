"""This is the back end of our program and is responsible for creating and traversing
the decision tree and the vast majority of out computations."""

from __future__ import annotations
import csv
import random
import numpy as np
from tree import Tree
from player import Player


def load_player(player_data: str, store: list) -> None:
    """
    This function is used to load a players statistics from the csv file as a player class imported from the load_player
    module. The class define the player with the type, name, span, respectively.
    """
    with open(player_data) as csv_file:
        reader = csv.reader(csv_file)
        stat_list = next(reader)  # make the header row to use for making stat types
        for row in reader:
            player = Player(row[0], row[1], row[2], row[3:], stat_list[3:])
            store.append(player)


def start(bowler: str, batter: str, fielder: str, entry: list) -> None:
    """
    This function load all the csv files and runs the load_player function on them the idea is to begin our program by
    calling this function.
    """
    load_player(batter, entry)
    load_player(bowler, entry)
    load_player(fielder, entry)


def evaluate_player(player_data: list, data_store: list, all_cons: dict, all_skills: dict) -> None:
    """
    This function retrieves all the statical data needed to run computational analysis on a player. The
    computational analysis calculates the skill score and consistency store so that we can easily compare players
    based on their statistics. the code utilizes a weighted algorithm to do so. The return is a list that contains
    player skill score, player consistency, player type, and player object itself which can be used to define a
    sequence to be appended in our tree
    """

    for player in player_data:

        player_consistency = 0
        player_skill = 0
        player_branch = []

        if player.position == 'Batter':
            average = 0.4262 * float(player.stats['Ave'])  # Batting average
            innings_batting = 0.2566 * float(player.stats['Inns'])
            sr = 0.1510 * float(player.stats['SR'])  # Batting strike-rate
            centuries = 0.0787 * float(player.stats['100'])
            fifties = 0.0556 * float(player.stats['50'])
            zeros = 0.0328 * float(player.stats['0'])
            player_skill = average + innings_batting + sr + centuries + fifties - zeros
            player_consistency = ((float(player.stats['100']) + float(player.stats['50'])) / zeros) * (average / sr)
            player_branch = [0, player_skill, player_consistency, player]

        elif player.position == 'Fielding':
            ct = 0.2 * float(player.stats['Ct'])  # Total Catches
            st = 0.2 * float(player.stats['St'])  # Stumping
            ct_wk = 0.2 * float(player.stats['Ct Wk'])  # Catches as Wicketkeeper
            ct_fi = 0.2 * float(player.stats['Ct Fi'])  # Catches as Fielder
            di = 0.5 * float(player.stats['D/I'])
            inns = 0.04 * float(player.stats['Inns'])
            player_skill = ct + st + ct_wk + ct_fi + di
            player_consistency = (ct_wk + ct_fi) / inns
            player_branch = [1, player_skill, player_consistency, player]

        elif player.position == 'Baller':  # change this
            overs = 0.4174 * float(player.stats['Overs'])  # Replace with actual number of overs bowled
            innings_bowling = 0.2634 * float(player.stats['Inns'])  # Replace with actual number of innings bowled
            sr_bowling = 0.1602 * float(player.stats['SR'])  # Replace with actual Strike Rate in bowling
            average_bowling = 0.0975 * float(player.stats['Ave'])  # Replace with actual bowling average
            wickets = 0.0615 * float(player.stats['Wkts'])  # Replace with actual number of Five-wicket hauls
            player_skill = overs + innings_bowling + sr_bowling + average_bowling + wickets
            player_consistency = (wickets / (innings_bowling * 6)) * (average_bowling / sr_bowling)
            player_branch = [2, player_skill, player_consistency, player]

        all_cons[player.position].append(player_consistency)
        all_skills[player.position].append(player_skill)
        data_store.append(player_branch)


def threshold_categories(data_dict: dict[str, list], thresholds: list) -> None:
    """
    This function takes a dictionary and appends threshold data to the thresholds list. The data is appended in such a
    format that in future it becomes easy to find specific player thresholds based on player types and attaches them to
    their respective values. This makes use of cal_threshold function to calculate thresholds and appends a tuple of
    two elements to the list thresholds.
    """
    thresholds_list = []
    for key in data_dict:
        threshold = cal_threshold(data_dict[key])
        thresholds_list.append(threshold)
    thresholds.append(thresholds_list)


def cal_threshold(data_lst: list, low_percentile: int = 40, high_percentile: int = 80) -> tuple:
    """
    The cal_thresholds function is used to calculate the thresholds for specific player data aggregated together based
    on percentile provided. For efficiency of the code the thresholds have be set to 20 and 80 percentile of the data.
    The function takes in a list of numerical data of same types and outputs the threshold as a tuple with two
    elements: lower threshold bound, upper threshold
    bound.
    """
    # Convert data list to NumPy array for efficient computation
    data_arr = np.array(data_lst)

    # Calculate low and high thresholds based on percentiles
    low_threshold = np.percentile(data_arr, low_percentile)
    high_threshold = np.percentile(data_arr, high_percentile)
    return low_threshold, high_threshold


# def assign_values(list):# this function assigns values to the player.py statistics based on whether is excellent
# mid or bad
# , 0 , 1 , 2 respectively so that it can be used to add a sequence to the decision tree.py
def value_based_on_threshold(thresholds: list, player_eval: list) -> list:
    """
    This function takes in player data as a list and convert player skill and consistency into 0,1,2 based on the
    thresholds of the given data. The use of this function is to convert the player data into a sequence so that it can
    be appended in the decision tree.
    """
    skill = thresholds[0]
    consistency = thresholds[1]
    player_skill = player_eval[1]
    player_consistency = player_eval[2]
    player_type = player_eval[0]
    if player_skill < skill[player_type][0]:
        player_eval[1] = 0
    elif player_skill > skill[player_type][1]:
        player_eval[1] = 2
    else:
        player_eval[1] = 1
    if player_consistency < consistency[player_type][0]:
        player_eval[2] = 0
    elif player_consistency > consistency[player_type][1]:
        player_eval[2] = 2
    else:
        player_eval[2] = 1
    return player_eval


def convert_stat(stat: str) -> int:
    """
    This function converts the input of the user to a readable data for our code which can be used to find the player.
    """

    if stat == 'high':
        return 2
    elif stat == 'medium':
        return 1
    else:
        return 0


def find_players(player_type: int, player_skill: int, player_consistency: int, player_no: int, tree: Tree) -> list:
    """
    This function uses the tree traversal method to find players using preferences selected by the player it takes
    player typ and no of player for a category of player. This function can be to form a team of eleven as it output n
    number of players of a specific category that fit the user criteria
    """
    players_selected = tree.traverse_path([player_type, player_skill, player_consistency])
    random_elements = random.sample(players_selected, player_no)
    return random_elements


def make_team(player_skill: list, player_cons: list, player_no: list) -> list:
    """
    This function combines the use of find players and convert stat and provides a list of eleven player that have been
    selected according to the user preference entered in the custom tkinter window. The team is selected randomly each
    time so that the player has more options to choose from.
    make_team(['high', 'medium', 'high'], ['medium', 'high', 'medium'], [4, 2, 5] )
    This should return a team of 11 players as selected writing a doctest is difficult because the team generated is
    always random.
    """
    tree = load_pitch()
    batsmen = find_players(0, convert_stat(player_skill[0]), convert_stat(player_cons[0]), player_no[0], tree)
    fielder = find_players(1, convert_stat(player_skill[1]), convert_stat(player_cons[1]), player_no[1], tree)
    bowler = find_players(2, convert_stat(player_skill[2]), convert_stat(player_cons[2]), player_no[2], tree)
    team = batsmen + bowler + fielder  # list of player objects
    return team


def load_pitch() -> Tree:
    """This function loads the tree loads all the csv files and builds and environment where we mutate variables in
    other function to create our decision tree."""

    players = []

    all_thresholds = []

    temp = []

    tree = Tree('', [])

    consistencies = {'Batter': [], 'Fielding': [], 'Baller': []}

    skills = {'Batter': [], 'Fielding': [], 'Baller': []}

    start("Bowling_data.csv", "Batter_data.csv", "Fielding_data.csv", players)
    evaluate_player(players, temp, consistencies, skills)
    threshold_categories(skills, all_thresholds)
    threshold_categories(consistencies, all_thresholds)

    for data in temp:
        tree.insert_path(value_based_on_threshold(all_thresholds, data))

    return tree


if __name__ == '__main__':
    import python_ta
    import doctest

    doctest.testmod(verbose=True)

    python_ta.check_all(config={
        'extra-imports': ['tree', 'player', 'matplotlib.pyplot', 'random', 'numpy', 'csv'],
        # the names (strs) of imported modules
        'allowed-io': ['load_player', 'Start', 'evaluate_player', 'threshold_category', 'call_thresholds',
                       'value_based_on_threshold', 'convert_stat', 'find_players', 'make_teams', 'visualize_stats',
                       'load_pitch'],  # the names (strs) of functions that call print/open/input
        'max-line-length': 120,
        'disable': ['R0914']  # we disabled this error because we like the way how one function that is evaluate_player
                              # was handling all player types in just one function
    })
