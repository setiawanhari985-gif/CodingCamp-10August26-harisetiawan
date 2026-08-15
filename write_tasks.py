import sys
content = open(r"c:\Users\Rahasia\Desktop\CodingCamp-10Agustus26-harisetiawan\tasks_new.md", "r", encoding="utf-8").read()
open(r"c:\Users\Rahasia\Desktop\CodingCamp-10Agustus26-harisetiawan\.kiro\specs\todo-life-dashboard\tasks.md", "w", encoding="utf-8").write(content)
print("Done")
