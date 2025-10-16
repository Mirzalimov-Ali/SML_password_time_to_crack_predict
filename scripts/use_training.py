import pandas as pd

# Algorithms

# Linear / Regularized
from sklearn.linear_model import LinearRegression, Lasso, Ridge, ElasticNet, HuberRegressor, RANSACRegressor, BayesianRidge

# Tree / Ensemble
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import (
    RandomForestRegressor,
    ExtraTreesRegressor,
    GradientBoostingRegressor,
    HistGradientBoostingRegressor,
    AdaBoostRegressor,
)

# Gradient Boosting libraries
import xgboost
from lightgbm import LGBMRegressor
from catboost import CatBoostRegressor

# neighbors
from sklearn.neighbors import KNeighborsRegressor, RadiusNeighborsRegressor

# Table
from rich.console import Console
from rich.table import Table

# Joblib, os
from joblib import dump
import os

# src/
from src.feature_engineering import FeatureSelection
from src.training import Trainer
from src.logger import get_logger

logger = get_logger('use_train', 'model_training.log')

# ____________________________________________ Single Split __________________________________________________

df = pd.read_csv('data/preprocessed/preprocessed_dataset.csv')

try:
    fs = FeatureSelection(df, target='time_to_crack')
    fs.filter_by_correlation()
    selected_features = fs.get_selected_features()

    x = df[selected_features]
    y = df['time_to_crack']

    logger.info(f"Dataset loaded with shape {df.shape}")

except Exception as e:
    logger.error(f'Error during single split: {str(e)}')

# _____________________________________________ train model __________________________________________________

try:
    models = [
        # Linear / Regularized
        LinearRegression(),
        Lasso(alpha=0.001),
        Ridge(alpha=0.1),
        ElasticNet(alpha=0.001, l1_ratio=0.5),
        HuberRegressor(),
        RANSACRegressor(),
        BayesianRidge(),

        # Tree / Ensemble
        DecisionTreeRegressor(random_state=42),
        RandomForestRegressor(random_state=42, n_estimators=200),
        ExtraTreesRegressor(random_state=42),
        GradientBoostingRegressor(n_estimators=220, max_depth=5, random_state=42),
        HistGradientBoostingRegressor(max_iter=200, random_state=42),
        AdaBoostRegressor(n_estimators=200),

        # Gradient Boosting variants
        xgboost.XGBRegressor(),
        LGBMRegressor(),
        CatBoostRegressor(verbose=0),

        # Instance-based / neighbors
        KNeighborsRegressor(n_neighbors=5),
        RadiusNeighborsRegressor(radius=1.0),
    ]

    results = []
    best_r2 = -float("inf")
    best_trained_model = None
    best_model_name = ""

    os.makedirs('model/best', exist_ok=True)
    os.makedirs('model/others', exist_ok=True)

    for model in models:
        trainer = Trainer(model, x, y)
        trainer.train().evaluate()

        results.append([
            model.__class__.__name__,
            trainer.r2,
            trainer.mae,
            trainer.kfold.mean(),
            trainer.kfold.std()
        ])

        model_path = f'model/others/{model.__class__.__name__}.joblib'
        dump(trainer.model, model_path)

        if trainer.r2 > best_r2:
            best_r2 = trainer.r2
            best_trained_model = trainer.model
            best_model_name = model.__class__.__name__

except Exception as e:
    logger.error(f'Error during train all models: {str(e)}')

# ______________________________________________ compare table ____________________________________________________

console = Console()

results_sorted = sorted(results, key=lambda i: i[1], reverse=True)
best_model = results_sorted[0]
worst_model = results_sorted[-1]

table = Table(title="Model Compare", show_lines=True)
table.add_column("Algorithm")
table.add_column("R2 score")
table.add_column("Mean Absolute Error", justify="right")
table.add_column("K-Fold Mean", justify="right")
table.add_column("K-Fold Std", justify="right")

try:
    for row in results_sorted:
        algo, r2, mae, kmean, kstd = row

        if row == best_model:
            table.add_row(
                f"[bold green]{algo}[/bold green]",
                f"[bold green]{r2:.2f}[/bold green]",
                f"[bold green]{mae:.2f}[/bold green]",
                f"[bold green]{kmean:.2f}[/bold green]",
                f"[bold green]{kstd:.2f}[/bold green]"
            )
        elif row == worst_model:
            table.add_row(
                f"[bold red]{algo}[/bold red]",
                f"[bold red]{r2:.2f}[/bold red]",
                f"[bold red]{mae:.2f}[/bold red]",
                f"[bold red]{kmean:.2f}[/bold red]",
                f"[bold red]{kstd:.2f}[/bold red]"
            )
        else:
            table.add_row(algo, f"{r2:.2f}", f"{mae:.2f}", f"{kmean:.2f}", f"{kstd:.2f}")

except Exception as e:
    logger.error(f'Error during create table: {str(e)}')

# ___________________________________________ save comparison _________________________________________________

try:
    def SaveComparison(table):
        temp_console = Console(record=True)
        temp_console.print(table)
        text = temp_console.export_text()
        with open('results/all_model_compare.txt', 'w', encoding='utf-8') as f:
            f.write(text)

    SaveComparison(table)
    logger.info(f"Comparison table saved at results/all_model_compare.txt")

except Exception as e:
    logger.error(f'Error during save table comparison of all models: {str(e)}')

# ___________________________________________ save best model _________________________________________________

if best_trained_model is not None:
    best_model_path = f'model/best/{best_model_name}.joblib'
    others_path = f'model/others/{best_model_name}.joblib'
    if os.path.exists(others_path):
        os.remove(others_path)

    dump(best_trained_model, best_model_path)
    logger.info(f"Best model '{best_model_name}' saved at '{best_model_path}' with R2={best_r2:.4f}")
else:
    logger.error("No model was selected to save. Check the training loop.")
