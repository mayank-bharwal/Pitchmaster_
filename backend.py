from __future__ import annotations
from typing import Any, Optional
import csv
from tree import Tree
from player import Player
from random import random
import numpy as np
import random
import matplotlib.pyplot as plt

def load_player(player_data: str, store: list) -> None: # convert player.py data to list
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

players = []

thresholds = []

temp = []

tree = Tree('', [])

consistencies = {'Batter': [], 'Fielding': [], 'Baller': []}
skills = {'Batter': [], 'Fielding': [], 'Baller': []}

def Start(bowler: str, batter: str, fielder: str):
    """
    This function load all the csv files and runs the load_player function on them the idea is to begin our program by calling
    this function.
    """
    load_player(batter, players)
    load_player(bowler, players)
    load_player(fielder, players)

def evaluate_player(player_data: list, data_store: list) -> list: # list of player.py objects

    """
    This function retrieves all the statical data needed to run computational analysis on a player. The
    computational analysis calculates the skill score and consistency store so that we can easily compare players
    based on their statistics. the code utilizes a weighted algorithm to do so. The return is a list that contains
    player skill score, player consistency, player type, and player object itself which can be used to define a
    sequence to be appended in our tree
    """

    for player in players:
        if player.type == 'Batter':
            average_batting = 0.4262 * float(player.stats['Ave'])
            innings_batting = 0.2566 * float(player.stats['Inns'])
            SR_batting = 0.1510 * float(player.stats['SR'])
            centuries = 0.0787 * float(player.stats['100'])
            fifties = 0.0556 * float(player.stats['50'])
            zeros = 0.0328 * float(player.stats['0'])
            Player_skill = average_batting + innings_batting + SR_batting + centuries + fifties - zeros
            Player_consistency = ((float(player.stats['100']) + float(player.stats['50'])) / zeros) * (average_batting / SR_batting)
            player_branch = [0, Player_skill, Player_consistency, player]

        elif player.type == 'Fielding':
            Ct = 0.2 * float(player.stats['Ct'])  # Total Catches
            St = 0.2 * float(player.stats['St']) # Stumpings
            Ct_Wk = 0.2 * float(player.stats['Ct Wk'])  # Catches as Wicketkeeper
            Ct_Fi = 0.2 * float(player.stats['Ct Fi'])  # Catches as Fielder
            DI = 0.5  * float(player.stats['D/I'])
            Inns = 0.04 * float(player.stats['Inns'])
            Player_skill = Ct + St + Ct_Wk + Ct_Fi + DI
            Player_consistency = (Ct_Wk + Ct_Fi) / Inns
            player_branch = [1, Player_skill, Player_consistency, player]

        elif player.type == 'Baller':# change this
            overs =  0.4174 * float(player.stats['Overs'])# Replace with actual number of overs bowled
            innings_bowling = 0.2634 * float(player.stats['Inns']) # Replace with actual number of innings bowled
            SR_bowling = 0.1602 * float(player.stats['SR'])  # Replace with actual Strike Rate in bowling
            average_bowling = 0.0975 * float(player.stats['Ave'])  # Replace with actual bowling average
            Wickets = 0.0615 * float(player.stats['Wkts'])  # Replace with actual number of Five-wicket hauls
            Player_skill = overs + innings_bowling + SR_bowling + average_bowling + Wickets
            Player_consistency = (Wickets / (innings_bowling * 6)) * (average_bowling / SR_bowling)
            player_branch = [2, Player_skill, Player_consistency, player]
        consistencies[player.type].append(Player_consistency)
        skills[player.type].append(Player_skill)
        data_store.append(player_branch)

    # def calculate_category(list)

def standard_deviation(data_lst: list) -> int: # calculates standard deviation
    """

    """
    total = sum(data_lst)
    avg = total / len(data_lst)
    deviation = 0
    for i in range(0, len(data_lst)):
        deviation = deviation + (data_lst[i] - avg) ** 2
    return ((deviation) / len(data_lst))  ** (1/2)

# Example usage
def threshold_categories(data_dict: dict(str,list)):# this function assigns thresholds we need to use for each type of player.py
    """
    This function takes a dictionary and appends threshold data to the thresholds list. The data is appended in such a format
    that in future it becomes easy to find specific player thresholds based on player types and attaches them to their respective
    values. This makes use of cal_threshold function to calculate thresholds and appends an tupple of two elements to the list
    thresholds.
    """
    thresholds_list = []
    for key, value in data_dict.items():
        threshold = cal_threshold(value)
        thresholds_list.append(threshold)
    thresholds.append(thresholds_list)

def cal_threshold(data_lst, low_percentile=20, high_percentile=80): # based on percentile sets a high and low thresholds
    """
    The cal_thresholds function is used to calculate the thresholds for specific player data aggregated together based on percentile
    provided. For efficiency of the code the thresholds have be set to 20 and 80 percentile of the data. The function takes in
    a list of numerical data of same types and outputs the threshold as a tupple with two elements: lower threshold bound, upper threshold
    bound.
    """
    # Convert data list to NumPy array for efficient computation
    data_arr = np.array(data_lst)

    # Calculate low and high thresholds based on percentiles
    low_threshold = np.percentile(data_arr, low_percentile)
    high_threshold = np.percentile(data_arr, high_percentile)
    # original plan was to use z-score and sample variance however the idea changed as this gives the person more freedom
    # to choose the threshold he wants originally set to 20 and 80 as this works best for any data gives a better result.
    return low_threshold, high_threshold

# def assign_values(list):# thsi function assigns values to the player.py statistics based on whether is is excellent mid or bad
# , 0 , 1 , 2 respectively so that it can be used to add a sequence to the decision tree.py
def value_based_on_threshold(thresholds, player_eval: list):
    """
    This function takes in player data as a list and convert player skill and consistency into 0,1,2 based on the thresholds
    of the given data. The use of this function is to convert the player data into a sequence so that it can be appended in
    the decision tree.
    """
    skill = thresholds[0]
    consistency = thresholds[1]
    player_skill = player_eval[1]
    player_consistency = player_eval[2]
    type = player_eval[0]
    if player_skill < skill[type][0]:
        player_eval[1] = 0
    elif player_skill > skill[type][1]:
        player_eval[1] = 2
    else:
        player_eval[1] = 1
    if player_consistency < consistency[type][0]:
        player_eval[2] = 0
    elif player_consistency > consistency[type][1]:
        player_eval[2] = 2
    else:
        player_eval[2] = 1
    return player_eval

Start("Bowling_data.csv", "Batter_data.csv", "Fielding_data.csv")
evaluate_player(players, temp)
threshold_categories(skills)
threshold_categories(consistencies)

for data in temp:
    tree.insert_path(value_based_on_threshold(thresholds, data))


def convert_stat(stat: str) -> int:
    """
    This function converts the input of the user to a readable data for our code which can be used to find the player.
    """

    if stat == 'high':
        return 2
    elif stat == 'medium':
        return 1
    elif stat == 'low':
        return 0

def find_players(player_type: int, player_skill: int, player_consistency: int, player_no: int) -> list:
    """
    This function uses the tree traversal method to find players using preferences selected by the player it takes
    player typ and no of player for a category of player. This function can be to form a team of eleven as it output n 
    number of players of a specific category that fit the user criteria 
    """
    players_selected = tree.traverse_path([player_type, player_skill, player_consistency])
    random_elements = random.sample(players_selected, player_no)
    return random_elements

def make_team(player_skill: list, player_consistency: list, player_no: list) -> list:
    """
    This function combines the use of find players and convert stat and provides a list of eleven player that have been 
    selected according to the user preference entered in the custom tkinter window. The team is selected randomly each time 
    so that the player has more options to choose from.
    """
    if sum(player_no) == 11:
        batsmen = find_players(0, convert_stat(player_skill[0]), convert_stat(player_consistency[0]), player_no[0])
        fielder = find_players(1, convert_stat(player_skill[1]), convert_stat(player_consistency[1]), player_no[1])
        bowler = find_players(2, convert_stat(player_skill[2]), convert_stat(player_consistency[2]), player_no[2])
        team = batsmen + bowler + fielder # list of player objects
        return team

def visualize_stats(player: Player):
    
    """ 
    This function uses mat.plotlib library to visualize player statistics as a graphical data to be present to the user
    at the end of each selection. This helps the player to take in account a single stat of a specific player to decide 
    whether the chosen team is of his liking or not.
    """
    data = player.stats

    # Creating the bar chart and adding values on top of each bar
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(data.keys(), data.values(), color='skyblue')

    # Adding labels and title
    ax.set_xlabel('Statistics')
    ax.set_ylabel('Values')
    ax.set_title(f'Cricket Statistics of {player.name}')

    # Looping through each bar and adding a text label above
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2., 1.01*height,
                '%d' % int(height), ha='center', va='bottom')

    plt.xticks(rotation=45)  # Rotating the x-axis labels for better readability
    plt.grid(axis='y', linestyle='--', alpha=0.7)  # Adding a grid for better precision reading
    plt.show()
