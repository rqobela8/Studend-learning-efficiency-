from abc import ABC, abstractmethod
import pandas as pd


class BaseVisualizer(ABC):
    """
    აბსტრაქტული კლასი მონაცემების ვიზუალიზაციისთვის
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df

    @abstractmethod
    def show(self):
        pass

    @abstractmethod
    def study_hours_vs_performance(self):
        pass
    @abstractmethod
    def stress_vs_fatigue(self):
        pass
