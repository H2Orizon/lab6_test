import pandas as pd


from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report


# Демонстраційні дані про попередні збірки
data = {
    "commits": [
        2, 3, 1, 5, 4, 2, 7, 6, 3, 8,
        1, 9, 5, 2, 10, 4, 7, 3, 8, 6
    ],
    "review_delay_hours": [
        1, 2, 1, 5, 3, 2, 8, 6, 2, 9,
        1, 10, 5, 1, 12, 3, 7, 2, 9, 6
    ],
    "test_failures": [
        0, 0, 0, 1, 0, 0, 3, 2, 0, 4,
        0, 5, 2, 0, 6, 1, 3, 0, 4, 2
    ],
    "changed_files": [
        1, 2, 1, 3, 2, 1, 6, 5, 2, 7,
        1, 8, 4, 2, 9, 3, 6, 2, 7, 5
    ],
    "build_failed": [
        0, 0, 0, 0, 0, 0, 1, 1, 0, 1,
        0, 1, 1, 0, 1, 0, 1, 0, 1, 1
    ]
}


df = pd.DataFrame(data)


# Вхідні ознаки та цільова змінна
X = df.drop("build_failed", axis=1)
y = df["build_failed"]


# Розділення даних на навчальну та тестову вибірки
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)


# Навчання моделі
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


model.fit(X_train, y_train)


# Перевірка якості моделі
predictions = model.predict(X_test)


print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))


# Прогноз ризику для умовної наступної збірки
next_build = pd.DataFrame([{
    "commits": 8,
    "review_delay_hours": 7,
    "test_failures": 3,
    "changed_files": 6
}])


risk = model.predict_proba(next_build)[0][1]


print(f"Build failure risk: {risk:.2%}")


if risk >= 0.7:
    print("High risk: recommend additional testing.")
elif risk >= 0.4:
    print("Medium risk: review changes carefully.")
else:
    print("Low risk: normal validation is recommended.")


