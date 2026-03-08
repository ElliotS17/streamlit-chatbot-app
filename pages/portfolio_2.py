import streamlit as st
import google.generativeai as genai
import requests
import time
# This is for the AI-integrated text page
genai.configure(api_key=st.secrets["key"])
baseUrl = "https://officeapi.akashrajpurohit.com"

st.subheader("**Mifflin Mischief 😉**")
st.image("https://i1.wp.com/theclassicdad.com/wp-content/uploads/2018/07/TheOfficePranks-Jello.jpg?resize=730%2C470&ssl=1")
st.write("**Create some funny office pranks!**")
col1, col2 = st.columns(2, border=True)

# https://static1.moviewebimages.com/wordpress/wp-content/uploads/2023/01/the-office-original-size.jpg
char_list = ["stanley", "michael", "pam", "jim", "dwight", "kevin", "angela", "phyllis", "creed", "oscar", "ryan", "kelly", "andy", "toby"]
with col1:
    char1 = st.text_input("Enter your schemer:")
with col2:
    char2 = st.text_input("Enter your target:")

# need pictures for phyllis, oscar, ryan, and toby

with col1:
    if char1.lower() not in char_list and not char1 == "":
        st.write(char1.upper()[0:1] + char1[1:] + " is not a schemer! Choose a new schemer.")
with col2:
    if char2.lower() not in char_list and not char2 == "":
        st.write(char2.upper()[0:1] + char2[1:] + " is not relevant! Choose a new target.")

if char1.lower() == char2.lower() and not char1 == "":
    st.write("What is this tomfoolery?? The schemer cannot be the target.")


elif char1.lower() in char_list and char2.lower() in char_list:
    schemer = char1.upper()[0:1] + char1[1:]
    target = char2.upper()[0:1] + char2[1:]
    with col1:
        if schemer == "Pam":
            r = requests.get(baseUrl + "/quote/271")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif schemer == "Jim":
            r = requests.get(baseUrl + "/quote/284")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif schemer == "Michael":
            r = requests.get(baseUrl + "/quote/1")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif schemer == "Stanley":
            r = requests.get(baseUrl + "/quote/296")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif schemer == "Dwight":
            r = requests.get(baseUrl + "/quote/133")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif schemer == "Kevin":
            r = requests.get(baseUrl + "/quote/290")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif schemer == "Angela":
            r = requests.get(baseUrl + "/quote/279")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif schemer == "Creed":
            r = requests.get(baseUrl + "/quote/259")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif schemer == "Kelly":
            r = requests.get(baseUrl + "/quote/292")
            data = r.json()
            st.image(data["character_avatar_url"])    
        elif schemer == "Andy":
            r = requests.get(baseUrl + "/quote/280")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif schemer == "Phyllis":
            st.image("https://productplacementblog.com/wp-content/uploads/2019/06/HP-Monitor-Used-by-Phyllis-Smith-Phyllis-Vance-in-The-Office-2.jpg")
        elif schemer == "Ryan":
            st.image("https://static1.moviewebimages.com/wordpress/wp-content/uploads/2022/08/The-Office-Ryan-Howard.jpg")
        elif schemer == "Oscar":
            st.image("https://ocweekly.com/wp-content/uploads/2018/11/6587089_oscar.jpg")
        elif schemer == "Toby":
            st.image("https://www.looper.com/img/gallery/why-toby-flenderson-is-the-least-powerful-character-on-the-office/toby-flenderson-never-fights-back-1617112701.jpg")
    with col2:
        if target == "Pam":
            r = requests.get(baseUrl + "/quote/271")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif target == "Jim":
            r = requests.get(baseUrl + "/quote/284")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif target == "Michael":
            r = requests.get(baseUrl + "/quote/1")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif target == "Stanley":
            r = requests.get(baseUrl + "/quote/296")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif target == "Dwight":
            r = requests.get(baseUrl + "/quote/133")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif target == "Kevin":
            r = requests.get(baseUrl + "/quote/290")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif target == "Angela":
            r = requests.get(baseUrl + "/quote/279")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif target == "Creed":
            r = requests.get(baseUrl + "/quote/259")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif target == "Kelly":
            r = requests.get(baseUrl + "/quote/292")
            data = r.json()
            st.image(data["character_avatar_url"])    
        elif target == "Andy":
            r = requests.get(baseUrl + "/quote/280")
            data = r.json()
            st.image(data["character_avatar_url"])
        elif target == "Phyllis":
            st.image("https://productplacementblog.com/wp-content/uploads/2019/06/HP-Monitor-Used-by-Phyllis-Smith-Phyllis-Vance-in-The-Office-2.jpg")
        elif target == "Ryan":
            st.image("https://static1.moviewebimages.com/wordpress/wp-content/uploads/2022/08/The-Office-Ryan-Howard.jpg")
        elif target == "Oscar":
            st.image("https://ocweekly.com/wp-content/uploads/2018/11/6587089_oscar.jpg")
        elif target == "Toby":
            st.image("https://www.looper.com/img/gallery/why-toby-flenderson-is-the-least-powerful-character-on-the-office/toby-flenderson-never-fights-back-1617112701.jpg")
c = st.container(border=True)
c.write("Ready...set...")
model = genai.GenerativeModel("gemini-2.5-flash")
if c.button("Start scheming!"):
    st.write("▶️ About to call Gemini...")
    @st.cache_data
    def get_seasons():
        seasonsJSON = []
        for n in range(1,10):
            try:
                r = requests.get(f"{baseUrl}/season/{n}")
                data = r.json()
            except Exception as err:
                st.write(f'{err}')
                data = {}
            seasonsJSON.append(data)
            time.sleep(3)
        return seasonsJSON
    seasonsJSON = get_seasons()
    desc_list = []
    for season in seasonsJSON:
        try:
            for episode in season:
                desc_list.append(episode["description"])
        except Exception as err:
            st.write(f'{err}')
    response_1 = model.generate_content(f"Use {desc_list} to determine how much prank experience {schemer} has. Also, determine if {target} is an experienced victim of pranks based on {desc_list}. If {schemer} is involved in at least 5 michievous acts aiming to trick another person, their skill level should be high. If {target} has been pranked at least 5 times, their skill level should be high. Do not show analysis; only show outcome of analysis with the following format: Schemer Skill Level: High, Medium, or Low (based on number of pranks {schemer} has committed) | Victim Experience Level: High, Medium or Low (based on number of pranks to which {target} was subject.") 
    response_2 = model.generate_content(f"Write a script about {schemer} playing a prank on {target} using {desc_list}. The script should have a word limit of 350 words.")
    st.write(response_1.text)
    st.write(response_2.text)
 
