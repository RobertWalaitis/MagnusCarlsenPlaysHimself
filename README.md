# Magnus Carlsen Plays Himself
Chess is meant to be played with 2 people. But what if you only had the records of all the games Magnus Carlsen has ever played? How would you play then? The dataset used is this one https://www.kaggle.com/datasets/zq1200/magnus-carlsen-complete-chess-games-20012022 found on Kaggle. This results in having 2191 games for white and 2123 for black. I split each of Magnus's games down to just his moves and what his color for that game was. Then I paired each possible combination of moves with black and white to make over 4.6 million games. After running through every possible game using the python chess library I found the following.
## The Results
Completed Games: 58  
Incomplete Games: 9185  
Invalid Games: 4642250  
Total Games: 4651493

This means that of those 4.6 Million games there are only 58 games that had checkmates in them. Incomplete games were logged when no checkmate was reached at the end of the moves given. Invalid games where logged when any game tried to make invalid moves or caused an error to flag. Only .0012% of games completed and .2% of games ended without an error. 

## Conclusion
The results show just how difficult it is to create a complete chess game by randomly combining moves from two different games, even when both players are using moves made by one of the greatest chess players of all time. Out of more than 4.6 million possible combinations, only 58 resulted in a checkmate, and only about 0.2% of the games were able to proceed without an invalid move.

This demonstrates that chess is much more than a collection of individually good moves. Each move depends heavily on the board position created by every move before it. A move that makes perfect sense in one game may be completely invalid in another because the pieces are in different positions.

Ultimately, this project explores how much context and coordination matter in chess. Even using thousands of real games played by Magnus Carlsen, combining his moves does not necessarily produce good or even playable games. In a way, Magnus Carlsen playing himself turns out to be much harder than simply having him play both sides.
### Want to use this yourself?
Go ahead and download the main.py, and change the variables: toFile to the file to store the game uci ; fromFile to the PGN file you are taking the games from; acceptableNames to a list of the players names who you want to take the moves from. Then run it and wait. For my 4 million games this took around 20 minutes.