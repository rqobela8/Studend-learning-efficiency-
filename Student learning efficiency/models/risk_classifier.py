class DropoutRiskClassifier:
    """
    განსაზღვრავს რისკის მქონე სტუდენტებს
    :param
    df: pd.DataFrame
    """

    def __init__(self, df):
        self.df = df

    def generate_dropout_risk(self):
        """
        ქმნის dropout_risk სვეტს
        """
        self.df["dropout_risk"] = (
            (self.df["stress_level"] > 7) &
            (self.df["attendance_rate"] < 0.6) &
            (self.df["performance_index"] < 50)
        )
        return self.df
