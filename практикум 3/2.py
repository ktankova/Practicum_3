time = int(input())
hours = time // 3600
minutes = (time % 3600) // 60
seconds = time % 60
print(hours,'часов', minutes, 'минут', seconds, "секунд")