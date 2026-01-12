class TimeSeriesAnalyzer:
    """
    დროითი ანალიზი კვირების მიხედვით
    """

    def __init__(self, df):
        self.df = df

    def weekly_average_performance(self):
        """
        კვირის მიხედვით საშუალო შედეგი
        """
        return self.df.groupby("week")["performance_index"].mean()

    def learning_efficiency_growth(self):
        """
        სწავლების ეფექტურობის ზრდა დროის განმავლობაში
        """
        return self.df.groupby("week")["learning_efficiency"].mean()
