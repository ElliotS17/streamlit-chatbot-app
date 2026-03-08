import streamlit as st
import requests
import pandas as pd

baseUrl = 'https://officeapi.akashrajpurohit.com/'

tab1, tab2 = st.tabs([":printer: Episode 'Fax'", ":speaking_head: Popular Quotes"])


with tab1:
    st.divider()
    st.image("https://image.tmdb.org/t/p/original/tlq1Pv1c0pm2YPnRqMsZYSJ4Tc4.png", width=710)
    st.image("https://www.pixelstalk.net/wp-content/uploads/2016/07/The-Office-HD-Background.jpg", width=700)

    st.subheader("Episode Summaries and Rating Graph")
        
    if "episodeList" not in st.session_state:
        st.session_state.episodeList = []
        
        
    season_num = st.number_input("Select a season:", min_value=1, max_value=9, step=1)
       
        
    if st.button("Get Episodes"):
        try:
            response = requests.get(f"{baseUrl}season/{season_num}")
            data = response.json()
        except Exception as e:
            st.error(f"Error occurred: {e}")
            data = []
        
            
        st.session_state.episodeList = []
        for episode in data:
            title = episode.get("title")
            rating = float(episode.get("imdbRating"))
            description = episode.get("description")
            st.session_state.episodeList.append((title, rating, description))
    
    if st.session_state.episodeList:
        st.divider()
        st.subheader(f"📘 Season {season_num} Episodes")
        for title, rating, description in st.session_state.episodeList:
            with st.container(border=True):
                st.markdown(f"**🎬 Title:** {title}")
                st.markdown(f"⭐ **Rating:** {rating}")
                with st.expander("📝 **Description**"):
                    st.markdown(description)
            st.write("---")
                
        
            
        min_rating = st.slider("Minimum IMDb Rating", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
            
        df = pd.DataFrame(st.session_state.episodeList, columns=["Title", "Rating", "Description"])
        df_filtered = df[df["Rating"] >= min_rating]
            
        if not df_filtered.empty:
            st.subheader("📊 Episode Ratings")
            st.bar_chart(df_filtered.set_index("Title")["Rating"])



with tab2:

    st.subheader(":rofl: The Office Quotes")
    st.image("https://parade.com/.image/t_share/MTkwNTgwODM0MDA4NTA4Mjg0/l-intro-1599689234-ftr.jpg")
    
    option = st.selectbox(
        "***Search by character:***",
        ("Michael", "Dwight", "Pam", "Jim", "Stanley", "Creed", "Andy", "Kelly", "Kevin", "Angela"),
        index=None,
        placeholder="Select a character...", 
    )
    st.write("You selected:", option)

    if option == "Michael":
        quote_num = st.selectbox(
            "Choose the quote id:",
            ("1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "28", "29", "30", "31", "32", "33", "34", "36", "37", "38", "40", "42", "43", "44", "45", "46", "47", "48", "51", "52", "54", "55", "57", "58", "59", "60" , "61", "63", "64", "65", "66", "67", "68", "69", "70", "71", "72", "73", "74", "75", "76", "77", "78", "79", "81", "82", "83", "84", "88", "89", "90", "91", "92", "94", "95", "96", "97", "99", "100", "101", "102", "103", "104", "105", "106", "107", "108", "109", "110", "111", "112", "113", "114", "118", "119", "120", "123", "125", "126", "127", "128", "130", "131"),
            placeholder="--Quote ID--",
        )
        st.write("You selected:", quote_num)
    

    elif option == "Dwight":
        quote_num = st.selectbox(
            "Choose the quote id:",
            ("132", "133", "134", "135", "136", "137", "138", "139", "140", "141", "142", "143", "144", "146", "147", "148", "151", "152", "153", "154", "156", "157", "158", "159", "160", "161", "162", "163", "164", "165", "166", "167", "168", "170", "171", "172", "173", "175", "176", "177", "179", "180", "181", "182", "184", "186", "189", "190", "191", "192", "194", "195", "196", "197", "199", "200", "201", "202", "204", "206", "207", "208", "209", "210", "211", "212", "213", "214", "216", "222", "223", "224", "225", "226", "227", "228", "229", "230", "231", "232", "235", "247", "249", "252", "253", "254", "255", "256", "257"),
            index=None,
            placeholder="--Quote ID--",
        )
        st.write("You selected:", quote_num)
    
    elif option == "Pam":
        quote_num = st.selectbox(
            "Choose the quote id:",
            ("271", "272", "273", "274", "275"),
            index=None,
            placeholder="--Quote ID--",
        )
        st.write("You selected:", quote_num)

    elif option == "Jim":
        quote_num = st.selectbox(
            "Choose the quote id:",
            ("283", "284", "285", "286", "287", "288", "289"),
            index=None,
            placeholder="--Quote ID--",
        )
        st.write("You selected:", quote_num)

    elif option == "Stanley":
        quote_num = st.selectbox(
            "Choose the quote id:",
            ("295", "296", "297", "298"),
            index=None,
            placeholder="--Quote ID--",
        )
        st.write("You selected:", quote_num)

    elif option == "Creed":
        quote_num = st.selectbox(
            "Choose the quote id:",
            ("258", "259", "260", "261", "262", "263", "264", "265", "266", "267", "268", "270"),
            index=None,
            placeholder="--Quote ID--",
        )
        st.write("You selected:", quote_num)

    if option == "Andy":
        quote_num = st.selectbox(
            "Choose the quote id:",
            ("280", "281", "282"),
            index=None,
            placeholder="--Quote ID--",
        )
        st.write("You selected:", quote_num)
        
    elif option == "Kelly":
        quote_num = st.selectbox(
            "Choose the quote id:",
            ("291", "292", "293", "294"),
            index=None,
            placeholder="--Quote ID--",
        )
        st.write("You selected:", quote_num)

    elif option == "Kevin":
        quote_num = st.selectbox(
            "Choose the quote id:",
            ("290"),
            index=None,
            placeholder="--Quote ID--",
        )
        st.write("You selected:", quote_num)

    elif option == "Angela":
        quote_num = st.selectbox(
            "Choose the quote id:",
            ("279"),
            index=None,
            placeholder="--Quote ID--",
        )
        st.write("You selected:", quote_num)
    
    if st.button("Get Quote"):
        try:
            r = requests.get(f"{baseUrl}quote/{int(quote_num)}")
            data = r.json()
            quote = data['quote']
            image_url = data['character_avatar_url']
            character = data['character']
            st.image(image_url, width=400)
            st.write(quote)
            st.caption(f"-{character}")
        except Exception as e:
            st.write(f'Error occurred: {e}')
            
    

    

        

    
