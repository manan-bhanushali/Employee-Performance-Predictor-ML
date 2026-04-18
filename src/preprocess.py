from sklearn.preprocessing import LabelEncoder

def preprocess(df):
    le = LabelEncoder()

    df['Department'] = le.fit_transform(df['Department'])
    df['Performance'] = le.fit_transform(df['Performance'])

    X = df.drop('Performance', axis=1)
    y = df['Performance']

    return X, y