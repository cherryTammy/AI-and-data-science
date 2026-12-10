class playlist:
    def __init__(self,name,genre):
       self.name=name
       self.genre=genre
       self.songs=[]
       print("playlist",self.name,self.genre,"is ready")
    def add_song(self,song):
        if song=="empty":
            print("song name cannot be empty")
        else:
            self.songs.append(song)
            print("song added")
    def remove_song(self,song):
        if song in self.songs:
            self.songs.remove(song)
            print("song removed")
        else:
            print("song not in playlist.")
    def display(self):
        number=1
        for song in self.songs:
            print(number.song)
            number=number+1
    def __del__(self):
        print(self.name,"has been deleted GOODBYE!")
my_playlist=playlist("christmass songs","Kpop")
while True:
    print("\n 1 add a song \n 2 remove a song \n 3 view song \n 4 delete and quit")
    choice=input("pick an option: ")
    if choice =="1" :
        my_playlist.add_song(input("song name: "))
    elif choice=="2":
        my_playlist.remove_song(input("song to remove: "))
    elif choice=="3":
        my_playlist.display()
    elif choice=="4":
        del my_playlist
        break
    else:
        print("invalid input")

        
            
            
        
        
        
            
        
       