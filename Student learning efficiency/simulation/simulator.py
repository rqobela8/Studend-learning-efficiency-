class Simulator:
    """
    ქცევითი ცვლილებების სიმულაცია
    """

    def __init__(self, df):
        self.df = df.copy() #რადგან სიმულაციაა ვაკეთებთ კოპირებას

    def increase_sleep(self, hours=1):
        self.df["sleep_hours"] += hours
        self.df["fatigue_index"] *= 0.9
        return self.df

    def increase_study(self, hours=1):
        self.df["study_hours"] += hours
        self.df["performance_index"] += hours * 3
        return self.df
