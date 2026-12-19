# MagnusCarlsonPlaysHimself
Chess is meant to be played with 2 people. But what if you only had the records of all the games Magnus Carlson has ever played? How would you play then? The dataset used is this one https://www.kaggle.com/datasets/zq1200/magnus-carlsen-complete-chess-games-20012022 found on Kaggle. This results in having 2191 games for white and 2123 for black. I split each of Magnus's games down to just his moves and what his color for that game was. Then I paired each possible combination of moves with black and white to make over 4.6 million games. After running through every possible game using the python chess library I found the following.
## The Results
Completed Games: 58  
Incomplete Games: 9185  
Invalid Games: 4642250  
Total Games: 4651493

       
This means that of those 4.6 Million games there are only 58 games that had checkmates in them. Incomplete games were logged when no checkmate was reached at the end of the moves given. Invalid games where logged when any game tried to make invalid moves or caused an error to flag. Only .0012% of games completed and .2% of games ended without an error. 