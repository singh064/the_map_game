import turtle
import pandas

screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.title("INDIA MAP GAME")
image="image1.gif"
screen.addshape(image)
turtle.shape(image)


data=pandas.read_csv("india_states_coordinates.csv")
data=pandas.DataFrame(data)
states_name=data["state"].tolist()

guessed_states=[]
while len(guessed_states)!=len(data["state"]):
    answer_state = screen.textinput(title=f"{len(guessed_states)}/50 states correct", prompt="what is states name?").title()

    if answer_state == "Exit":
        learn = []
        for state in states_name:
            if state not in guessed_states:
                learn.append(state)
        data = pandas.DataFrame(learn)
        data.to_csv("learn.csv")
        break
    if answer_state in states_name:
        guessed_states.append(answer_state)
        t=turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data=data[data.state==answer_state]
        t.goto(state_data.x.item(),state_data.y.item())
        t.write(answer_state)

#
# # screen.exitonclick()
#
