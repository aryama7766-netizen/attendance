import numpy as np
from sklearn.linear_model import LogisticRegression


def predict_attendance(attendance_percentage):

    X = np.array([
        [30], [40], [50], [60],
        [70], [80], [90], [100]
    ])

    y = np.array([
        0, 0, 0, 0, 0, 1, 1, 1
    ])

    model = LogisticRegression()
    model.fit(X, y)

    prediction = model.predict(
        np.array([[attendance_percentage]])
    )

    if prediction[0] == 1:
        return "Good Attendance"
    else:
        return "Low Attendance Risk"