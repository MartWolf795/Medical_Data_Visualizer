import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv('medical_examination.csv')

# 2
height = (df['height']/100) ** 2
df['overweight'] = df['weight']/height
df["overweight"] = (df["overweight"] > 25).astype(int)

# 3
df["cholesterol"] = (df["cholesterol"] > 1).astype(int)
df["gluc"] = (df["gluc"] > 1).astype(int)

# 4
def draw_cat_plot():
    # 5
    df_cat = pd.melt(df, id_vars=["cardio"], value_vars=["cholesterol", "gluc", "smoke", "alco", "active", "overweight"],
                    var_name="categories", value_name="value")

    # 6
    df_cat1 = df_cat.groupby(["cardio", "categories"])["value"].value_counts().reset_index(name='total')

    # 7
    ax = sns.catplot(x="categories", y="total", hue="value", kind="bar", col="cardio", data=df_cat1)
    ax.set_axis_labels('variable','total')
    
    # 8
    fig = ax.fig

    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
  
    df_heat = df.drop(df[(df['ap_lo'] > df['ap_hi']) | (df['height'] < df['height'].quantile(0.025)) | (df['height'] > df['height'].quantile(0.975)) | (df['weight'] < df['weight'].quantile(0.025)) | (df['weight'] > df['weight'].quantile(0.975))].index, axis=0) 

    # 12
    corr = df_heat.corr()

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))
    
  



    # 14
    fig, ax = plt.subplots(figsize=(12,6))
    ax = sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-0.2, vmax=1,  fmt=".1f", cbar_kws={"ticks": np.linspace(-0.2, 1, num=7), "shrink": 0.45}, annot_kws={"size": 9, "color": "black"}, mask=mask)

    # 15
    cbar = ax.collections[0].colorbar
    ticks = cbar.get_ticks()
    cbar.set_ticks(ticks[1:-1])
    cbar.ax.tick_params(labelsize = 4)
 


    # 16
    fig.savefig('heatmap.png')
    return fig
