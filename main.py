import random

def pick_ball_experiment():
    # defining our balls as lists
    balls = ['Blue', 'red', 'green']

    #flipping coins randomely

    result = random.choice(balls)

    pro = balls.count('red')/len(balls)
    print("Probability of picking red ball is:",pro)
    #checking if red ball waa pixked
    if result == 'red':
        return 'red ball was picked'
    else:
        return 'better luck next time'
res = pick_ball_experiment()
print(res)

