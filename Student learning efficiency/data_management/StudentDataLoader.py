from pathlib import Path
import pandas as pd
from abc import ABC, abstractmethod

class BaseDataLoader(ABC):
    """
    აბსტრაქტული კლასი მონაცემების ჩასატვირთად
    """

    @abstractmethod
    def load(self):
        """
        ჩატვირთავს მონაცემებს და აბრუნებს pandas DataFrame-ს
        """
        pass


class CsvDataLoader(BaseDataLoader):
    """
    ტვირთავს ბაზას Pandas Dataframe -ში , CSV დან
    """
    def __init__(self) -> None:
        self.path = (
                Path(__file__).resolve()
                .parent.parent
                / "Data"
                / "student_learning_trajectory.csv"
        )
        self.dataframe = None

    def load(self):
        """
       ჩამოტვირთავს csv ბაზას , თუ გზა(ბაზამდე) არ არსებობს გაისვრის შესაბამის შეცდომას
        """
        try:
            if not self.path.exists():
                raise FileNotFoundError(f"File not found: {self.path}")
            self.dataframe = pd.read_csv(self.path)
            print(f"CSV loaded successfully: {self.path.name}")
        except Exception as e:
            print(f"Error loading CSV: {e}")

    def get_dataframe(self):
        """
        აბრუნებს მზა მონაცემთა ბაზას რომელიც არის pandas dataframe
        """
        return self.dataframe


