import random

current_agents = [
    "Astra", "Breach", "Brimstone", "Chamber", "Clove", 
    "Cypher", "Deadlock", "Fade", "Gekko", "Harbor", 
    "Iso", "Jett", "KAY/O", "Killjoy", "Neon", "Omen", 
    "Phoenix", "Raze", "Reyna", "Sage", "Skye", "Sova", 
    "Tejo", "Veto", "Viper", "Vyse", "Waylay", "Yoru"]


duelists = [
    "Iso",
    "Jett",
    "Neon",
    "Phoenix",
    "Raze",
    "Reyna",
    "Waylay",
    "Yoru"
]

controllers = [
    "Astra",
    "Brimstone",
    "Clove",
    "Harbor",
    "Omen",
    "Viper"
]

initiators = [
    "Breach",
    "Fade",
    "Gekko",
    "KAY/O",
    "Skye",
    "Sova",
    "Tejo"
]

sentinels = [
    "Chamber",
    "Cypher",
    "Deadlock",
    "Killjoy",
    "Sage",
    "Veto",
    "Vyse"
]




def choose_agent(agent_class):
    valid_agents = [agent for agent in current_agents if agent in agent_class]

    if not valid_agents:
        return "No agents available!"

    return random.choice(valid_agents)


def generate():
    print("==============================")
    print("Welcome to Valorant agent chooser")
    print("Type Y to continue, or type the name of the agent you dont have to remove it from the generator!")
    print("Make sure to capitalize the agent's name")
    input_given = input()

    while True:

        
        if str(input_given) == "Y":
            print("choose an option by typing the number:")
            print("1- duelist")
            print("2- controller")
            print("3- sentinel")
            print("4- initiator")
            print("5- random")
            option_selected = input()
            choice_type = 0

            if option_selected == "1":
                choice_type = duelists


            elif option_selected == "2":
                choice_type = controllers


            elif option_selected == "3":
                choice_type = sentinels


            elif option_selected == "4":
                choice_type = initiators



            elif option_selected == "5":
                random_class_type = [duelists, controllers, sentinels, initiators]


                choice_type = random.choice(random_class_type)
            else:
                print(f"ERROR choice type is {choice_type}")

            print(f"your agent this match will be {choose_agent(choice_type)}!")
            print("thank you for using Valorant agent chooser! made by dony")
            break


        elif input_given in current_agents:
            current_agents.remove(input_given)
            print(f"you just removed {str(input_given)}! Type another agent to remove or type Y to generate an agent")
            print("Type S to see what agents you can play with")
            input_given = input()


        elif input_given == "S":
            print(", ".join(current_agents))
            input_given = input()

        else:
            print("Agent not found! try again")
            input_given = input()

generate()
print("press anything to quit!")
input()

    