
# Jacoby Johnson
# IT 140 Module Six Milestone
# Simplified Dragon Text Game

# A dictionary linking each room to its available exits.
rooms = {
    'Great Hall': {'south': 'Bedroom'},
    'Bedroom': {'north': 'Great Hall', 'east': 'Cellar'},
    'Cellar': {'west': 'Bedroom'}
}

# Set the player's starting room.
current_room = 'Great Hall'

# Display game instructions.
print("Welcome to the Simplified Dragon Text Game!")
print("Move commands: go north, go south, go east, go west")
print("Enter 'exit' to end the game.")

# Continue gameplay until the player enters the exit room.
while current_room != 'exit':

    # Display the player's current location.
    print("\nYou are in the", current_room)

    # Prompt the player for a command.
    command = input("Enter your command: ").strip().lower()

    # Check if the player wants to exit.
    if command == 'exit':
        current_room = 'exit'

    # Check if the player entered a movement command.
    elif command.startswith('go '):
        direction = command[3:].strip()

        # Validate the direction using the room dictionary.
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You cannot go that way.")

    # Handle invalid commands.
    else:
        print("Invalid command. Please try again.")

# Display a message when the game ends.
print("Thank you for playing!")
