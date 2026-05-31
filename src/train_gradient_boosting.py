import pandas as pd
import numpy as np
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
df_train = pd.read_csv(DATA_DIR / "train.csv") # ?숈뒿???곗씠??
df_test = pd.read_csv(DATA_DIR / "submission.csv") # ?뚯뒪???곗씠???쒖텧?뚯씪???곗씠??
df_train.head() # ?숈뒿???곗씠???댄렣蹂닿린
def label_encoding(series: pd.Series) -> pd.Series:
    """踰붿＜???곗씠?곕? ?쒕━利??뺥깭濡?諛쏆븘 ?レ옄???곗씠?곕줈 蹂?섑빀?덈떎."""

    my_dict = {}

    # 紐⑤뱺 ?붿냼瑜?臾몄옄?대줈 蹂??
    series = series.astype(str)

    for idx, value in enumerate(sorted(series.unique())):
        my_dict[value] = idx
    series = series.map(my_dict)

    return series
# ?덉씠釉??몄퐫?⑺븷 移쇰읆??
label_columns = [
    "customer_country",
    "business_subarea",
    "business_area",
    "business_unit",
    "customer_type",
    "enterprise",
    "customer_job",
    "inquiry_type",
    "product_category",
    "product_subcategory",
    "product_modelname",
    "customer_country.1",
    "customer_position",
    "response_corporate",
    "expected_timeline",
]

df_all = pd.concat([df_train[label_columns], df_test[label_columns]])

for col in label_columns:
    df_all[col] = label_encoding(df_all[col])
for col in label_columns:  
    df_train[col] = df_all.iloc[: len(df_train)][col]
    df_test[col] = df_all.iloc[len(df_train) :][col]
x_train, x_val, y_train, y_val = train_test_split(
    df_train.drop("is_converted", axis=1),
    df_train["is_converted"],
    test_size=0.2,
    shuffle=True,
    random_state=400,
)
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.ensemble import AdaBoostClassifier
from sklearn.model_selection import GridSearchCV
model = GradientBoostingClassifier()
param = {
    'n_estimators' : [900,1300,1500,1800],
    'learning_rate' : [0.1,0.3,0.5],
    'max_depth' : ['None',1,3,5,15],
}

grid_cv = GridSearchCV(model, param_grid=param, cv=5, verbose=2, n_jobs=-1)
grid_cv.fit(x_train.fillna(0), y_train)

grid_cv = GridSearchCV(model, param_grid=param, cv=5, verbose=2, n_jobs=-1)
grid_cv.fit(x_train.fillna(0), y_train)
def get_clf_eval(y_test, y_pred=None):
    confusion = confusion_matrix(y_test, y_pred, labels=[True, False])
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, labels=[True, False])
    recall = recall_score(y_test, y_pred)
    F1 = f1_score(y_test, y_pred, labels=[True, False])

    print("?ㅼ감?됰젹:\n", confusion)
    print("\n?뺥솗?? {:.4f}".format(accuracy))
    print("?뺣??? {:.4f}".format(precision))
    print("?ы쁽?? {:.4f}".format(recall))
    print("F1: {:.4f}".format(F1))
pred = grid_cv.predict(x_val.fillna(0))
get_clf_eval(y_val, pred)
print('理쒖쟻 ?섏씠???뚮씪誘명꽣: \n', grid_cv.best_params_)
# Train Acc
y_pre_train = grid_cv.predict(x_train.fillna(0))
cm_train = confusion_matrix(y_train, y_pre_train)
print("Train Confusion Matrix")
print(cm_train)
print("Train Acc : {}".format((cm_train[0, 0] + cm_train[1, 1]) / cm_train.sum()))
print("Train F1-Score : {}".format(f1_score(y_train, y_pre_train)))
print("Train AUROC : {}".format(roc_auc_score(y_train, y_pre_train)))

# Test Acc
y_pre_test = grid_cv.predict(x_val.fillna(0))
cm_test = confusion_matrix(y_val, y_pre_test)
print("Test Confusion Matrix")
print(cm_test)
print("TesT Acc : {}".format((cm_test[0, 0] + cm_test[1, 1]) / cm_test.sum()))
print("Test F1-Score : {}".format(f1_score(y_val, y_pre_test)))
print("Test AUROC : {}".format(roc_auc_score(y_val, y_pre_test)))
# ?덉륫???꾩슂???곗씠??遺꾨━
x_test = df_test.drop(["is_converted", "id"], axis=1)
test_pred = grid_cv.predict(x_test.fillna(0))
print(sum(test_pred)) # True濡??덉륫??媛쒖닔
n_feature = df_train.drop("is_converted", axis=1).shape[1]
import matplotlib.pyplot as plt
feature_importances = grid_cv.best_estimator_.feature_importances_
index = np.arange(n_feature)
print(feature_importances.shape)
print(index.shape)
plt.bar(index, feature_importances, color='lightblue', align='center')
plt.xticks(index, df_train.drop("is_converted", axis=1).columns, rotation=90)
plt.ylabel('important feature', size=12)
plt.xlabel('feature name', size=10)
plt.title('important feature', size=12)
plt.show()
# ?쒖텧 ?곗씠???쎌뼱?ㅺ린 (df_test???꾩쿂由щ맂 ?곗씠?곌? ??λ맖)
df_sub = pd.read_csv(DATA_DIR / "submission.csv")
df_sub["is_converted"] = test_pred

# ?쒖텧 ?뚯씪 ???
OUTPUT_DIR.mkdir(exist_ok=True)
df_sub.to_csv(OUTPUT_DIR / "submission.csv", index=False)
