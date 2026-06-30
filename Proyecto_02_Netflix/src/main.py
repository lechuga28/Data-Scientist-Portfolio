from src.cleaning import clean_data,load_data,save_processed
from src.analysis import content_by_year,content_type,top_countries,top_genres
from src.visualization import create_chart


PATH = (
    "data/raw/netflix_titles.csv"
)


print("Cargando datos...")

df = load_data(PATH)

print("Limpiando...")

df = clean_data(df)

save_processed(df)


print("Analizando...")

create_chart(
    content_type(df),
    "Peliculas vs Series",
    "content_type.png"
)

create_chart(
    top_countries(df),
    "Top paises",
    "countries.png"
)

create_chart(
    top_genres(df),
    "Top generos",
    "genres.png"
)

create_chart(
    content_by_year(df),
    "Contenido por año",
    "years.png"
)


print("Proyecto terminado")