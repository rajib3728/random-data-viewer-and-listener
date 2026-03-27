import os
if os.path.exists("data.csv"):
  os.remove("data.csv")
else:
  print("The file does not exist")