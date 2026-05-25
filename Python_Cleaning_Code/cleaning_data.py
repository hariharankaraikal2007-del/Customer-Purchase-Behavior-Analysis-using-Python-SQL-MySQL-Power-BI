from sqlalchemy import create_engine
engine = create_engine(
    "mysql+pymysql://root:hariharan@localhost/customer_behavior"
)
import pandas as pd

df=pd.read_csv("customer_shopping_behavior.csv")
df.head()
df.info()
df.describe()
df.isnull().sum()
df["Review Rating"]=df.groupby("Category")["Review Rating"].transform(lambda x: x.fillna(x.median))
df.isnull().sum()
df.columns=df.columns.str.lower()
df.columns=df.columns.str.replace(" ","_")
df=df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})
df.columns
# creating a new columns
labels=["Young Adult","Adult","Midle-aged","Senior"]
df['age_group']=pd.qcut(df['age'],q=4,labels=labels)
df[['age','age_group']].head(10)
#creating frequency of purchases
frequency_mapping={
    'Fortnightly':14,
    'Weekly':7,
    'Monthly':30,
    'Bi-Weekly':14,
    'Annually':365,
    'Every 3 Months':90
}
df['purchase_frequency_days']=df['frequency_of_purchases'].map(frequency_mapping)
df[['purchase_frequency_days','frequency_of_purchases']].head(10)
df[['discount_applied','promo_code_used']].head(10)
(df['discount_applied']==df["promo_code_used"]).all()
df=df.drop("promo_code_used" , axis=1,errors='ignore')
df.columns
df['review_rating'] = pd.to_numeric(df['review_rating'], errors='coerce')
df['review_rating'] = df.groupby('category')['review_rating'] \
                        .transform(lambda x: x.fillna(x.mean()))

df.to_sql(
    name='customer',
    con=engine,
    if_exists='replace', 
    index=False
)