#%%
import pandas as pd
# %%
df = pd.read_csv("amazon.csv")
# %%
df.head(10)
# %%
df.info()
#%%
df.describe()
# %%
clm = ['discounted_price' , 'actual_price']

for col in clm :
    df[col] = df[col].str.replace('₹' , '', regex=False)
    df[col] = df[col].str.replace(',','', regex=False)
    df[col] = pd.to_numeric(df[col])
    df[col] = df[col].astype(float)
# %%
df.duplicated().sum()
df['product_id'].duplicated().sum()
df = df.drop_duplicates(subset='product_id', keep='first')
df['mainCategory'] = df['category'].str.split('|').str[0]
df['subCategory'] = df['category'].str.split('|').str[-1]
df = df.drop(columns=['about_product', 'user_id', 'user_name', 'review_id','review_title', 'review_content', 'img_link', 'product_link'])
# %%
df[df.isnull().any(axis=1)]
# %%
df = df.dropna(subset=['rating_count'])
df['rating_count'] = df['rating_count'].str.replace(',', '', regex=False)
df['rating_count'] = pd.to_numeric(df['rating_count']).astype(int)
# %%
df.info()
#%% 
df = df.drop(1279)
# %%
df['rating'] = pd.to_numeric(df['rating'])
# %%
df.info()

# %%
df['discount_percentage'] = df['discount_percentage'].str.replace('%', '', regex=False)
df['discount_percentage'] = pd.to_numeric(df['discount_percentage']) / 100
# %%
df.head(10)
# %%
df.duplicated().sum()
df.isnull().sum().sum()
# %%
df.to_csv('amazon_clean.csv', index=False)
# %%
