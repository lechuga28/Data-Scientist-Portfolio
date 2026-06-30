from cleaning import clean_data,load_data,save_processed
from analysis import salary_by_country,salary_by_experience,salary_by_job 
from visualization import plot_chart


PATH = "data/raw/ds_salaries.csv"

df = load_data(PATH)

print("Dataset cargado")

df = clean_data(df)

save_processed(df)

jobs = salary_by_job(df)

countries = salary_by_country(df)

experience = salary_by_experience(df)

plot_chart(
    jobs,
    "Salario por puesto",
    "jobs.png"
)

plot_chart(
    countries,
    "Salario por país",
    "country.png"
)

plot_chart(
    experience,
    "Salario por experiencia",
    "experience.png"
)

print("Proyecto terminado")