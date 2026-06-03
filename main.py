import pandas as pd
from pathlib import Path


# 获取当前 main.py 所在的文件夹路径
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


# 1. 准备 8 个 CSV 文件和对应品牌名
files = {
    "audi": "audi.csv",
    "bmw": "bmw.csv",
    "ford": "ford.csv",
    "hyundi": "hyundi.csv",
    "merc": "merc.csv",
    "skoda": "skoda.csv",
    "toyota": "toyota.csv",
    "vw": "vw.csv"
}


# 2. 用来存放每个品牌的数据表
data_list = []


# 3. 逐个读取 CSV，并新增 brand 字段
for brand, file_name in files.items():
    file_path = DATA_DIR / file_name

    df = pd.read_csv(file_path)

    if "tax(£)" in df.columns:
        df = df.rename(columns={"tax(£)": "tax"})

    df["brand"] = brand

    data_list.append(df)


# 4. 合并所有品牌数据
cars = pd.concat(data_list, ignore_index=True)


# 5. 输出基础信息
print("数据合并完成！")
print("-" * 50)

print("总样本量和字段数：")
print(cars.shape)

print("-" * 50)
print("字段名称：")
print(cars.columns.tolist())

print("-" * 50)
print("前 5 行数据：")
print(cars.head())

print("-" * 50)
print("数据结构：")
cars.info()

print("-" * 50)
print("数值字段统计信息：")
print(cars.describe())


# =========================
# 任务 2：数据清洗与预处理
# =========================

print("-" * 50)
print("开始数据清洗与预处理")

# 1. 查看每一列是否有缺失值
print("-" * 50)
print("每个字段的缺失值数量：")
print(cars.isnull().sum())

# 2. 查看重复数据数量
print("-" * 50)
print("重复行数量：")
print(cars.duplicated().sum())

# 3. 删除重复行
cars = cars.drop_duplicates()

print("-" * 50)
print("删除重复行后的数据规模：")
print(cars.shape)

# 4. 去掉 model 字段前后的空格
cars["model"] = cars["model"].str.strip()

print("-" * 50)
print("清洗后的前 5 行数据：")
print(cars.head())

# 5. 简单处理明显异常年份
print("-" * 50)
print("年份范围：")
print(cars["year"].min(), cars["year"].max())

# 只保留年份在 1990 到 2025 之间的数据
cars = cars[(cars["year"] >= 1990) & (cars["year"] <= 2025)]

print("-" * 50)
print("处理异常年份后的数据规模：")
print(cars.shape)

print("-" * 50)
print("数据清洗完成！")


# =========================
# 任务 3：数据分析
# =========================

print("-" * 50)
print("开始数据分析")

# 1. 各品牌二手车数量
print("-" * 50)
print("各品牌二手车数量：")
brand_count = cars["brand"].value_counts()
print(brand_count)

# 2. 各品牌平均价格
print("-" * 50)
print("各品牌平均价格：")
brand_avg_price = cars.groupby("brand")["price"].mean().sort_values(ascending=False)
print(brand_avg_price)

# 3. 各年份平均价格
print("-" * 50)
print("各年份平均价格：")
year_avg_price = cars.groupby("year")["price"].mean().sort_index()
print(year_avg_price)

# 4. 不同燃油类型数量
print("-" * 50)
print("不同燃油类型数量：")
fuel_count = cars["fuelType"].value_counts()
print(fuel_count)

# 5. 不同变速箱类型数量
print("-" * 50)
print("不同变速箱类型数量：")
transmission_count = cars["transmission"].value_counts()
print(transmission_count)

# 6. Top 10 热门车型
print("-" * 50)
print("Top 10 热门车型：")
top10_models = cars["model"].value_counts().head(10)
print(top10_models)

# 7. 数值字段与价格的相关性
print("-" * 50)
print("数值字段与价格的相关性：")
price_corr = cars[["year", "price", "mileage", "tax", "mpg", "engineSize"]].corr()["price"].sort_values(ascending=False)
print(price_corr)

# 8. 整体价格分布
print("-" * 50)
print("车辆价格分布统计：")
print(cars["price"].describe())

# 9. 各品牌最高价、最低价、平均价
print("-" * 50)
print("各品牌价格统计：")
brand_price_summary = cars.groupby("brand")["price"].agg(["count", "mean", "min", "max"]).sort_values("mean", ascending=False)
print(brand_price_summary)

print("-" * 50)
print("数据分析完成！")


cars.to_csv(OUTPUT_DIR / "cars_cleaned.csv", index=False)
print("清洗后的数据已保存为 cars_cleaned.csv")

# =========================
# 任务 4：Pyecharts 交互式可视化
# =========================

from pyecharts.globals import CurrentConfig

CurrentConfig.ONLINE_HOST = "https://cdn.jsdelivr.net/npm/echarts@5/dist/"

from pyecharts.charts import Bar, Pie, Line
from pyecharts import options as opts

print("-" * 50)
print("开始生成 Pyecharts 可视化图表")

# 1. 各品牌二手车数量柱状图
bar_brand_count = (
    Bar()
    .add_xaxis(brand_count.index.tolist())
    .add_yaxis("车辆数量", brand_count.values.tolist())
    .set_global_opts(
        title_opts=opts.TitleOpts(title="各品牌二手车数量"),
        xaxis_opts=opts.AxisOpts(name="品牌"),
        yaxis_opts=opts.AxisOpts(name="数量")
    )
)

bar_brand_count.render(str(OUTPUT_DIR / "brand_count.html"))


# 2. 各品牌平均价格柱状图
bar_brand_avg_price = (
    Bar()
    .add_xaxis(brand_avg_price.index.tolist())
    .add_yaxis(
        "平均价格",
        brand_avg_price.round(2).values.tolist()
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(title="各品牌平均价格"),
        xaxis_opts=opts.AxisOpts(name="品牌"),
        yaxis_opts=opts.AxisOpts(name="平均价格")
    )
)

bar_brand_avg_price.render(str(OUTPUT_DIR / "brand_avg_price.html"))


# 3. 燃油类型分布饼图
pie_fuel = (
    Pie()
    .add(
        "燃油类型",
        [list(item) for item in zip(fuel_count.index.tolist(), fuel_count.values.tolist())]
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(title="燃油类型分布")
    )
    .set_series_opts(
        label_opts=opts.LabelOpts(formatter="{b}: {c}")
    )
)

pie_fuel.render(str(OUTPUT_DIR / "fuel_type_pie.html"))


# 4. 变速箱类型分布饼图
pie_transmission = (
    Pie()
    .add(
        "变速箱类型",
        [list(item) for item in zip(transmission_count.index.tolist(), transmission_count.values.tolist())]
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(title="变速箱类型分布")
    )
    .set_series_opts(
        label_opts=opts.LabelOpts(formatter="{b}: {c}")
    )
)

pie_transmission.render(str(OUTPUT_DIR / "transmission_pie.html"))


# 5. 各年份平均价格折线图
line_year_price = (
    Line()
    .add_xaxis(year_avg_price.index.astype(str).tolist())
    .add_yaxis(
        "平均价格",
        year_avg_price.round(2).values.tolist()
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(title="各年份平均价格变化趋势"),
        xaxis_opts=opts.AxisOpts(name="年份"),
        yaxis_opts=opts.AxisOpts(name="平均价格")
    )
)

line_year_price.render(str(OUTPUT_DIR / "year_avg_price.html"))


# 6. Top 10 热门车型柱状图
bar_top10_models = (
    Bar()
    .add_xaxis(top10_models.index.tolist())
    .add_yaxis("车辆数量", top10_models.values.tolist())
    .set_global_opts(
        title_opts=opts.TitleOpts(title="Top 10 热门车型"),
        xaxis_opts=opts.AxisOpts(name="车型"),
        yaxis_opts=opts.AxisOpts(name="数量")
    )
)

bar_top10_models.render(str(OUTPUT_DIR / "top10_models.html"))


print("-" * 50)
print("Pyecharts 图表生成完成！")
print("已生成 6 个 HTML 文件：")
print("1. brand_count.html")
print("2. brand_avg_price.html")
print("3. fuel_type_pie.html")
print("4. transmission_pie.html")
print("5. year_avg_price.html")
print("6. top10_models.html")


# =========================
# 任务 5：机器学习特征工程与数据集划分
# =========================

from sklearn.model_selection import train_test_split

print("-" * 50)
print("开始机器学习特征工程与数据集划分")

# 1. 选择用于预测价格的特征字段
feature_columns = ["year", "mileage", "tax", "mpg", "engineSize"]

X = cars[feature_columns]
y = cars["price"]

print("-" * 50)
print("特征字段：")
print(feature_columns)

print("-" * 50)
print("特征数据 X 前 5 行：")
print(X.head())

print("-" * 50)
print("目标变量 y 前 5 个：")
print(y.head())

# 2. 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("-" * 50)
print("训练集和测试集划分完成")

print("X_train 形状：", X_train.shape)
print("X_test 形状：", X_test.shape)
print("y_train 形状：", y_train.shape)
print("y_test 形状：", y_test.shape)

print("-" * 50)
print("机器学习特征工程与数据集划分完成！")


# =========================
# 任务 6：机器学习模型训练、预测与评估
# =========================

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

print("-" * 50)
print("开始机器学习模型训练、预测与评估")

# 1. 创建随机森林回归模型
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

# 2. 使用训练集训练模型
model.fit(X_train, y_train)

# 3. 使用测试集进行价格预测
y_pred = model.predict(X_test)

# 4. 计算模型评估指标
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("-" * 50)
print("模型评估结果：")
print("MAE 平均绝对误差：", round(mae, 2))
print("RMSE 均方根误差：", round(rmse, 2))
print("R2 决定系数：", round(r2, 4))

# 5. 输出特征重要性
feature_importance = pd.DataFrame({
    "feature": feature_columns,
    "importance": model.feature_importances_
}).sort_values("importance", ascending=False)

print("-" * 50)
print("特征重要性：")
print(feature_importance)

print("-" * 50)
print("机器学习模型训练、预测与评估完成！")

# =========================
# 项目结论输出
# =========================

print("-" * 50)
print("项目分析结论：")
print("1. Mercedes、Audi、BMW 的平均价格较高，体现出明显的品牌溢价。")
print("2. Ford 的样本数量最多，但平均价格相对较低，说明其二手车市场流通量较大。")
print("3. 车辆年份与价格呈正相关，年份越新的车辆平均价格通常越高。")
print("4. 行驶里程 mileage 与价格呈负相关，说明里程越高，车辆残值通常越低。")
print("5. 发动机尺寸 engineSize 与价格呈较强正相关，是影响价格的重要因素。")
print("6. Petrol 和 Diesel 是样本中最主要的燃油类型，Manual 是数量最多的变速箱类型。")
print("7. 随机森林模型可以较好地完成二手车价格预测，但由于当前只使用数值特征，后续可加入品牌、车型、燃油类型等类别特征进一步提升效果。")