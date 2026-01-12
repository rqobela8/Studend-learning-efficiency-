import pandas as pd


class EDAAnalyzer:
    """
    ატარებს საწყის ანალიზს და ქმნის დამატებით ნიშნებს (features)
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def correlation_matrix(self):
        """
        აბრუნებს კორელაციის მატრიცას
        """
        return self.df[[
            "study_hours",
            "sleep_hours",
            "stress_level",
            "fatigue_index",
            "performance_index"
        ]].corr()

    def add_high_stress_flag(self):
        """
        ამატებს მაღალი სტრესის ინდიკატორს
        """
        self.df["high_stress"] = self.df["stress_level"] > 7
        return self.df
