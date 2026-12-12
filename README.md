# NArasi
## CISC-121 Queen's University

### Demonstration of NArasi
https://github.com/user-attachments/assets/d61496d0-e6fe-4421-a405-7409b31330f4

### Description
In NArasi, you play as Arivuththedan who is in a conversation with NArasi who explains and demonstrates the N-Queens algorithm. After the explanation,  NArasi challenges you to find the other solution to the 4-Queens problem.

In code, the program solves the 4-Queens problem, and stores the solutions and the moves to the first solution in two lists.
The list of moves have `+` and `-` to indicate adding and removing a queen, which is then used to simulate the explanation. The solutions and the `safe` function--which checks if a move is legal--is then used to give hints to the player.

### Screenshots of different parts of the game
#### Figure 1 & Figure 2: Part One (Greeting)
<img width="961" height="564" alt="Screenshot 2026-12-12 112512" src="https://github.com/user-attachments/assets/e1ea0ff3-b819-4129-b876-ec8662a2773d" />
<img width="961" height="564" alt="Screenshot 2026-12-12 112527" src="https://github.com/user-attachments/assets/8b93a40c-67fa-4186-b941-79db6da3bf45" />

#### Figure 3: Part Two (Explanation)
<img width="961" height="564" alt="Screenshot 2026-12-12 112544" src="https://github.com/user-attachments/assets/4c267b07-d08a-42f2-a0ab-1f02b426d620" />

#### Figure 4: Part Three (NArasi Finds a Solution)
<img width="961" height="564" alt="Screenshot 2026-12-12 112638" src="https://github.com/user-attachments/assets/e56e9b9a-68df-40e1-82e6-7c3ef72881ed" />

#### Figure 5: Part Four (Challenge)
<img width="961" height="564" alt="Screenshot 2026-12-12 112652" src="https://github.com/user-attachments/assets/134fc764-1312-40ed-adda-9eca8c4f4e88" />

#### Figure 6:  Part Five (Player Finds a Solution)
<img width="961" height="564" alt="Screenshot 2026-12-12 112733" src="https://github.com/user-attachments/assets/039847aa-71af-4e31-92b0-8fc93f88236a" />

#### Figure 7: Part Six (Ending)
<img width="961" height="564" alt="Screenshot 2026-12-12 112750" src="https://github.com/user-attachments/assets/d05ba09e-4664-477b-b9fa-130afc3d3a00" />

### Features
- Simulation of 4-Queens algorithm.
- Player interaction.
- Computer feedback.

### Language and libraries used
- Python
- Pygame-ce

### Guide
#### Perquisites
- Python 3
- Pygame-ce

#### Step 1: Download or Clone
- [This repository](https://github.com/h4Kir0/NArasi.git)

#### Step 2: Install dependencies
- `pip install -r requirments.txt`

#### Step 3: Run the game
- `python app.py`


#### Lessons Learned

In the process of developing this game, I have gained some foundational knowledge of how to use pygame-ce and spritesheets.

Furthermore, during testing, I have found some Instance where the player was able to win without finding the solution or the player was able to place a queen before the challenge started or in an illegal position. Most of the resolution was made by adding conditions that also checked which sentences were in use rather than only check for the current part. Moreover, the other problem was resolved by adding an optional **row** parameter to the function: `safe` as that function used the number of queens placed as the row of the next queen which is not possible when it is the player's turn as the list of queens were filled with `-1` to indicate an empty board for the function `placeQueens`.

##### Tests
The game was Alpha tested by the developer and Beta tested by another player.
The tests, mostly, consist of checking illegal moves and checking if the correct dialogues are displayed. The adaptability of the game also was test by increasing the global constant: `N`.

The game functioned perfectly with bigger `N`; with the explanation and gameplay changing accordingly. However, the **O(N!)** worst-case time complexity of solving the N-queens problem posed a problem when checking for `N` greater than 10, as solving took much greater time.

### Future Updates
In the future:
- I would like to make the challenge harder by including an option to change the `N`.
- Find a faster algorithm that is also followable by humans.

### Wins
I, particularly, found joy in the adaptability of the game; some minor changes to the dialogues and changing the `N` would make NArasi explain a different problem rather than 4-Queens, and the chess board and pieces scale accordingly without ever needing to scale them manually.

Furthermore, I found joy in using mathematics to attain said adaptability.

### Acknowledgements

- I am grateful to the artist: [5yvalia](https://itch.io/profile/5yvalia), who created the sprite used as NArasi. And furthermore grateful for the other sprites.
- I am grateful to the artist: [piixl](https://itch.io/profile/piiixl), who created the frame used for the dialogue box. 
- I am grateful to the artist: [BerryArray](https://itch.io/profile/berryarray), who created the chess pieces used in the game.
