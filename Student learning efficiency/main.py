"""
სტუდენტების სასწავლო მონაცემების ანალიზის მთავარი ფაილი

ამ ფაილში ხდება:
1. მონაცემების ჩატვირთვა
2. საწყისი ანალიზი და დამუშავება
3. რისკის მქონე სტუდენტების იდენტიფიცირება
4. რეგრესიული მოდელის სწავლა და შეფასება
5. ვიზუალიზაციების ჩვენება
"""
from pathlib import Path

from data_management.StudentDataLoader import CsvDataLoader
from data_management.StudentDatabaseManager import StudentDatabaseManager
from analysis.eda_analysis import EDAAnalyzer
from analysis.time_series_analyzer import TimeSeriesAnalyzer
from models.regression_model import PerformanceRegressor
from models.risk_classifier import DropoutRiskClassifier
from visualization.student_visualizer import StudentVisualizer


def main():
    print("\n========== სტუდენტების მონაცემთა ანალიზის პროექტი ==========\n")

    # 1️⃣ მონაცემების ჩატვირთვა
    print("1.მონაცემების ჩატვირთვა...")
    loader = CsvDataLoader()
    loader.load()
    df = loader.get_dataframe()


    if df is None or df.empty:
        print("[შეცდომა] მონაცემთა ბაზა ვერ ჩაიტვირთა.")
        return

    print(f"[ინფორმაცია] მონაცემები ჩაიტვირთა წარმატებით. ჩანაწერები: {len(df)}\n")

    # 2️⃣ საწყისი ანალიზი (EDA)
    print("2.საწყისი ანალიზი და ნიშნების შექმნა...")
    eda = EDAAnalyzer(df)

    print("[ინფორმაცია] კორელაციის მატრიცა:")
    print(eda.correlation_matrix(), "\n")

    df = eda.add_high_stress_flag()

    # 3️⃣ რისკის მქონე სტუდენტების განსაზღვრა
    print("3.რისკის მქონე სტუდენტების იდენტიფიცირება...")
    df = DropoutRiskClassifier(df).generate_dropout_risk()

    print(f"[ინფორმაცია] რისკის მქონე სტუდენტები: {df['dropout_risk'].sum()}\n")

    # 4️⃣ მონაცემების შენახვა SQLite ბაზაში
    print("4. მონაცემების შენახვა SQLite ბაზაში...")
    db_manager = StudentDatabaseManager()
    try:
        db_manager.insert_dataframe(df)
    except Exception:
        print("[ინფორმაცია] ცხრილი უკვე არსებობს, ჩასმა გამოტოვებულია.\n")

    # 5️⃣ რეგრესიული მოდელის სწავლა
    print("5. რეგრესიული მოდელის სწავლა...")
    regressor = PerformanceRegressor(df)
    r2 = regressor.train()

    print(f"[შედეგი] მოდელის R² მაჩვენებელი: {r2:.3f}\n")

    # 6️⃣ ვიზუალიზაცია
    print("6. მონაცემების ვიზუალიზაცია...")
    visualizer = StudentVisualizer(df)
    visualizer.show_all()

    # 7️⃣ საბოლოო შეფასება
    print("\n========== საბოლოო შეფასება ==========")
    print(f"- მოდელი ხსნის დაახლოებით {r2 * 100:.1f}% აკადემიური შედეგის ცვალებადობას")
    print("- გამოვლინდა ქცევითი და ცხოვრებისეული ფაქტორების გავლენა")
    print("- პროექტი წარმოადგენს სრულ მონაცემთა ანალიტიკურ პროცესს")

    print("\n========== პროექტის დასასრული ==========\n")


if __name__ == "__main__":
    main()
