import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data.csv')
# print(df.head())
# print(df.columns.tolist())

# data cleaning
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
df = df.drop_duplicates()

# print(df.columns.tolist())
df['property_id'] = df["property_id"].astype(str).str.replace(',', '').astype(str)
# mujhe int me convert karna hai price_per_sqft_inr ko
df['price_per_sqft_inr'] = df['price_per_sqft_inr'].astype(str).str.replace(',', '').astype(float)
print(df.info())


# df["status"] = df["status"].str.strip().str.lower()  # Remove leading/trailing whitespace and convert to lowercase


# Question 1: Which is the costiest flat in the dataset?
costliest_property = df.loc[df['price_per_sqft_inr'].idxmax()]
print(f"The costliest flat in the dataset is a {costliest_property['property_id']} BHK {costliest_property['property_type']} located in {costliest_property['locality']}, approved by {costliest_property['property_age_years']}. It is priced at {costliest_property['price_per_sqft_inr']/10000, } cr and has an area of {costliest_property['area_sqft']} sqft with a price per sqft of {costliest_property['price_per_sqft_inr']}.")
print(costliest_property)



#Question 10: Are larger homes more expensive per sqft top 10?
sns.scatterplot(data=df.head(50), x='area_sqft', y='price_per_sqft_inr', hue='status')
plt.title('Impact of Area (sqft) on Rate per Sqft')
plt.xlabel('Area (sqft)')
plt.ylabel('Rate per Sqft')
plt.style.use('ggplot')
plt.savefig('area_price_line.png')
plt.show()