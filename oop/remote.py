
class RemoteController:
    def change_channel(self, channel):   
        print("Changing to", channel)

print("This line runs no matter what!")   # Top-level code


if __name__=="__main__":
 remote = RemoteController()
 remote.change_channel(5)


#  remote = RemoteController()
#  remote.change_channel(5)
# this code will run when you import other file 