# Seatwork 1
from pyscript import display, document


fullname = 'Amanda Gabrielle T. Gadia' #string
age1 = 15  # integer
height = 5.7  #float
countries_ = ['Barcelona', 'Spain', 'Sweden']
is_new_student = False
Dict_Wmeaning = {"color":"Pink", "car_brand":"Mercedes", "shoe_size":"8", "best_friend":"My_Dog_Gigi"}
Fav_Fruits = ('Apple', 'Banana', 'Pinapple', 'Strawberry', 'Blueberry')
Days_of_the_Week = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')


display(
    f"""
   ♡ ABOUT ME ♡

    My name is {fullname}. I am {age1} years old
    and {height} feet tall.I go to OB Montessori and I am {is_new_student}
    a new student. Some Countries I want to visit: {countries_}.Words that I find funny words: {Dict_Wmeaning}.My Favorite fruits: {Fav_Fruits}.Lastly the days of the week: {Days_of_the_Week}

    xoxo, peace out! ☆
    """,
    target="result"
)