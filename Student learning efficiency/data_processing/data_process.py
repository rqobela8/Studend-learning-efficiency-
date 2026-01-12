from abc import ABC, abstractmethod
import pandas as pd

class BaseDataProcessor(ABC):
    """
    აბსტრაქტული კლასი მონაცემების დამუშავებისთვის
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df

    @abstractmethod
    def clean(self) -> pd.DataFrame:
        """მონაცემების გაწმენდა"""
        pass

    @abstractmethod
    def engineer_features(self) -> pd.DataFrame:
        """ახალი მახასიათებლების შექმნა"""
        pass

    @abstractmethod
    def get_processed_data(self) -> pd.DataFrame:
        """დამუშავებული მონაცემების დაბრუნება"""
        pass



class StudentDataProcessor(BaseDataProcessor):
    """
    სტუდენტების სასწავლო მონაცემების დამუშავება
    """

    def clean(self) -> pd.DataFrame:
        # წაშალე არასრული ჩანაწერები
        self.df.dropna(inplace=True)

        # ზღვრული მნიშვნელობების კონტროლი
        self.df = self.df[
            (self.df["study_hours"].between(0, 10)) &
            (self.df["sleep_hours"].between(4, 9)) &
            (self.df["stress_level"].between(0, 10))
        ]

        return self.df

    def engineer_features(self) -> pd.DataFrame:
        # დაღლილობის ინდექსის გამოთვლა
        self.df["fatigue_index"] = (
            self.df["stress_level"] * 0.6 +
            (9 - self.df["sleep_hours"]) * 0.4
        )

        # საერთო შესრულების ინდექსი
        self.df["performance_index"] = (
            self.df["quiz_score"] * 0.6 +
            self.df["assignment_score"] * 0.4
        )

        return self.df

    def get_processed_data(self) -> pd.DataFrame:
        self.clean()
        self.engineer_features()
        return self.df