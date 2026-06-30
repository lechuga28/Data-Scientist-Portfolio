from cleaning import clean_data,load_data,save_processed
from analysis import accidents_hour,accidents_month,severity,top_states,weather
from visualization import create_chart


PATH = (
"data/raw/US_Accidents_March23.csv"
)

print(
"Cargando..."
)

df = load_data(PATH)

print(
"Limpiando..."
)

df = clean_data(df)

save_processed(df)


create_chart(
top_states(df),
"Estados con mas accidentes",
"states.png"
)

create_chart(
accidents_hour(df),
"Accidentes por hora",
"hours.png"
)

create_chart(
severity(df),
"Severidad",
"severity.png"
)

create_chart(
weather(df),
"Clima",
"weather.png"
)

create_chart(
accidents_month(df),
"Accidentes por mes",
"months.png"
)

print(
"Proyecto terminado"
)