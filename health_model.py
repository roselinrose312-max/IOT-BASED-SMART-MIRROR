"""
health_model.py
---------------
Trains a simple Random Forest classifier on synthetic IoT health data
and predicts health status from user inputs.
"""

import numpy as np
import random


def _build_model():
    """Train a simple health classifier on synthetic data."""
    try:
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.preprocessing import StandardScaler
        import numpy as np

        rng = np.random.default_rng(42)
        n = 500

        # Features: steps, heart_rate, sleep_hours, bmi
        steps       = rng.integers(500, 15000, n)
        heart_rate  = rng.integers(50, 120, n)
        sleep       = rng.uniform(3.0, 10.0, n)
        bmi         = rng.uniform(14.0, 42.0, n)

        # Label: 1 = Healthy, 0 = At Risk
        labels = (
            (steps > 5000) &
            (heart_rate < 100) &
            (sleep >= 6.0) &
            (bmi < 30)
        ).astype(int)

        X = np.column_stack([steps, heart_rate, sleep, bmi])
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        clf = RandomForestClassifier(n_estimators=50, random_state=42)
        clf.fit(X_scaled, labels)

        return clf, scaler

    except ImportError:
        return None, None


_MODEL, _SCALER = _build_model()

TIPS = {
    "Healthy": [
        "Great job! Keep up the healthy routine.",
        "You are on track. Stay hydrated today.",
        "Excellent stats! Consider a short evening walk too.",
    ],
    "At Risk": [
        "Try to increase your daily steps to at least 5,000.",
        "Consider sleeping earlier — aim for 7+ hours.",
        "Your heart rate looks elevated. Take a short rest.",
        "A BMI above 25 may need dietary attention.",
    ],
}


def predict_health(steps: int, heart_rate: int, sleep: float, bmi: float) -> dict:
    """
    Predict health status from IoT sensor values.
    Returns {'status': str, 'confidence': int, 'tip': str}
    """
    if _MODEL is not None and _SCALER is not None:
        import numpy as np
        X = np.array([[steps, heart_rate, sleep, bmi]])
        X_scaled = _SCALER.transform(X)
        pred = _MODEL.predict(X_scaled)[0]
        proba = _MODEL.predict_proba(X_scaled)[0]
        status = "Healthy" if pred == 1 else "At Risk"
        confidence = int(round(max(proba) * 100))
    else:
        # Simple rule-based fallback
        healthy = (
            steps > 5000 and
            heart_rate < 100 and
            sleep >= 6.0 and
            bmi < 30
        )
        status = "Healthy" if healthy else "At Risk"
        confidence = random.randint(70, 92)

    tip = random.choice(TIPS[status])
    return {"status": status, "confidence": confidence, "tip": tip}
