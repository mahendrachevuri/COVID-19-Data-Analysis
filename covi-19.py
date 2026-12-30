import pandas as pd
import numpy as np

# visualization libraries
import matplotlib.pyplot as plt
import seaborn as sns

covid_data = pd.read_csv(r'C:\Users\mahen\Downloads\covid-19_data.csv')

covid_data['date'] = pd.to_datetime(
    covid_data['date'],
    format='%d-%m-%Y'
)

# Extract year and month from date
covid_data['year'] = covid_data['date'].dt.year
covid_data['month'] = covid_data['date'].dt.month

print(covid_data[['date', 'year', 'month']].head())


covid_data['year'] = covid_data['date'].dt.year

covid_data["average_cases"] = (
    covid_data["total_cases"] + covid_data["total_deaths"]
) / 2

covid_data["cases_avg"] = (
    covid_data["total_cases"] + covid_data["total_deaths"]) / 2

# print(covid_data.head())
# print(covid_data.info())
# print(covid_data.columns.tolist())

# Display first five records
# print("\nFirst 5 Records:")
# print(covid_data.head())

# Dataset shape
# print("\nDataset Shape:")
# print(covid_data.shape)

# Column information
# print("\nDataset Information:")
# print(covid_data.info())

# Statistical summary
# print("\nStatistical Summary:")
# print(covid_data.describe())

# Missing values
# print("\nMissing Values:")
# print(covid_data.isnull().sum())



# Check duplicate records
# duplicate_count = covid_data.duplicated().sum()
# print("Total Duplicate Records:", duplicate_count)

# remove duplicates
# covid_data = covid_data.drop_duplicates()
# print("Dataset Shape After Removing Duplicates:", covid_data.shape)

# check missing percentage
# missing_percentage = (
#     covid_data.isnull().sum() / len(covid_data)
# ) * 100

# missing_report = missing_percentage[missing_percentage > 0].sort_values(
#     ascending=False
# )

# print("Missing Values Percentage:")
# print(missing_report)

# verify data types
# print("Date Data Type:", covid_data['date'].dtype)


# check cleaning results
# print("Final Dataset Shape:", covid_data.shape)
# print("Total Duplicate Records:", covid_data.duplicated().sum())
# print("Total Missing Values:", covid_data.isnull().sum().sum())

# Extract year and month***********
# covid_data['year'] = covid_data['date'].dt.year
# covid_data['month'] = covid_data['date'].dt.month
# print(covid_data[['date', 'year', 'month']].head())

# Calculate death rate percentage***********
# covid_data['death_rate'] = np.where(
#     covid_data['total_cases'] > 0,
#     (covid_data['total_deaths'] / covid_data['total_cases']) * 100,
#     np.nan
# )

# print(covid_data[['location', 'date', 'total_cases',
#                   'total_deaths', 'death_rate']].head())

# Categorize daily new cases************
# covid_data['case_category'] = pd.cut(
#     covid_data['new_cases'],
#     bins=[-np.inf, 0, 1000, 10000, np.inf],
#     labels=['No New Cases', 'Low', 'Medium', 'High']
# )

# print(covid_data[['location', 'new_cases',
#                   'case_category']].head(10))


# calculate cases per 100,000 population***********
# covid_data['cases_per_100k'] = np.where(
#     covid_data['population'] > 0,
#     (covid_data['new_cases'] / covid_data['population']) * 100000,
#     np.nan
# )
# print(covid_data[['location', 'new_cases',
#                   'population', 'cases_per_100k']].head())


# country-wise total cases***********
# country_cases = (
#     covid_data.groupby('location')['total_cases']
#     .max()
#     .reset_index()
# )
# country_cases = country_cases.sort_values(
#     by='total_cases', ascending=False
# )

# print(country_cases.head(10))


# country wise total deaths*********
# country_deaths = (
#     covid_data.groupby('location')['total_deaths']
#     .max()
#     .reset_index()
# )

# country_deaths = country_deaths.sort_values(
#     by='total_deaths', ascending=False
# )

# print(country_deaths.head(10))


# country wise vaccination statistics*********
# country_vaccination = (
#     covid_data.groupby('location')
#     .agg(
#         population=('population', 'max'),
#         total_vaccinations=('total_vaccinations', 'max'),
#         people_vaccinated=('people_vaccinated', 'max'),
#         people_fully_vaccinated=('people_fully_vaccinated', 'max')
#     )
#     .reset_index()
# )

# country_vaccination = country_vaccination.sort_values(
#     by='people_vaccinated', ascending=False
# )

# print(country_vaccination.head(10))


# country wise daily cases statistics*********
# average_daily_cases = (
#     covid_data.groupby('location')['new_cases']
#     .mean()
#     .reset_index()
# )

# average_daily_cases.columns = ['location', 'average_daily_cases']

# average_daily_cases = average_daily_cases.sort_values(
#     by='average_daily_cases', ascending=False
# )

# print(average_daily_cases.head(10))

# combined total cases, deaths, and vaccinations statistics*********
# country_analysis = (
#     covid_data.groupby('location')
#     .agg(
#         total_cases=('total_cases', 'max'),
#         total_deaths=('total_deaths', 'max'),
#         total_vaccinations=('total_vaccinations', 'max'),
#         population=('population', 'max')
#     )
#     .reset_index()
# )

# country_analysis['death_rate'] = (
#     country_analysis['total_deaths'] /
#     country_analysis['total_cases']
# ) * 100

# country_analysis = country_analysis.sort_values(
#     by='total_cases', ascending=False
# )

# print(country_analysis.head(15))

# continent wise total cases************
# continent_cases = (
#     covid_data.groupby('continent')['total_cases']
#     .max()
#     .reset_index()
# )

# continent_cases = continent_cases.sort_values(
#     by='total_cases', ascending=False
# )

# print(continent_cases)

# continent wise total deaths************
# continent_deaths = (
#     covid_data.groupby('continent')['total_deaths']
#     .max()
#     .reset_index()
# )

# continent_deaths = continent_deaths.sort_values(
#     by='total_deaths', ascending=False
# )

# print(continent_deaths)

# continent wise total vaccinations************
# continent_vaccination = (
#     covid_data.groupby('continent')
#     .agg(
#         total_vaccinations=('total_vaccinations', 'max'),
#         people_vaccinated=('people_vaccinated', 'max'),
#         people_fully_vaccinated=('people_fully_vaccinated', 'max')
#     )
#     .reset_index()
# )

# print(continent_vaccination)

# combined total cases, deaths, and vaccinations statistics by continent*********
# continent_analysis = (
#     covid_data.groupby('continent')
#     .agg(
#         total_cases=('total_cases', 'max'),
#         total_deaths=('total_deaths', 'max'),
#         avg_daily_cases=('new_cases', 'mean'),
#         avg_daily_deaths=('new_deaths', 'mean')
#     )
#     .reset_index()
# )

# continent_analysis['death_rate'] = (
#     continent_analysis['total_deaths'] /
#     continent_analysis['total_cases']
# ) * 100

# print(continent_analysis)

# year wise total cases,death,and vaccinations statistics*********
# yearly_analysis = (
#     covid_data.groupby('year')
#     .agg(
#         total_cases=('new_cases', 'sum'),
#         total_deaths=('new_deaths', 'sum'),
#         new_vaccinations=('new_vaccinations', 'sum')
#     )
#     .reset_index()
# )

# print(yearly_analysis)

# monthly wise covid-19 statistics*********
# monthly_analysis = (
#     covid_data.groupby('month')
#     .agg(
#         total_cases=('new_cases', 'sum'),
#         total_deaths=('new_deaths', 'sum')
#     )
#     .reset_index()
# )


# print(monthly_analysis)

# find highest covid-19 casess*******
# highest_cases = covid_data.loc[
#     covid_data['new_cases'].idxmax()
# ]

# print("Highest Daily Cases:")
# print(highest_cases[['location', 'date', 'new_cases']])


# find highest covid-19 deaths*******
# highest_deaths = covid_data.loc[
#     covid_data['new_deaths'].idxmax()
# ]

# print("Highest Daily Deaths:")
# print(highest_deaths[['location', 'date', 'new_deaths']])

# Quaterly wise covid-19 statistics*********
# covid_data['quarter'] = covid_data['date'].dt.to_period('Q')

# quarterly_analysis = (
#     covid_data.groupby('quarter')
#     .agg(
#         total_cases=('new_cases', 'sum'),
#         total_deaths=('new_deaths', 'sum')
#     )
#     .reset_index()
# )

# print(quarterly_analysis)



# Preapare global covid-19 data for analysis*********
# Select global COVID-19 records
world_data = covid_data[covid_data['location'] == 'World'].copy()
country_data = covid_data[covid_data['continent'].notna()].copy()

# Extract valid daily case and death values
case_values = world_data['new_cases'].dropna().to_numpy()
death_values = world_data['new_deaths'].dropna().to_numpy()

# print("Global Data Shape:", world_data.shape)
# print("Valid Case Records:", len(case_values))
# print("Valid Death Records:", len(death_values))



# Remove negative revisions for daily case statistics
clean_cases = case_values[case_values >= 0]
clean_deaths = death_values[death_values >= 0]



# COVID-19 Cases Statistics************
# print("\nGLOBAL COVID-19 CASES STATISTICS")

# print("Mean Cases:", np.mean(clean_cases))
# print("Median Cases:", np.median(clean_cases))
# print("Standard Deviation:", np.std(clean_cases))
# print("Minimum Cases:", np.min(clean_cases))
# print("Maximum Cases:", np.max(clean_cases))

# print("25th Percentile:", np.percentile(clean_cases, 25))
# print("50th Percentile:", np.percentile(clean_cases, 50))
# print("75th Percentile:", np.percentile(clean_cases, 75))




# COVID-19 Deaths Statistics********
# print("\nGLOBAL COVID-19 DEATHS STATISTICS")

# print("Mean Deaths:", np.mean(clean_deaths))
# print("Median Deaths:", np.median(clean_deaths))
# print("Standard Deviation:", np.std(clean_deaths))
# print("Minimum Deaths:", np.min(clean_deaths))
# print("Maximum Deaths:", np.max(clean_deaths))




# 1.Global Daily COVID-19 Cases Trend***********

# world_data = world_data.sort_values('date')

# plt.figure(figsize=(14, 6))

# plt.plot(
#     world_data['date'],
#     world_data['new_cases'],
#     label='Daily New Cases'
# )

# plt.title('Global COVID-19 Daily Cases Trend', fontsize=16)
# plt.xlabel('Date', fontsize=12)
# plt.ylabel('New Cases', fontsize=12)

# plt.xticks(rotation=45)
# plt.grid(True, alpha=0.3)
# plt.legend()

# plt.tight_layout()
# plt.show()


# 2.Top 10 Countries with Highest COVID-19 Cases**********

# country_data = covid_data[covid_data['continent'].notna()].copy()

# top_10_cases = (
#     country_data.groupby('location')['total_cases']
#     .max()
#     .sort_values(ascending=False)
#     .head(10)
# )

# plt.figure(figsize=(12, 6))

# plt.bar(
#     top_10_cases.index,
#     top_10_cases.values
# )

# plt.title('Top 10 Countries by Total COVID-19 Cases', fontsize=16)
# plt.xlabel('Country', fontsize=12)
# plt.ylabel('Total Cases', fontsize=12)

# plt.xticks(rotation=45)
# plt.grid(axis='y', alpha=0.3)

# plt.tight_layout()
# plt.show()


# 3.Top 10 Countries with Highest COVID-19 Deaths***********

# top_10_deaths = (
#     country_data.groupby('location')['total_deaths']
#     .max()
#     .sort_values(ascending=False)
#     .head(10)
# )

# plt.figure(figsize=(12, 6))

# plt.bar(
#     top_10_deaths.index,
#     top_10_deaths.values
# )

# plt.title('Top 10 Countries by Total COVID-19 Deaths', fontsize=16)
# plt.xlabel('Country', fontsize=12)
# plt.ylabel('Total Deaths', fontsize=12)

# plt.xticks(rotation=45)
# plt.grid(axis='y', alpha=0.3)

# plt.tight_layout()
# plt.show()


# 4.Monthly Global COVID-19 Cases Trend******

# world_monthly = world_data.copy()

# world_monthly['month'] = world_monthly['date'].dt.month
# world_monthly['month_name'] = world_monthly['date'].dt.strftime('%b')

# monthly_cases = (
#     world_monthly.groupby(['month', 'month_name'])['new_cases']
#     .sum()
#     .reset_index()
#     .sort_values('month')
# )

# plt.figure(figsize=(12, 6))

# plt.bar(
#     monthly_cases['month_name'],
#     monthly_cases['new_cases']
# )

# plt.title('Monthly Global COVID-19 Cases', fontsize=16)
# plt.xlabel('Month', fontsize=12)
# plt.ylabel('Total New Cases', fontsize=12)

# plt.grid(axis='y', alpha=0.3)
# plt.tight_layout()
# plt.show()


# 5.Global COVID-19 Vaccination Progress**********

# world_vaccination = world_data.dropna(
#     subset=['people_vaccinated_per_hundred']
# ).sort_values('date')

# plt.figure(figsize=(14, 6))

# plt.plot(
#     world_vaccination['date'],
#     world_vaccination['people_vaccinated_per_hundred'],
#     label='People Vaccinated',
#     linewidth=2
# )

# plt.title('Global COVID-19 Vaccination Progress', fontsize=16)
# plt.xlabel('Date', fontsize=12)
# plt.ylabel('Population Vaccinated (%)', fontsize=12)

# plt.xticks(rotation=45)
# plt.grid(True, alpha=0.3)
# plt.legend()

# plt.tight_layout()
# plt.show()


# 6.Global COVID-19 Cases vs Deaths(scatter plot)**********

# scatter_data = world_data.dropna(
#     subset=['new_cases', 'new_deaths']
# )

# plt.figure(figsize=(10, 6))

# plt.scatter(
#     scatter_data['new_cases'],
#     scatter_data['new_deaths'],
#     alpha=0.5
# )

# plt.title('Global COVID-19 Cases vs Deaths', fontsize=16)
# plt.xlabel('Daily New Cases', fontsize=12)
# plt.ylabel('Daily New Deaths', fontsize=12)

# plt.grid(True, alpha=0.3)
# plt.tight_layout()
# plt.show()


# 7.COVID-19 Correlation Heatmap********

# correlation_columns = [
#     'total_cases',
#     'total_deaths',
#     'new_cases',
#     'new_deaths',
#     'people_vaccinated',
#     'people_fully_vaccinated',
#     'positive_rate',
#     'reproduction_rate'
# ]

# correlation_data = world_data[correlation_columns].corr()

# plt.figure(figsize=(12, 8))

# sns.heatmap(
#     correlation_data,
#     annot=True,
#     cmap='coolwarm',
#     fmt='.2f',
#     linewidths=0.5
# )

# plt.title('Global COVID-19 Correlation Heatmap', fontsize=16)
# plt.tight_layout()
# plt.show()


# 8.COVID-19 Death Rate Distribution***********

# death_rate_data = world_data[
#     (world_data['total_cases'] > 0) &
#     (world_data['total_deaths'].notna())
# ].copy()

# death_rate_data['death_rate'] = (
#     death_rate_data['total_deaths'] /
#     death_rate_data['total_cases']
# ) * 100

# plt.figure(figsize=(12, 6))

# sns.histplot(
#     death_rate_data['death_rate'].dropna(),
#     bins=40,
#     kde=True
# )

# plt.title('Global COVID-19 Death Rate Distribution', fontsize=16)
# plt.xlabel('Death Rate (%)', fontsize=12)
# plt.ylabel('Frequency', fontsize=12)

# plt.grid(axis='y', alpha=0.3)
# plt.tight_layout()
# plt.show()


# 9.Global Daily COVID-19 Cases Distribution*******

# daily_cases = world_data['new_cases'].dropna()
# daily_cases = daily_cases[daily_cases >= 0]

# plt.figure(figsize=(12, 6))

# sns.histplot(
#     daily_cases,
#     bins=50,
#     kde=True
# )

# plt.title('Distribution of Global Daily COVID-19 Cases', fontsize=16)
# plt.xlabel('Daily New Cases', fontsize=12)
# plt.ylabel('Frequency', fontsize=12)

# plt.grid(axis='y', alpha=0.3)
# plt.tight_layout()
# plt.show()


# 10. Global COVID-19 Vaccination Comparison*******

# vaccination_data = world_data.dropna(
#     subset=[
#         'people_vaccinated_per_hundred',
#         'people_fully_vaccinated_per_hundred'
#     ]
# ).sort_values('date')

# plt.figure(figsize=(14, 6))

# plt.plot(
#     vaccination_data['date'],
#     vaccination_data['people_vaccinated_per_hundred'],
#     label='At Least One Dose',
#     linewidth=2
# )

# plt.plot(
#     vaccination_data['date'],
#     vaccination_data['people_fully_vaccinated_per_hundred'],
#     label='Fully Vaccinated',
#     linewidth=2
# )

# plt.title('Global COVID-19 Vaccination Comparison', fontsize=16)
# plt.xlabel('Date', fontsize=12)
# plt.ylabel('Population Vaccinated (%)', fontsize=12)

# plt.xticks(rotation=45)
# plt.grid(True, alpha=0.3)
# plt.legend()

# plt.tight_layout()
# plt.show()


# 11.Top 10 Countries by Vaccination Coverage******

# latest_vaccination = (
#     country_data.dropna(subset=['people_fully_vaccinated_per_hundred'])
#     .sort_values('date')
#     .groupby('location')
#     .tail(1)
# )

# top_10_vaccination = (
#     latest_vaccination
#     .sort_values(
#         'people_fully_vaccinated_per_hundred',
#         ascending=False
#     )
#     .head(10)
# )

# plt.figure(figsize=(12, 6))

# plt.bar(
#     top_10_vaccination['location'],
#     top_10_vaccination['people_fully_vaccinated_per_hundred']
# )

# plt.title('Top 10 Locations by Full Vaccination Coverage', fontsize=16)
# plt.xlabel('Location', fontsize=12)
# plt.ylabel('Fully Vaccinated Population (%)', fontsize=12)

# plt.xticks(rotation=45)
# plt.grid(axis='y', alpha=0.3)

# plt.tight_layout()
# plt.show()


#12. Global COVID-19 Smoothed Cases Trend

# smoothed_data = world_data.dropna(
#     subset=['new_cases', 'new_cases_smoothed']
# ).sort_values('date')

# plt.figure(figsize=(14, 6))

# plt.plot(
#     smoothed_data['date'],
#     smoothed_data['new_cases'],
#     label='Daily New Cases',
#     alpha=0.35
# )

# plt.plot(
#     smoothed_data['date'],
#     smoothed_data['new_cases_smoothed'],
#     label='7-Day Average Cases',
#     linewidth=2
# )

# plt.title('Global COVID-19 Daily Cases vs 7-Day Average', fontsize=16)
# plt.xlabel('Date', fontsize=12)
# plt.ylabel('New Cases', fontsize=12)

# plt.xticks(rotation=45)
# plt.grid(True, alpha=0.3)
# plt.legend()

# plt.tight_layout()
# plt.show()



# COVID-19 Project Insights*********

# Latest Global Statistics----------
# latest_global = world_data.sort_values('date').iloc[-1]

# print("\n========== GLOBAL COVID-19 INSIGHTS ==========")

# print("Latest Available Date:", latest_global['date'])
# print("Total Global Cases:", latest_global['total_cases'])
# print("Total Global Deaths:", latest_global['total_deaths'])


# Highest Daily Global Cases-----------
# peak_cases = world_data.loc[world_data['new_cases'].idxmax()]

# print("\n========== PEAK DAILY CASES ==========")
# print("Date:", peak_cases['date'])
# print("Daily Cases:", peak_cases['new_cases'])


# Highest Daily Global Deaths-----------
# peak_deaths = world_data.loc[world_data['new_deaths'].idxmax()]

# print("\n========== PEAK DAILY DEATHS ==========")
# print("Date:", peak_deaths['date'])
# print("Daily Deaths:", peak_deaths['new_deaths'])



# Top 5 Locations by Total Cases---------
# top_locations = (
#     country_data.groupby('location')['total_cases']
#     .max()
#     .sort_values(ascending=False)
#     .head(5)
# )

# print("\n========== TOP 5 LOCATIONS BY CASES ==========")
# print(top_locations)



# Highest Vaccination Coverage----------
# latest_vaccination = (
#     country_data.dropna(
#         subset=['people_fully_vaccinated_per_hundred']
#     )
#     .sort_values('date')
#     .groupby('location')
#     .tail(1)
# )

# top_vaccinated = latest_vaccination.sort_values(
#     'people_fully_vaccinated_per_hundred',
#     ascending=False
# ).head(5)

# print("\n========== TOP 5 VACCINATION COVERAGE ==========")
# print(
#     top_vaccinated[
#         ['location', 'people_fully_vaccinated_per_hundred']
#     ]
# )



print("COVID dataset loaded successfully!")
print("Dataset Shape:", covid_data.shape)