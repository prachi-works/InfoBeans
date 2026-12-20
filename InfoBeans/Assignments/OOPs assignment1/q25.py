# 15. Write a Java program to create a class called "MusicLibrary" with a collection of songs and methods to add and remove songs, and to play a random song.

import random

class MusicLibrary:
    def __init__(self,songs):
        self.__songs=songs

    def add_songs(self,song):
        self.__songs.append(song)
        print('Song added successfuly')

    def remove_songs(self,song):
        if song in self.__songs:
            self.__songs.remove(song)
            print('Song remove successfuly')
        else:
            print('Song not found')

    def play_randomsong(self):
        if self.__songs:
            song=random.choice(self.__songs)
            print('Now playing:',song)
        else:
            print('No songs available')

m1=MusicLibrary(['Perfect','Believer','Animal','Memories'])
m1.add_songs('Faded')
m1.remove_songs('Animals')
m1.play_randomsong()


