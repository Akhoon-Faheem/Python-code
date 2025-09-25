# importing necessary modules
import urllib.request
import urllib.error
import ssl
import time
from bs4 import BeautifulSoup

# setting url and ssl
print('WELCOME TO JOB HUNT PROGRAM FOR IT PROFFESIONALS')
print('---------------------------------------------------------------------------------------------')
print()
print(' WE RECCOMEND YOU TO USE DEFAULT URL BY PRESSING Y IF U DO NOT HAVE PRIOR KNOWLEDGE:')
print()
INP = input('press y to use default url and n to use your own url: ')
inp =INP.strip().lower()
if inp == 'y':
    url ='https://www.timesjobs.com/candidate/job-search.html?searchType=Home_Search&from=submit&asKey=OFF&txtKeywords=&cboPresFuncArea=35'
if inp == 'n':
    url = input("Enter the url and press enter: ")
ctx = ssl.create_default_context()
ctx.check_hostname =False
ctx.verify_mode = ssl.CERT_NONE
req = urllib.request.Request(url, headers={'User-Agent' : 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:90.0) Gecko/20100101 Firefox/90.0'})

#your skils
your_skill = input('enter your skill with comma separated and at the end press enter: ')
your_skill = your_skill.lower()
your_skill= your_skill.replace(" ","")
your_skill = your_skill.split(',')
print(f'Your skills are : {your_skill}')
print( 'wait for few secs...')
count =0
time.sleep(5)
print()
#opening page
try:
    fhand = urllib.request.urlopen(req, context=ctx)
    page_data = fhand.read()
    
    #using soup for better
    soup = BeautifulSoup(page_data,'lxml')
   
    #itterater
    list_tag = soup.find_all('li',class_="clearfix job-bx wht-shd-bx")
    for tags in list_tag:
        Role = tags.find('header').find('h2').find('a').text.strip()
        lnk = tags.find('h3',class_="joblist-comp-name").text.strip()
        skills = tags.find('span',class_="srp-skills").text.replace(" ","").strip().split(",")
        date = tags.find("span",class_="sim-posted").text.strip()
        print()

        # matching of skills
        for elem in your_skill:
            if elem in skills:
                if count ==0:

                    print(f'''  ROLE IS : {Role.lower()}
                    COMPANY NAME: {lnk.lower()}
                    SKILLS REQUIRED: {skills}
                    DATE : {date.lower()}
                    -------------------------------------------------
            ''')
                count+=1
        count =0

except urllib.error.URLError as e:
    print(f'failed to connect {e.reason}')
except urllib.error.HTTPError as e:
    print(f"failed to process: {e.code} {e.reason}")
finally:
    print()
    print('-------------------------------------')
    print('script completed')
    print('###########FAHEEM AKHOON###################')
    