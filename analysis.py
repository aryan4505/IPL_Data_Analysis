import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Load Dataset

matches= pd.read_csv("data/matches.csv")
print("\nFIRST 5 ROWS OF DATASET")
print(matches.head())

#Dataset Information

print("\nDATASET INFO")
print(matches.info())

#Check Null Values

print("\nCHECK NULL VALUES")
print(matches.isnull().sum())

#Total Matches Played
total_matches= matches.shape[0]
print("\nTOTAL MATCHES PLAYED")
print(total_matches)


#Most Successful IPL Team

winning_team= matches['winner'].value_counts()

print("\nMost Successful IPL Team")
print(winning_team)

#Plot winning Teams

plt.figure(figsize=(12,6))

sns.barplot(
    x = winning_team.index,
    y = winning_team.values,
)
plt.xticks(rotation=90)

plt.title("Most Successful IPL Team")
plt.xlabel("Teams")
plt.ylabel("Wins")
plt.show()

#Toss Winner Analysis

toss_winner = matches["toss_winner"].value_counts()

print("\nTOSS WINNER ANALYSIS")
print(toss_winner)

#Teams winning after loss
matches['toss_win_match_win']= np.where(
    matches['toss_winner'] == matches['winner'],
    'Yes',
    'No'
)

toss_match_result = matches['toss_win_match_win'].value_counts()
print("\nDoes TOSS Impact Match Result?")
print(toss_match_result)

#Plot toss impact
plt.figure(figsize=(6,5))


plt.pie(
    toss_match_result.values,
    labels=toss_match_result.index,
    autopct='%1.1f%'
)

plt.title("TOSS Impact On Match Result")
plt.show()

#Top Player Of The Match Winners

top_players = matches['player_of_match'].value_counts().head(10)
print("\nTOP 10 PLAYER OF THE MATCH WINNERS")
print(top_players)

#Visualization

plt.figure(figsize=(12,6))

sns.barplot(
    x = top_players.index,
    y = top_players.values
)
plt.xticks(rotation=45)

plt.title("TOP PLAYER OF THE MATCH WINNERS")

plt.xlabel("Players")
plt.ylabel("Awards")
plt.show()

#Highest match win  by venue

top_venues= matches['top_venue'].value_counts().head(10)
print("\nTOP 10 VENUES")
print(top_venues)

#visualization

plt.figure(figsize=(12,6))
sns.barplot(
    x = top_venues.index,
    y = top_venues.values
)

plt.title("TOP IPL VENUE")
plt.xlabel("Match Hosted")
plt.ylabel("Venue")
plt.show()

print("\nPROJECT COMPLETED SUCCESSFULLY")