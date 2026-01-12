from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


class PerformanceRegressor:
    """
    PerformanceRegressor კლასის დანიშნულებაა სტუდენტების
    ქცევითი და ცხოვრებისეული მახასიათებლების საფუძველზე
    მათი აკადემიური შედეგის (performance_index) პროგნოზირება.

    კლასი იყენებს Linear Regression მოდელს, რომელიც სწავლობს
    როგორ მოქმედებს ისეთი ფაქტორები, როგორიცაა:
    - სწავლის საათები (study_hours)
    - ძილის ხანგრძლივობა (sleep_hours)
    - სტრესის დონე (stress_level)
    - დასწრების მაჩვენებელი (attendance_rate)

    მიღებული მოდელი საშუალებას იძლევა შეფასდეს,
    როგორ მოქმედებს ეს ფაქტორები სტუდენტის საერთო შედეგზე.
    """

    def __init__(self, df):
        """

        :params:
            df (pandas.DataFrame):
        Attributes:
            self.df (pandas.DataFrame):
                გამოყენებული მონაცემთა ბაზა.

            self.model (LinearRegression):
                scikit-learn  მოდელი,
                რომელიც გამოიყენება პროგნოზირებისთვის.
        """
        self.df = df
        self.model = LinearRegression()

    def train(self):
        """
        ასწავლის ხაზოვან რეგრესიის მოდელს და აფასებს მის სიზუსტეს.

        Returns:
            float:
                მოდელის შეფასების ქულა (R² score),
                რომელიც აჩვენებს, რა პროცენტით ხსნის მოდელი
                performance_index-ის ცვალებადობას.

                მნიშვნელობა ახლოს 1-თან ნიშნავს,
                რომ მოდელი კარგად მუშაობს.
        """


        X = self.df[
            ["study_hours", "sleep_hours", "stress_level", "attendance_rate"]
        ]

        # დამოკიდებული ცვლადი (Target)
        y = self.df["performance_index"]

        # მონაცემების დაყოფა სასწავლო და სატესტო ნაწილებად
        x_train, x_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        # მოდელის სწავლა
        self.model.fit(x_train, y_train)

        # მოდელის შეფასება სატესტო მონაცემებზე
        score = self.model.score(x_test, y_test)

        return score
