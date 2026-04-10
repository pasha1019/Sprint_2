class Movies:
    def __init__(self):  # create constructor
        self.movies = []  # initialize empty list

    def add_movie(self, movie):  # create method add_movie
        self.movies.append(movie)
        return self.movies


class Comedy(Movies): # create class Comedy => Movies
    def add_movie(self, movie):
        super().add_movie(movie)
        return f'Комедии: {self.movies}' # return result


class Drama(Movies): # create class Drama => Movies
    def add_movie(self, movie):
        super().add_movie(movie)
        return f'Драмы: {self.movies}' # return result


movie1 = Comedy()
print(movie1.add_movie('Большой куш'))
movie2 = Drama()
print(movie2.add_movie('Оружейный барон'))
