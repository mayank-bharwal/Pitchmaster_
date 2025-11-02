class Player:
    type: str
    name: str
    stats: {str, str}
    def __init__(self, type: str, name: str, span: str, stats: list[str],stat_type: list[str]) -> None:
        self.type = type
        self.name = name
        self.span = span
        self.stats = self.load_stats(stats, stat_type)

    def load_stats(self, stats: list[str], stats_type: list[str]) -> {str, str}:
        stats_dict = {}
        for i in range(len(stats)):
            try:
                # Convert the stat to float
                stat_value = float(stats[i])

                # Check if the stat is zero; if so, assign it as 1 to avoid division by zero issues
                if stat_value == 0:
                    stats_dict[stats_type[i]] = 1
                else:
                    stats_dict[stats_type[i]] = stat_value
            except ValueError:
                # Assign a default value of 1 if the stat is not numeric
                stats_dict[stats_type[i]] = 1
        return stats_dict
    def __str__(self) -> str:
        return f"{self.type}, {self.name}, {self.stats}"
