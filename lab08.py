import os
from neo4j import GraphDatabase
from neo4j.exceptions import AuthError, ServiceUnavailable


from dotenv import load_dotenv


load_dotenv(override=True)


NEO4J_URI = os.getenv("NEO4J_URI", "").strip()
NEO4J_USER = os.getenv("NEO4J_USER", "").strip()
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "").strip()
NEO4J_DATABASE = os.getenv("NEO4J_DATABASE", "").strip()


def create_user(driver, name: str, userId: str) -> None:
    query = """
    MERGE (u:User {userId: $userId})
    SET u.name = $name
    """
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            session.run(query, name=name, userId=userId)
    else:
        with driver.session() as session:
            session.run(query, name=name, userId=userId)


def create_movie(driver, title: str, movieId: int, year: int, plot: str) -> None:
    query = """
    MERGE (m:Movie {movieId: $movieId})
    SET m.title = $title,
        m.year = $year,
        m.plot = $plot
    """
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            session.run(query, title=title, movieId=movieId, year=year, plot=plot)
    else:
        with driver.session() as session:
            session.run(query, title=title, movieId=movieId, year=year, plot=plot)


def create_rated(driver, userId: str, movieId: int, rating: int, timestamp: int) -> None:
    query = """
    MATCH (u:User {userId: $userId})
    MATCH (m:Movie {movieId: $movieId})
    MERGE (u)-[r:RATED]->(m)
    SET r.rating = $rating,
        r.timestamp = $timestamp
    """
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            session.run(
                query,
                userId=userId,
                movieId=movieId,
                rating=rating,
                timestamp=timestamp,
            )
    else:
        with driver.session() as session:
            session.run(
                query,
                userId=userId,
                movieId=movieId,
                rating=rating,
                timestamp=timestamp,
            )


def create_person(
    driver,
    labels,
    name: str,
    tmdbId: int,
    born: str,
    died,
    bornIn: str,
    url: str,
    imdbId: int,
    bio: str,
    poster: str,
) -> None:
    labels_text = ":".join(labels)
    query = f"""
    MERGE (p:{labels_text} {{name: $name}})
    SET p.tmdbId = $tmdbId,
        p.born = $born,
        p.died = $died,
        p.bornIn = $bornIn,
        p.url = $url,
        p.imdbId = $imdbId,
        p.bio = $bio,
        p.poster = $poster
    """
    params = {
        "name": name,
        "tmdbId": tmdbId,
        "born": born,
        "died": died,
        "bornIn": bornIn,
        "url": url,
        "imdbId": imdbId,
        "bio": bio,
        "poster": poster,
    }
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            session.run(query, **params)
    else:
        with driver.session() as session:
            session.run(query, **params)


def create_movie_full(
    driver,
    title: str,
    tmdbId: int,
    released: str,
    imdbRating: float,
    movieId: int,
    year: int,
    imdbVotes: int,
    runtime: int,
    countries,
    revenue: int,
    url: str,
    budget: int,
    plot: str,
    poster: str,
    productionBudget: int,
    languages,
) -> None:
    query = """
    MERGE (m:Movie {movieId: $movieId})
    SET m.title = $title,
        m.tmdbId = $tmdbId,
        m.released = $released,
        m.imdbRating = $imdbRating,
        m.year = $year,
        m.imdbVotes = $imdbVotes,
        m.runtime = $runtime,
        m.countries = $countries,
        m.revenue = $revenue,
        m.url = $url,
        m.budget = $budget,
        m.plot = $plot,
        m.poster = $poster,
        m.productionBudget = $productionBudget,
        m.languages = $languages
    """
    params = {
        "title": title,
        "tmdbId": tmdbId,
        "released": released,
        "imdbRating": imdbRating,
        "movieId": movieId,
        "year": year,
        "imdbVotes": imdbVotes,
        "runtime": runtime,
        "countries": countries,
        "revenue": revenue,
        "url": url,
        "budget": budget,
        "plot": plot,
        "poster": poster,
        "productionBudget": productionBudget,
        "languages": languages,
    }
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            session.run(query, **params)
    else:
        with driver.session() as session:
            session.run(query, **params)


def create_genre(driver, name: str) -> None:
    query = """
    MERGE (g:Genre {name: $name})
    """
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            session.run(query, name=name)
    else:
        with driver.session() as session:
            session.run(query, name=name)


def create_acted_in(driver, person_name: str, movie_title: str, role: str) -> None:
    query = """
    MATCH (p:Person {name: $person_name})
    MATCH (m:Movie {title: $movie_title})
    MERGE (p)-[r:ACTED_IN]->(m)
    SET r.role = $role
    """
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            session.run(query, person_name=person_name, movie_title=movie_title, role=role)
    else:
        with driver.session() as session:
            session.run(query, person_name=person_name, movie_title=movie_title, role=role)


def create_directed(driver, person_name: str, movie_title: str, job: str) -> None:
    query = """
    MATCH (p:Person {name: $person_name})
    MATCH (m:Movie {title: $movie_title})
    MERGE (p)-[r:DIRECTED]->(m)
    SET r.job = $job
    """
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            session.run(query, person_name=person_name, movie_title=movie_title, job=job)
    else:
        with driver.session() as session:
            session.run(query, person_name=person_name, movie_title=movie_title, job=job)


def create_in_genre(driver, movie_title: str, genre_name: str) -> None:
    query = """
    MATCH (m:Movie {title: $movie_title})
    MATCH (g:Genre {name: $genre_name})
    MERGE (m)-[:IN_GENRE]->(g)
    """
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            session.run(query, movie_title=movie_title, genre_name=genre_name)
    else:
        with driver.session() as session:
            session.run(query, movie_title=movie_title, genre_name=genre_name)


def populate_full_graph(driver):
    # 3 personas con sus labels correspondientes
    create_person(driver, ["Person", "Actor", "Director"], "Christopher Nolan",
                  525, "1970-07-30", None, "London",
                  "https://themoviedb.org/person/525", 634,
                  "British-American director", "nolan.jpg")

    create_person(driver, ["Person", "Actor"], "Leonardo DiCaprio",
                  6193, "1974-11-11", None, "Los Angeles",
                  "https://themoviedb.org/person/6193", 138,
                  "American actor", "leo.jpg")

    create_person(driver, ["Person", "Director"], "Quentin Tarantino",
                  138, "1963-03-27", None, "Knoxville",
                  "https://themoviedb.org/person/138", 353,
                  "American filmmaker", "tarantino.jpg")

    # 1 sola película
    create_movie_full(driver, "Inception", 27205, "2010-07-16", 8.8,
                      27205, 2010, 1375666, 148, ["USA", "UK"],
                      2220000, "https://themoviedb.org/movie/27205",
                      836836967, "A thief who steals corporate secrets through dreams.",
                      "inception.jpg", 160000000, ["English", "Japanese"])

    # 1 solo género
    create_genre(driver, "Thriller")

    # Relaciones Person → Movie
    create_acted_in(driver, "Christopher Nolan", "Inception", "Director cameo")
    create_directed(driver, "Christopher Nolan", "Inception", "Director")
    create_acted_in(driver, "Leonardo DiCaprio", "Inception", "Dom Cobb")
    create_directed(driver, "Quentin Tarantino", "Inception", "Producer")

    # Genre
    create_in_genre(driver, "Inception", "Thriller")

    # 1 usuario con RATED (reutiliza create_user y create_rated del inciso 1)
    create_user(driver, "Ana Lopez", "u101")
    create_rated(driver, "u101", 27205, 5, 1700000000)

    print("Grafo inciso 4 creado correctamente")


def populate_simple_graph(driver) -> None:
    users = [
        {"name": "Ana Torres", "userId": "u001"},
        {"name": "Luis Mendoza", "userId": "u002"},
        {"name": "Carla Rivas", "userId": "u003"},
        {"name": "Diego Salazar", "userId": "u004"},
        {"name": "Mariana Paredes", "userId": "u005"},
    ]

    movies = [
        {
            "title": "The Matrix",
            "movieId": 1,
            "year": 1999,
            "plot": "A hacker descubre la verdadera naturaleza de su realidad.",
        },
        {
            "title": "Inception",
            "movieId": 2,
            "year": 2010,
            "plot": "Un equipo entra en los suenos para implantar una idea.",
        },
        {
            "title": "Interstellar",
            "movieId": 3,
            "year": 2014,
            "plot": "Astronautas viajan por un agujero de gusano para salvar a la humanidad.",
        },
        {
            "title": "The Dark Knight",
            "movieId": 4,
            "year": 2008,
            "plot": "Batman enfrenta al Joker mientras Gotham cae en el caos.",
        },
        {
            "title": "Parasite",
            "movieId": 5,
            "year": 2019,
            "plot": "Dos familias de clases opuestas quedan unidas por un engaño.",
        },
        {
            "title": "Toy Story",
            "movieId": 6,
            "year": 1995,
            "plot": "Los juguetes cobran vida cuando los humanos no los ven.",
        },
    ]

    ratings = [
        {"userId": "u001", "movieId": 1, "rating": 5, "timestamp": 1704067200},
        {"userId": "u001", "movieId": 3, "rating": 4, "timestamp": 1706745600},
        {"userId": "u001", "movieId": 5, "rating": 5, "timestamp": 1709251200},
        {"userId": "u002", "movieId": 2, "rating": 5, "timestamp": 1701388800},
        {"userId": "u002", "movieId": 4, "rating": 4, "timestamp": 1709251200},
        {"userId": "u003", "movieId": 3, "rating": 5, "timestamp": 1711929600},
        {"userId": "u003", "movieId": 6, "rating": 3, "timestamp": 1714521600},
        {"userId": "u004", "movieId": 1, "rating": 4, "timestamp": 1711929600},
        {"userId": "u004", "movieId": 5, "rating": 5, "timestamp": 1717200000},
        {"userId": "u005", "movieId": 2, "rating": 4, "timestamp": 1714521600},
        {"userId": "u005", "movieId": 6, "rating": 5, "timestamp": 1719792000},
    ]

    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            before = session.run(
                """
                MATCH (u:User) WITH count(u) AS users
                MATCH (m:Movie) WITH users, count(m) AS movies
                MATCH (:User)-[r:RATED]->(:Movie)
                RETURN users, movies, count(r) AS rated
                """
            ).single()
    else:
        with driver.session() as session:
            before = session.run(
                """
                MATCH (u:User) WITH count(u) AS users
                MATCH (m:Movie) WITH users, count(m) AS movies
                MATCH (:User)-[r:RATED]->(:Movie)
                RETURN users, movies, count(r) AS rated
                """
            ).single()

    for user in users:
        create_user(driver, user["name"], user["userId"])

    for movie in movies:
        create_movie(driver, movie["title"], movie["movieId"], movie["year"], movie["plot"])

    for rated in ratings:
        create_rated(
            driver,
            rated["userId"],
            rated["movieId"],
            rated["rating"],
            rated["timestamp"],
        )

    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            after = session.run(
                """
                MATCH (u:User) WITH count(u) AS users
                MATCH (m:Movie) WITH users, count(m) AS movies
                MATCH (:User)-[r:RATED]->(:Movie)
                RETURN users, movies, count(r) AS rated
                """
            ).single()
    else:
        with driver.session() as session:
            after = session.run(
                """
                MATCH (u:User) WITH count(u) AS users
                MATCH (m:Movie) WITH users, count(m) AS movies
                MATCH (:User)-[r:RATED]->(:Movie)
                RETURN users, movies, count(r) AS rated
                """
            ).single()

    if before == after:
        print("El grafo ya estaba poblado. No se duplicaron datos.")
    else:
        print("Grafo poblado correctamente sin duplicados.")


def find_user(driver, userId: str) -> None:
    query = """
    MATCH (u:User {userId: $userId})
    RETURN u.name AS name, u.userId AS userId
    """
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            record = session.run(query, userId=userId).single()
    else:
        with driver.session() as session:
            record = session.run(query, userId=userId).single()

    if record:
        print(f"Usuario encontrado -> name: {record['name']}, userId: {record['userId']}")
    else:
        print(f"Usuario no encontrado -> userId: {userId}")


def find_movie(driver, movieId: int) -> None:
    query = """
    MATCH (m:Movie {movieId: $movieId})
    RETURN m.title AS title, m.year AS year, m.plot AS plot
    """
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            record = session.run(query, movieId=movieId).single()
    else:
        with driver.session() as session:
            record = session.run(query, movieId=movieId).single()

    if record:
        print(
            f"Pelicula encontrada -> title: {record['title']}, year: {record['year']}, plot: {record['plot']}"
        )
    else:
        print(f"Pelicula no encontrada -> movieId: {movieId}")


def find_user_rated_movie(driver, userId: str, movieId: int) -> None:
    query = """
    MATCH (u:User {userId: $userId})-[r:RATED]->(m:Movie {movieId: $movieId})
    RETURN
        u.name AS userName,
        u.userId AS userId,
        m.title AS title,
        m.movieId AS movieId,
        r.rating AS rating,
        r.timestamp AS timestamp
    """
    if NEO4J_DATABASE:
        with driver.session(database=NEO4J_DATABASE) as session:
            record = session.run(query, userId=userId, movieId=movieId).single()
    else:
        with driver.session() as session:
            record = session.run(query, userId=userId, movieId=movieId).single()

    if record:
        print(
            "RATED encontrada -> "
            f"usuario: {record['userName']} ({record['userId']}), "
            f"pelicula: {record['title']} ({record['movieId']}), "
            f"rating: {record['rating']}, timestamp: {record['timestamp']}"
        )
    else:
        print(f"Relacion RATED no encontrada -> userId: {userId}, movieId: {movieId}")


def test_connection() -> None:
    if not NEO4J_URI or not NEO4J_USER or not NEO4J_PASSWORD:
        raise ValueError(
            "Faltan variables de entorno: NEO4J_URI, NEO4J_USER y/o NEO4J_PASSWORD"
        )

    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    try:
        driver.verify_connectivity()

        if NEO4J_DATABASE:
            with driver.session(database=NEO4J_DATABASE) as session:
                session.run("RETURN 1").single()
        else:
            with driver.session() as session:
                session.run("RETURN 1").single()
        print("Conexión exitosa")
    except AuthError as exc:
        raise RuntimeError(
            "Error de autenticacion. En Neo4j Aura el usuario suele ser 'neo4j'."
        ) from exc
    except ServiceUnavailable as exc:
        raise RuntimeError(
            "No se pudo obtener routing information. Revisa URI, conectividad y certificados TLS."
        ) from exc
    finally:
        driver.close()


if __name__ == "__main__":
    test_connection()
    if not NEO4J_URI or not NEO4J_USER or not NEO4J_PASSWORD:
        raise ValueError(
            "Faltan variables de entorno: NEO4J_URI, NEO4J_USER y/o NEO4J_PASSWORD"
        )

    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    try:
        populate_full_graph(driver)
        find_user(driver, "u101")
        find_movie(driver, 27205)
        find_user_rated_movie(driver, "u101", 27205)
    finally:
        driver.close()
