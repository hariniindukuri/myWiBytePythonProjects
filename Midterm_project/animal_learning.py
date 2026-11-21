#Create simple code where user can learn about animals and their characteristics
#Create a dictionary of animals and their characteristics
animals = {
    "Lion": "The lion is a large carnivorous feline that is native to Africa and parts of Asia. It is known for its strength, courage, and majestic appearance.",
    "Elephant": "The elephant is the largest land animal on Earth. It is known for its intelligence, social behavior, and long trunk, which it uses for various purposes such as feeding, drinking, and communication.",
    "Dolphin": "The dolphin is a highly intelligent marine mammal known for its playful behavior, acrobatics, and communication skills. Dolphins are social animals that live in groups called pods and are known for their friendly interactions with humans.",
    "Giraffe": "The giraffe is the tallest land animal, known for its long neck and legs. It is native to Africa and feeds primarily on leaves from tall trees. Giraffes have a unique pattern of spots on their skin, which helps them blend into their environment.",
    "Penguin": "The penguin is a flightless bird that is adapted to life in the water. Penguins are known for their distinctive black and white plumage, waddling gait, and excellent swimming abilities. They are found in the Southern Hemisphere, particularly in Antarctica.",
    "Koala": "The koala is a marsupial native to Australia. It is known for its tree-dwelling lifestyle, feeding primarily on eucalyptus leaves. Koalas have a distinctive appearance with their round, fluffy ears and large nose, and they are often associated with their cute and cuddly demeanor.",
    "Tiger": "The tiger is a large carnivorous feline native to Asia. It is known for its distinctive orange coat with black stripes, powerful build, and solitary nature. Tigers are apex predators and are considered endangered due to habitat loss and poaching.",
    "Kangaroo": "The kangaroo is a marsupial native to Australia. It is known for its powerful hind legs, which it uses for hopping, and its large tail, which provides balance. Kangaroos are herbivorous and primarily feed on grasses and leaves. They are social animals that live in groups called mobs.",
    "Panda": "The panda is a bear native to China, known for its distinctive black and white fur and its diet primarily consisting of bamboo. Pandas are considered a symbol of conservation efforts due to their endangered status. They are generally solitary animals and have a slow reproductive rate.",
    "Cheetah": "The cheetah is a large feline native to Africa and parts of Iran. It is known for its incredible speed, making it the fastest land animal. Cheetahs have a slender build, long legs, and distinctive black tear markings on their face. They are carnivorous and primarily hunt small to medium-sized ungulates."
}

#Pick one by random and display the animal and its characteristics
import random
animal, characteristics = random.choice(list(animals.items()))
print("Animal: ", animal)
print("Characteristics: ", characteristics)

#Ask user if they want to learn about another animal
#Also make sure that the same animal is not repeated in the next round
previous_animal = animal
while True:
    user_input = input("Do you want to learn about another animal? (yes/no): ")
    if user_input.lower() == 'yes':
        # Ensure the same animal is not selected again
        while True:
            animal, characteristics = random.choice(list(animals.items()))
            if animal != previous_animal:
                previous_animal = animal
                break
        print("Animal: ", animal)
        print("Characteristics: ", characteristics)
    elif user_input.lower() == 'no':
        print("Thank you for learning about animals!")
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
