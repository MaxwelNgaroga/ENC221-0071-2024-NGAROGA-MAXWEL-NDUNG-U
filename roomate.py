class roomate:
    def __init__(self, name, age, height, traits, hobby, education):
        self.name = name
        self.age = age
        self.address= address
        self.university = university
        self.course = course
        self.favorite_food = favorite_food
        self.hobby = hobby
        self.favorite_movie = favorite_movie
        self.favorite_music = favorite_music


    def describe(self):
        print(f"--- roomate's Details: {self.name} ---")
        print(f"Name: {self.name}")
        print(f"Age: {self.age} years old")
        print(f"Address: {self.address})
        print(f"University: He studies at {self.university}.")
        print(f"Course: He is pursuing a course in {self.course}.")
        print(f"Favorite Food: His favorite food is {self.favorite_food}.")
        print(f"Hobby: His hobby is {self.hobby}.")
        print(f"Favorite Movie: His favorite movie is {self.favorite_movie}.")
        print(f"Favorite Music: He enjoys listening to {self.favorite_music}.")
        print("-" * (len(self.name) + 26))
my_roomate = roomate(
    name = "Tanjiro Kamado",
    age = 18,
    address = "He lives in Kamado Residence, Mt. Kumotori";
    university = "He studies in Demon Slayer Academy";
    course = "he is specializes in Breathing Techniques & Combat";
    favouriteFood = "his favourite food is Udon";
    hobbies = "In his free time he does Training, Helping Others, Sword Practice";
    favouriteMovie = "His favourite movie is Mugen Train";
    favouriteSong = "he loves listening to Gurenge";

)
my_roomate.describe()