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
from tqdm import tqdm
import torch
import torch.nn as nn
from lightgbm import LGBMClassifier
from xgboost import XGBClassifier
import warnings
from pathlib import Path
warnings.filterwarnings("ignore")

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"



df_train = pd.read_csv(DATA_DIR / "train.csv") # ?숈뒿???곗씠??
df_test = pd.read_csv(DATA_DIR / "submission.csv") # ?뚯뒪???곗씠???쒖텧?뚯씪???곗씠??
# print(df_train.head())

def label_encoding(series: pd.Series) -> pd.Series:
    """踰붿＜???곗씠?곕? ?쒕━利??뺥깭濡?諛쏆븘 ?レ옄???곗씠?곕줈 蹂?섑빀?덈떎."""

    my_dict = {}

    # 紐⑤뱺 ?붿냼瑜?臾몄옄?대줈 蹂??
    series = series.astype(str)

    for idx, value in enumerate(sorted(series.unique())):
        my_dict[value] = idx
    series = series.map(my_dict)

    return series

def one_hot_vector(df,col):
    df_encoded = pd.get_dummies(df,columns=col)
    return df_encoded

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

# for col in label_columns:
#     df_all[col] = label_encoding(df_all[col])   
df_all=one_hot_vector(df_all,label_columns)

# print(df_all)
for col in label_columns:  
    df_train[col] = df_all.iloc[: len(df_train)][col]
    df_test[col] = df_all.iloc[len(df_train) :][col]

# print(df_train)
# prin
x_train, x_val, y_train, y_val = train_test_split(
    df_train.drop("is_converted", axis=1),
    df_train["is_converted"],
    test_size=0.2,
    shuffle=True,
    random_state=400,
)

x_train=x_train.fillna(0)
# print(x_train)

# n_tree = [1,3,5,7,9,10,20, 30]
n_tree = [30]
l_rate = [0.3]
# m_depth = [3,4, 5,6, 7,8,9,10]
m_depth=[15]
L1_norm = [0.3, 0.5, 0.8, 1]
#nothing    = learning_rate=0.1 LGBMClassifier(max_depth=3, n_estimators=30, objective='cross_entropy',random_state=119, reg_alpha=0.5)                         Train:83% Test:84%
#under sm   = learning_rate=0.2 LGBMClassifier(learning_rate=0.2, max_depth=2, n_estimators=24, objective='cross_entropy', random_state=119, reg_alpha=0.49)    Train:82%  Test:83%
#over sm    = learning_rate=0.4 LGBMClassifier(learning_rate=0.4, max_depth=3, n_estimators=20,objective='cross_entropy', random_state=119, reg_alpha=0.3)      Train:84%  Test:81%

##################

# Modeling
save_n = []
save_l = []
save_m = []
save_L1 = []
f1_score_ = []
accuracy=[]

save_n1 = []
save_la = []
save_m1 = []
save_L11 = []
f1_score_1 = []

cnt = 0

#kfold
for n in n_tree:
    for l in l_rate:
        for m in m_depth:
            for L1 in L1_norm:
                print(">>> {} <<<".format(cnt))
                cnt += 1
                print("n_estimators : {}, learning_rate : {}, max_depth : {}, reg_alpha : {}".format(n, l, m, L1))
                model = XGBClassifier(n_estimators=n, learning_rate=l, max_depth=m, reg_alpha=L1, n_jobs=-1,random_state=119
                                      )
                model.fit(x_train.fillna(0), y_train)
                # model.fit(X_train_over, y_train_over)

                # Train Acc
                y_pre_train = model.predict(x_train.fillna(0))
                cm_train = confusion_matrix(y_train, y_pre_train)
                print("Train Confusion Matrix")
                print(cm_train)
                print("Train Acc : {}".format((cm_train[0, 0] + cm_train[1, 1]) / cm_train.sum()))
                print("Train F1-Score : {}".format(f1_score(y_train, y_pre_train)))

                # Test Acc
                y_pre_test = model.predict(x_val.fillna(0))
                cm_test = confusion_matrix(y_val, y_pre_test)
                print("Test Confusion Matrix")
                print(cm_test)
                print("TesT Acc : {}".format((cm_test[0, 0] + cm_test[1, 1]) / cm_test.sum()))
                print("Test F1-Score : {}".format(f1_score(y_val, y_pre_test)))
                print("-----------------------------------------------------------------------")
                print("-----------------------------------------------------------------------")
                save_n.append(n)
                save_l.append(l)
                save_m.append(m)
                save_L1.append(L1)
                f1_score_.append(f1_score(y_val, y_pre_test))

                # joblib.dump(model, './LightGBM_model/Result_{}_{}_{}_{}_{}.pkl'.format(n, l, m, L1, round(save_acc[-1], 4)))
                # gc.collect()

best_model = XGBClassifier(n_estimators=save_n[np.argmax(f1_score_)], learning_rate=save_l[np.argmax(f1_score_)],
                            max_depth=save_m[np.argmax(f1_score_)], reg_alpha=save_L1[np.argmax(f1_score_)],
                            random_state=119)
print(f'learning_rate={save_l[np.argmax(f1_score_)]}')
print(best_model)
best_model.fit(x_train.fillna(0), y_train)

# Train Acc
y_pre_train = best_model.predict(x_train.fillna(0))
cm_train = confusion_matrix(y_train, y_pre_train)
print("Train Confusion Matrix")
print(cm_train)
print("Train Acc : {}".format((cm_train[0, 0] + cm_train[1, 1]) / cm_train.sum()))
print("Train F1-Score : {}".format(f1_score(y_train, y_pre_train)))
print("Train AUROC : {}".format(roc_auc_score(y_train, y_pre_train)))

# Test Acc
y_pre_test = best_model.predict(x_val.fillna(0))
cm_test = confusion_matrix(y_val, y_pre_test)
print("Test Confusion Matrix")
print(cm_test)
print("TesT Acc : {}".format((cm_test[0, 0] + cm_test[1, 1]) / cm_test.sum()))
print("Test F1-Score : {}".format(f1_score(y_val, y_pre_test)))
print("Test AUROC : {}".format(roc_auc_score(y_val, y_pre_test)))
# base_acc=-1*base_acc
# print(f"base_acc = {base_acc}")
# print(f"better : {((cm_test[0, 0] + cm_test[1, 1]) / cm_test.sum())-base_acc}")
