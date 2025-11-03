import pickle
import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer


data = pd.read_csv("emlak-data/istanbuldata.csv")
ibb_data = pd.read_csv("emlak-data/ibb.csv")

def select_list():
    ilceler = data["konum"].apply(lambda x: x.split(",")[0]).unique()
    kat = data["kat"].apply(lambda x: x.split(",")[0]).unique()
    return ilceler,kat

def load_model():
    return pickle.load(open("model/xgboost_model.pkl", "rb"))

def get_mahalleler(ilce):
    mahalleler = data[data["konum"].str.startswith(ilce)]["konum"].apply(lambda x: x.split(",")[1]).unique()
    return mahalleler

def prepare_data(ilce,mahalle,metrekare,oda_sayisi,
                 salon_sayisi,banyo_sayisi,bina_yasi,
                 daire_kat,site_icinde):
    df = pd.DataFrame({
        "ilce": [ilce],
        "mahalle": [mahalle],
        "metrekare": [metrekare],
        "OdaS": [oda_sayisi],
        "Salon": [salon_sayisi],
        "banyosayisi": [banyo_sayisi],
        "BinaYasi": [bina_yasi],
        "kat": [daire_kat],
        "siteicerisinde": [site_icinde]
    })

    df["oda"] = df["OdaS"].astype(str) + "+" + df["Salon"].astype(str)
    df["konum"] = df["ilce"] + "," + df["mahalle"]
    df["konum"] = df["konum"].str.upper()
    df.drop(columns=["ilce", "mahalle"], inplace=True)
    df = pd.merge(df, ibb_data, on="konum", how="left")
    df.drop(columns=["Unnamed: 0"], inplace=True)
    df["BinaYasi_cat"] = pd.cut(df["BinaYasi"],
                                bins=[-1., 0, 5, 10, 15, 20, np.inf],
                                labels=[1, 2, 3, 4, 5, 6])

    data = pd.read_csv("emlak-data/istanbuldata.csv")
    data = pd.concat([data, df], ignore_index=True)
    data.drop(columns=["Unnamed: 0"], inplace=True)
    data["BinaYasi_cat"] = data["BinaYasi_cat"].astype('category')
    emlak_num = data.select_dtypes(include=[np.number])
    num_attribs = list(emlak_num)
    cat_attribs = ['BinaYasi_cat', 'SES', 'kat', 'siteicerisinde']
    num_pipeline = Pipeline([
        ('imputer', SimpleImputer(strategy="median")),
        ('std_scaler', StandardScaler()),
    ])
    full_pipeline = ColumnTransformer([
        ("num", num_pipeline, num_attribs),
        ("cat", OneHotEncoder(), cat_attribs),
    ])
    print(data)
    print(data.info())
    emlak_prepared = full_pipeline.fit_transform(data)
    son_satir = emlak_prepared[-1]
    model = load_model()
    emlak_predictions = model.predict(son_satir)
    return emlak_predictions