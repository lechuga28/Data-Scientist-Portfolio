from cleaning import clean_data,load_data,save_data

from analysis import bottom_states,kpis,top_states

from visualization import chart


PATH = (
    "data/raw/mexico_data.csv"
)


print("Cargando...")

df = load_data(PATH)

print("Limpiando...")

df = clean_data(df)

save_data(df)


COLUMN = "Poblacion"

STATE = "Entidad"


top = (
    top_states(
        df,
        COLUMN
    )
)


bottom = (
    bottom_states(
        df,
        COLUMN
    )
)


chart(
    top,
    STATE,
    COLUMN,
    "Top poblacion",
    "top.png"
)


chart(
    bottom,
    STATE,
    COLUMN,
    "Bottom poblacion",
    "bottom.png"
)


info = (
    kpis(
        df,
        COLUMN
    )
)


print("\nKPIs")

print(info)

print("\nDashboard terminado")