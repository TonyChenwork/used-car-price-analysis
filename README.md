# Used Car Data Analysis and Price Prediction

This project is a Python data analysis and machine learning project based on a used car dataset. The dataset contains used car information from 8 brands, including Audi, BMW, Ford, Hyundai, Mercedes, Skoda, Toyota, and Volkswagen.

The goal of this project is to merge multiple CSV files, clean and analyze the data, create interactive visualizations, and build a machine learning model to predict used car prices.

## Project Features

* Merged 8 used car CSV datasets into one complete dataset
* Added a brand column for multi-brand analysis
* Performed data cleaning, including duplicate removal, field name normalization, model name trimming, and abnormal year filtering
* Analyzed brand distribution, average price, fuel type, transmission type, popular models, and price-related factors
* Created 6 interactive HTML charts using Pyecharts
* Built a Random Forest regression model to predict used car prices
* Evaluated the model using MAE, RMSE, and R² score
* Analyzed feature importance to understand key factors affecting car prices

## Dataset Fields

The dataset includes the following main fields:

* `model`: car model
* `year`: registration year
* `price`: used car price
* `transmission`: transmission type
* `mileage`: mileage
* `fuelType`: fuel type
* `tax`: road tax
* `mpg`: fuel consumption
* `engineSize`: engine size
* `brand`: car brand added during data processing

## Project Workflow

1. Load and merge 8 CSV files
2. Add brand labels to each dataset
3. Clean and preprocess the data
4. Perform exploratory data analysis
5. Generate interactive visualizations with Pyecharts
6. Select machine learning features and split the dataset
7. Train a Random Forest regression model
8. Evaluate prediction performance
9. Output analysis conclusions

## Visualizations

The project generates the following interactive HTML charts:

* `brand_count.html`: number of used cars by brand
* `brand_avg_price.html`: average price by brand
* `fuel_type_pie.html`: fuel type distribution
* `transmission_pie.html`: transmission type distribution
* `year_avg_price.html`: average price trend by year
* `top10_models.html`: top 10 most common car models

## Machine Learning Model

The project uses the following numerical features to predict used car prices:

* `year`
* `mileage`
* `tax`
* `mpg`
* `engineSize`

The target variable is:

* `price`

Model used:

* RandomForestRegressor

Evaluation results:

* MAE: about 2103.89
* RMSE: about 3359.96
* R²: about 0.8926

The model achieved a relatively good prediction performance using only numerical features. Future improvements could include encoding categorical features such as brand, model, fuel type, and transmission type.

## Key Findings

* Mercedes, Audi, and BMW have higher average prices, showing clear brand premium effects.
* Ford has the largest number of samples but a relatively lower average price.
* Newer cars generally have higher average prices.
* Mileage is negatively correlated with price, meaning cars with higher mileage usually have lower resale value.
* Engine size has a strong positive relationship with price.
* Petrol and Diesel are the most common fuel types in the dataset.
* Manual transmission is the most common transmission type.

## How to Run

Install required packages:

```bash
python -m pip install pandas pyecharts scikit-learn numpy
```

Run the project:

```bash
python main.py
```

After running the script, the cleaned dataset and interactive HTML charts will be generated in the project folder.

## Tech Stack

* Python
* Pandas
* Pyecharts
* Scikit-learn
* NumPy
* Random Forest Regression
