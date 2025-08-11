from bs4 import BeautifulSoup
import lxml
s="index.html"
with open(s) as file:
  content=file.read()
soup=BeautifulSoup(content,'html.parser')
all_list=soup.find_all(name="li")
for kist in all_list:
  print(kist.get_text())

heading=soup.find(name="h1", id="name")
print(heading.get_text())