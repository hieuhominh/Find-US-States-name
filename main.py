from turtle import Turtle
import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("U.S States Games")
df = pd.read_csv("50_states.csv")
states = df["state"].tolist()

is_game_on = []

img = "blank_states_img.gif"
screen.addshape(img)

turtle.shape(img)

while len(is_game_on) < 50:
    user_guess = screen.textinput(title=f"{len(is_game_on)}/50 States Correct", 
                                  prompt="What's another state's name?").title()
    user_guess = user_guess.title()

    # if user_guess == "Exit":
    #     missing_states = []
    #     for state in states:
    #         if state not in is_game_on:
    #             missing_states.append(state)
    #     new_data = pd.DataFrame(missing_states)
    #     new_data.to_csv("missing_states.csv")
    #     break

    if user_guess == "Exit":
        missing_states = [state for state in states if state not in is_game_on]
        new_data = pd.DataFrame(missing_states)
        new_data.to_csv("missing_states.csv")
        break

    if user_guess in states:
        is_game_on.append(user_guess)
        t = Turtle()
        t.hideturtle()
        t.penup()
        state_data = df[df["state"] == user_guess]
        t.goto(int(state_data["x"].item()), int(state_data["y"].item()))
        t.write(user_guess)
