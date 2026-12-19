from turtle import Screen
from snakeclass import Snake
from food import Food
import time
window=Screen()
window.setup(width=600,height=600)
window.bgcolor('black')
window.title('snake game')
window.tracer(0)
sam=Snake()
food=Food()
window.listen()
window.onkey(sam.up,'Up')
window.onkey(sam.down,'Down')
window.onkey(sam.left,'Left')
window.onkey(sam.right,'Right')




game_on=True
while game_on:
    sam.move()
    window.update()
    time.sleep(0.1)
    if sam.turtle[-1].distance(food)<15:
        food.appear()
        sam.extend()


window.exitonclick()