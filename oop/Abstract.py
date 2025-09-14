class remotecontroller:

    def change_channel(self,channel):
        print("Remote controller: changing channel to", channel)


    def increase_volume(self, volume):
        print("Remote controller: increasing volume to", volume)


if __name__=="__main__":
    remote = remotecontroller()
    remote.change_channel(5)
    remote.increase_volume(10)        

