import sqlite3
import pandas as pd


class StudentDatabaseManager:
    """
    მართავს SQLite მონაცემთა ბაზასთან დაკავშირებულ ოპერაციებს სტუდენტების
    სწავლის შედეგების მონაცემებისთვის.

    Attributes:
        db_path(str): SQLite მონაცემთა ბაზის ფაილის სახელი ან გზა.
        connection (sqlite3.Connection): აქტიური კავშირი მონაცემთა ბაზასთან.
    """

    def __init__(self, db_path="../Data/students_performance.db"):
        """
        ინიციალიზაციას უკეთებს მონაცემთა ბაზის მენეჯერს და აკავშირებს
        SQLite მონაცემთა ბაზასთან.

        Args:
            db_path (str): SQLite მონაცემთა ბაზის ფაილის სახელი/გზა.
        """
        self.db_path = db_path
        self.connection = None
        self.connect()

    def connect(self):
        """
        ქმნის კავშირს SQLite მონაცემთა ბაზასთან.
        """
        try:
            self.connection = sqlite3.connect(self.db_path)
            print(f"[INFO] დაკავშირებულია მონაცემთა ბაზასთან: {self.db_path}")
        except sqlite3.Error as e:
            print(f"[ERROR] ვერ მოხერხდა კავშირი მონაცემთა ბაზასთან: {e}")

    def insert_dataframe(self, df: pd.DataFrame, table_name = "Students Performance"):
        """
        ჩასვავს pandas DataFrame-ს SQLite ცხრილში.
        ცხრილი ავტომატურად შეიქმნება DataFrame-ის სვეტების მიხედვით.

        Args:
            df (pd.DataFrame): DataFrame, რომელიც უნდა ჩასვათ.
            table_name (str): SQLite ცხრილის სახელი.

        """
        try:
            df.to_sql(table_name, self.connection, if_exists="fail", index=False)
            print(f"[INFO] DataFrame წარმატებით ჩაიწერა ცხრილში '{table_name}'!")
        except Exception as e:
            print(f"[ERROR] DataFrame-ის ჩასმა ვერ მოხერხდა: {e}")


    def query_data(self, query) -> pd.DataFrame:
        """
        ახორციელებს SQL იმ მონაცემებს რომელიც query ემთხვევა და აბრუნებს შედეგს pandas DataFrame-ში.

        Args:
            query (str): SQL შეკითხვის სტრიქონი.

        Returns:
            pd.DataFrame: შეკითხვის შედეგები.
        """
        try:
            result = pd.read_sql(query, self.connection)
            return result
        except Exception as e:
            print(f"[ERROR] მონაცემების ამოღება ვერ შესრულდა: {e}")
            return pd.DataFrame()

    def close_connection(self):
        """
        დახურავს მონაცემთა ბაზასთან კავშირს.
        """
        try:
            if self.connection:
                self.connection.close()
                print(f"[INFO] კავშირი მონაცემთა ბაზასთან '{self.db_name}' დახურულია.")
        except sqlite3.Error as e:
            print(f"[ERROR] კავშირის დახურვა ვერ მოხერხდა: {e}")

    def get_table_name(self):
        return "Students Performance"


