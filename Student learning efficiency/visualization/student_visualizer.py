import matplotlib.pyplot as plt
import pandas as pd


class StudentVisualizer:
    """
    პასუხისმგებელია სტუდენტების სასწავლო მონაცემების
    ვიზუალურ ანალიზზე სხვადასხვა დიაგრამების გამოყენებით.
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def study_hours_vs_performance(self):
        """სწავლის საათები VS საერთო შედეგი"""
        plt.figure()
        plt.scatter(self.df["study_hours"], self.df["performance_index"])
        plt.xlabel("სწავლის საათები")
        plt.ylabel("საერთო შედეგი")
        plt.title("სწავლის საათები და აკადემიური შედეგი")
        plt.show()

    def stress_vs_fatigue(self):
        """სტრესი VS დაღლილობა"""
        plt.figure()
        plt.scatter(self.df["stress_level"], self.df["fatigue_index"])
        plt.xlabel("სტრესის დონე")
        plt.ylabel("დაღლილობის ინდექსი")
        plt.title("სტრესი და დაღლილობა")
        plt.show()

    def sleep_vs_performance(self):
        """ძილი VS შედეგი"""
        plt.figure()
        plt.scatter(self.df["sleep_hours"], self.df["performance_index"])
        plt.xlabel("ძილის საათები")
        plt.ylabel("საერთო შედეგი")
        plt.title("ძილის გავლენა აკადემიურ შედეგზე")
        plt.show()

    def average_performance_by_week(self):
        """საშუალო შედეგი კვირების მიხედვით"""
        weekly_avg = self.df.groupby("week")["performance_index"].mean()

        plt.figure()
        weekly_avg.plot()
        plt.xlabel("კვირა")
        plt.ylabel("საშუალო შედეგი")
        plt.title("აკადემიური შედეგის ცვლილება სემესტრის განმავლობაში")
        plt.show()

    def learning_efficiency_trend(self):
        """სწავლების ეფექტურობის ზრდა დროის განმავლობაში"""
        efficiency = self.df.groupby("week")["learning_efficiency"].mean()

        plt.figure()
        efficiency.plot()
        plt.xlabel("კვირა")
        plt.ylabel("სწავლების ეფექტურობა")
        plt.title("სწავლების ეფექტურობის ტრაექტორია")
        plt.show()

    def fatigue_distribution(self):
        """დაღლილობის განაწილება"""
        plt.figure()
        plt.hist(self.df["fatigue_index"], bins=20)
        plt.xlabel("დაღლილობის ინდექსი")
        plt.ylabel("სტუდენტების რაოდენობა")
        plt.title("დაღლილობის ინდექსის განაწილება")
        plt.show()

    def risk_vs_performance(self):
        """რისკის მქონე და არარისკის მქონე სტუდენტების შედარება"""
        risk_group = self.df.groupby("dropout_risk")["performance_index"].mean()

        plt.figure()
        risk_group.plot(kind="bar")
        plt.xlabel("Dropout Risk")
        plt.ylabel("საშუალო შედეგი")
        plt.title("რისკის გავლენა აკადემიურ შედეგზე")
        plt.show()

    def show_all(self):
        """ყველა ვიზუალიზაციის ჩვენება"""
        self.study_hours_vs_performance()
        self.stress_vs_fatigue()
        self.sleep_vs_performance()
        self.average_performance_by_week()
        self.learning_efficiency_trend()
        self.fatigue_distribution()
        self.risk_vs_performance()
