""" This module contains the Player custom class which has a
variables for player name, player span and player stats. It also contains the
method used for visualisation of a player’s stat using Matplotlib.pyplot"""
import matplotlib.pyplot as plt


class Player:
    """
    This is the player class. This class contain player variable like player positioning, player name, and player stat.
    player stats are represented as a dictionary

    Invariants:
    - player_positioning: this is the position of a player on the field (Batter, Baller, Fielder)
    - player_name: this is the name of the player name
    - player_statistics: this is the statistics of the player from the csv file

    """
    position: str
    name: str
    span: str
    stats: {str, str}

    def __init__(self, position: str, name: str, span: str, stats: list[str], stat_type: list[str]) -> None:
        self.position = position
        self.name = name
        self.span = span
        self.stats = self.load_stats(stats, stat_type)  # dictionary

    def load_stats(self, stats: list[str], stats_type: list[str]) -> {str, str}:
        """
        This function loads the stats of the players as dictionary elements. The keys are the statics types and the
        values are the statistical values of the player.
        >>> ex_stats = ['2', '0', 'not_a_number']
        >>> types = ['hs', 'sr', 'ave']
        >>> player = Player('batter', 'Virat', 'span', ex_stats, types)
        >>> expected_stats = {'hs': 2.0, 'sr': 0.1, 'ave': 0.1}  # Note: '0' becomes 1.0, and non-numeric becomes 1.0
        >>> result = player.load_stats(ex_stats, types)
        >>> {'hs': 2.0, 'sr': 0.1, 'ave': 0.1} == result
        True


        """
        stats_dict = {}
        for i in range(len(stats)):
            try:
                # Convert the stat to float
                stat_value = float(stats[i])

                # Check if the stat is zero; if so, assign it as 1 to avoid division by zero issues
                if stat_value == 0:
                    stats_dict[stats_type[i]] = 0.1
                else:
                    stats_dict[stats_type[i]] = stat_value
            except ValueError:
                # Assign a default value of 1 if the stat is not numeric
                stats_dict[stats_type[i]] = 0.1
        return stats_dict

    def __str__(self) -> str:
        """This is a visualization how player class would look like when printed
        >>> ex_stats = ['2', '0', 'not_a_number']
        >>> types = ['hs', 'sr', 'ave']
        >>> player = Player('batter', 'Virat', 'span', ex_stats, types)
        >>> expected_stats = {'hs': 2.0, 'sr': 0.1, 'ave': 0.1}  # Note: '0' becomes 1.0, and non-numeric becomes 1.0
        >>> result = player.load_stats(ex_stats, types)
        >>> print(player)
        batter, Virat, {'hs': 2.0, 'sr': 0.1, 'ave': 0.1}
        """
        return f"{self.position}, {self.name}, {self.stats}"

    def visualize_stats(self) -> None:
        """
        This function uses matplotlib library to visualize player statistics as a graphical data to be presented to the
        user at the end of each selection. This helps the player to take into account a single stat of a specific player
        to decide whether the chosen team is to his liking or not.
        """
        data = self.stats

        elements = {
            'Mat': 'No. of Matches',
            'Inns': 'Innings',
            'NO': 'Not Out',
            'HS': 'High Score',
            'Ave': 'Average',
            'BF': 'Balls Faced',
            'SR': 'Strike rate',
            'Mdns': 'Maidens',
            'Wkts': 'Wickets',
            'BBI': 'Best Bowlings per innings',
            'Econ': 'Player Economy',
            'Dis': 'Catch-Out',
            'St': 'Stumpings',
            'Ct': 'Catches without Wickets',
            'Ct Wk': 'Catches as a WicketKeeper',
            'Ct Fi': 'Catches on Field',
            'MD': 'Missed Dismissals',
            'D/I': 'Dismissals per Innings'
        }

        # Creating the bar chart and adding values on top of each bar
        _, ax = plt.subplots(figsize=(10, 6))
        bars = ax.bar(data.keys(), data.values(), color='skyblue')

        # Adding labels and title
        ax.set_xlabel('Statistics')
        ax.set_ylabel('Values')
        ax.set_title(f'Cricket Statistics of {self.name} {self.span} {self.position}')

        # Looping through each bar and adding a text label above
        for item in bars:
            height = item.get_height()
            ax.text(item.get_x() + item.get_width() / 2., 1.01 * height, f'{int(height)}', ha='center', va='bottom')

        plt.xticks(rotation=45)  # Rotating the x-axis labels for better readability
        plt.grid(axis='y', linestyle='--', alpha=0.7)  # Adding a grid for better precision reading

        # Add legend using text function
        legend_text = '\n'.join([f'{key}: {value}' for key, value in elements.items()])
        plt.text(1.02, 0.5, legend_text, transform=plt.gca().transAxes, fontsize=8, verticalalignment='top',
                 bbox={"facecolor": 'white', "alpha": 0.5})

        plt.tight_layout()  # Adjust layout to prevent clipping of legend
        plt.show()


# Example usage:
# obj.visualize_stats()  # Call this method to display the visualization


if __name__ == '__main__':
    import python_ta
    import doctest

    doctest.testmod(verbose=True)
    python_ta.check_all(config={
        'extra-imports': ['matplotlib.pyplot'],
        # the names (strs) of imported modules
        'allowed-io': [''],  # the names (strs) of functions that call print/open/input
        'max-line-length': 120,
        'disable': ['R0913']  # This shows the same error of too many variables. We need all those variable for good
        # representation of the data.
    })
