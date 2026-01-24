import os
import optuna
import pandas as pd
import numpy as np

from sklearn.ensemble import (
    RandomForestRegressor,
    ExtraTreesRegressor,
    StackingRegressor,
    BaggingRegressor
)
from sklearn.linear_model import LinearRegression
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor

from sklearn.model_selection import KFold, cross_val_score
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from joblib import dump
from src.logger import get_logger
from rich.table import Table
from rich.console import Console


# ===================== PATH =====================
os.chdir(r'C:\SML_Projects\SML_password_crack_time_predict')

logger = get_logger('use_training', 'training.log')

# ===================== DATA LOAD =====================
x_train = pd.read_csv('data/preprocessed/preprocessed_x_train.csv')
x_test  = pd.read_csv('data/preprocessed/preprocessed_x_test.csv')

y_train = pd.read_csv('data/split/y_train.csv').values.ravel()
y_test  = pd.read_csv('data/split/y_test.csv').values.ravel()

logger.info("Data loaded successfully")

kf = KFold(n_splits=3, shuffle=True, random_state=42)



# ===================== OPTUNA OBJECTIVE =====================
def objective(trial):

    rf = RandomForestRegressor(
        n_estimators=trial.suggest_int("rf_n_estimators", 100, 500),
        max_depth=trial.suggest_int("rf_max_depth", 5, 40),
        min_samples_split=trial.suggest_int("rf_min_samples_split", 2, 10),
        random_state=42,
        n_jobs=-1
    )

    xgb = XGBRegressor(
        n_estimators=trial.suggest_int("xgb_n_estimators", 100, 500),
        max_depth=trial.suggest_int("xgb_max_depth", 3, 12),
        learning_rate=trial.suggest_float(
            "xgb_learning_rate", 0.01, 0.3, log=True
        ),
        objective="reg:squarederror",
        random_state=42,
        n_jobs=-1
    )

    lgbm = LGBMRegressor(
        n_estimators=trial.suggest_int("lgbm_n_estimators", 100, 500),
        max_depth=trial.suggest_int("lgbm_max_depth", -1, 20),
        learning_rate=trial.suggest_float(
            "lgbm_learning_rate", 0.01, 0.3, log=True
        ),
        random_state=42,
        n_jobs=-1
    )

    final_estimator = BaggingRegressor(
        estimator=LinearRegression(),
        n_estimators=trial.suggest_int("bag_n_estimators", 5, 50),
        random_state=42,
        n_jobs=-1
    )

    model = StackingRegressor(
        estimators=[
            ("rf", rf),
            ("xgb", xgb),
            ("lgbm", lgbm),
        ],
        final_estimator=final_estimator,
        n_jobs=-1
    )

    scores = cross_val_score(
        model,
        x_train,
        y_train,
        cv=kf,
        scoring="r2",
        n_jobs=-1
    )

    return scores.mean()


# ===================== OPTUNA RUN =====================
# study = optuna.create_study(direction="maximize")
# study.optimize(objective, n_trials=30, show_progress_bar=True)

# logger.info(f"Best R2 (CV): {study.best_value}")
# logger.info(f"Best params: {study.best_params}")

# best = study.best_params


# ===================== TRAIN BEST MODEL =====================
# rf = RandomForestRegressor(
#     n_estimators=best["rf_n_estimators"],
#     max_depth=best["rf_max_depth"],
#     min_samples_split=best["rf_min_samples_split"],
#     random_state=42,
#     n_jobs=-1
# )

# xgb = XGBRegressor(
#     n_estimators=best["xgb_n_estimators"],
#     max_depth=best["xgb_max_depth"],
#     learning_rate=best["xgb_learning_rate"],
#     objective="reg:squarederror",
#     random_state=42,
#     n_jobs=-1
# )

# lgbm = LGBMRegressor(
#     n_estimators=best["lgbm_n_estimators"],
#     max_depth=best["lgbm_max_depth"],
#     learning_rate=best["lgbm_learning_rate"],
#     random_state=42,
#     n_jobs=-1
# )

# final_estimator = BaggingRegressor(
#     estimator=LinearRegression(),
#     n_estimators=best["bag_n_estimators"],
#     random_state=42,
#     n_jobs=-1
# )

# model = StackingRegressor(
#     estimators=[
#         ("rf", rf),
#         ("xgb", xgb),
#         ("lgbm", lgbm),
#     ],
#     final_estimator=final_estimator,
#     n_jobs=-1
# )

model = ExtraTreesRegressor(random_state=42, max_depth=10, n_estimators=200)

model.fit(x_train, y_train)
logger.info("Best StackingRegressor trained")



# ===================== EVALUATION =====================
y_pred_test = model.predict(x_test)

mae = mean_absolute_error(y_test, y_pred_test)
mse = mean_squared_error(y_test, y_pred_test)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred_test)

cv_scores = cross_val_score(
    model,
    x_train,
    y_train,
    cv=kf,
    scoring="r2",
    n_jobs=-1
)

kf_mean = cv_scores.mean()
kf_std = cv_scores.std()

# ===================== SAVE MODEL =====================
os.makedirs('pipeline', exist_ok=True)
dump(model, 'pipeline/final_pipeline.joblib', compress=3)

logger.info("Final regression model saved")


# ===================== RESULTS TABLE =====================
results = []
console = Console()

results.append(["Stacking", r2, mae, mse, rmse, kf_mean, kf_std,])
results_sorted = sorted(results, key=lambda x: x[-1], reverse=True)

table = Table(title="Stacking Results", show_lines=True)
table.add_column("Algorithm")
table.add_column("R2")
table.add_column("MAE")
table.add_column("MSE")
table.add_column("RMSE")
table.add_column("K-Fold mean")
table.add_column("K-Fold std")

table.add_row(
    "Stacking",
    f"{r2:.2f}",
    f"{mae:.2f}",
    f"{mse:.2f}",
    f"{rmse:.2f}",
    f"{kf_mean:.2f}",
    f"{kf_std:.2f}",
)

temp_console = Console(record=True)
temp_console.print(table)

text = temp_console.export_text()
with open("results/final_results.txt", "w", encoding="utf-8") as f:
    f.write(text)
logger.info("Comparison table saved at results/final_results.txt")

print("Results saved to results/final_results.txt")