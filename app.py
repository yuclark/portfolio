import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Vince Clark Lanticse - Portfolio",
    page_icon="🧑‍💻",
    layout="wide"
)

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "Autobiography", "Skills", "Projects", "Hobbies / Contact"]
)

st.sidebar.write("---")
st.sidebar.write("Made for IT332 Streamlit Activity")

if page == "Home":
    col1, col2 = st.columns([1, 2])

    with col1:
        try:
            st.image("assets/profile.jpg", width=180)
        except:
            st.info("Add a file at: assets/profile.jpg")

    with col2:
        st.title("Vince Clark Lanticse")
        st.subheader("3rd Year BSIT Student • Cebu Institute of Technology - University")

        st.write(
            """
            I am a 3rd year college student taking up Bachelor of Science in Information Technology at
            Cebu Institute of Technology - University. I am mainly interested in **Cybersecurity** and
            **Software Engineering**, but I also enjoy learning about web development and basic networking.
            
            Right now I'm focusing on building simple projects that can help students in school and let me
            practice what I learn in class.
            """
        )

    st.write("---")

    st.header("Education")

    edu_col1, edu_col2 = st.columns(2)

    with edu_col1:
        st.write("**Elementary:**")
        st.write("• Mandaue City Central School")

        st.write("**High School:**")
        st.write("• Colegio de la Inmaculada Concepcion Mandaue")

    with edu_col2:
        st.write("**College:**")
        st.write("• Cebu Institute of Technology - University (CIT-U)")
        st.write("• 3rd Year – BSIT")

    st.write("---")

    st.header("Short Overview")
    st.write(
        """
        - Interested in Cybersecurity, Software Engineering, and backend logic  
        - Has experience creating small school projects for routing, games, and campus services  
        - Enjoys experimenting with new tools and improving existing ideas  
        """
    )

elif page == "Autobiography":
    st.title("Autobiography")

    st.write(
        """
        My name is **Vince Clark Lanticse**. I grew up in Mandaue City and studied my elementary years at
        Mandaue City Central School. For high school, I studied at **Colegio de la Inmaculada Concepcion Mandaue**,
        which helped me build my confidence and discipline as a student.

        Right now, I am a **3rd year BSIT student at Cebu Institute of Technology - University**. At first I was just
        interested in computers in general, but over time I became more curious about how software works underneath.
        This pushed me to explore topics like **Cybersecurity** and **Software Engineering**, because I want to understand
        not only how to build systems, but also how to protect them.
        """
    )

    st.write(
        """
        In school, most of my projects are related to solving simple, real-life problems around the campus, like
        finding jeepney routes or making it easier for students to buy school-related items. I like turning small ideas
        into working prototypes, even if they are not perfect yet, because I learn a lot from the process itself.
        """
    )

    st.write(
        """
        In the future, I want to work either as a **Software Engineer** or in the field of **Cybersecurity**.
        I want to continuously improve my skills, build more projects, and hopefully contribute to systems that
        are actually used by real people. For now, I’m focused on learning step-by-step, finishing my degree,
        and building a solid foundation in programming and IT.
        """
    )

elif page == "Skills":
    st.title("Skills")

    st.write("Here are some of my current skills and how confident I feel about them (self-rating):")

    skills = {
        "Java": 5,
        "Python": 5,
        "HTML / CSS": 8,
        "SQL": 4,
        "Basic Networking": 2
    }

    for skill_name, rating in skills.items():
        st.write(f"**{skill_name}** – {rating}/10")
        st.progress(int(rating * 10))

    st.write("---")

    st.subheader("Skill Summary (Table + Chart)")

    df_skills = pd.DataFrame({
        "Skill": list(skills.keys()),
        "Rating_over_10": list(skills.values())
    })

    col_table, col_chart = st.columns(2)

    with col_table:
        st.write("Simple skills table:")
        st.table(df_skills)

    with col_chart:
        st.write("Bar chart:")
        chart_data = df_skills.set_index("Skill")
        st.bar_chart(chart_data)

elif page == "Projects":
    st.title("Projects")

    st.write(
        """
        These are some of the projects I worked on for school activities and practice.
        They are not yet production level, but they helped me a lot in understanding how to build systems.
        """
    )

    project_filter = st.selectbox(
        "Select a project to highlight:",
        ["All", "WildRoute", "Tower Of Madness", "WildShoppers"]
    )

    if project_filter in ["All", "WildRoute"]:
        st.subheader("WildRoute")
        cols = st.columns([1, 2])
        with cols[0]:
            try:
                st.image("assets/wildroute.jpg")
            except:
                st.info("Add a file at: assets/wildroute.jpg")
        with cols[1]:
            st.write(
                """
                **Description:**  
                WildRoute lets CIT-U students know more about **routes**, **jeepneys to take**, and the
                **nearest school supplies** stores from the campus. The idea is to make it easier for new
                students or visitors to find their way around.
                
                **What I practiced here:**
                - Basic UI layout for information
                - Organizing data about routes and locations
                - Thinking about user experience for students
                """
            )

    st.write("---")

    if project_filter in ["All", "Tower Of Madness"]:
        st.subheader("Tower Of Madness")
        cols = st.columns([1, 2])
        with cols[0]:
            try:
                st.image("assets/tower.jpg")
            except:
                st.info("Add a file at: assets/tower.jpg")
        with cols[1]:
            st.write(
                """
                **Description:**  
                Tower Of Madness is an RPG game concept where the main character is trapped at the **highest floor**
                of a mysterious tower. The character needs to defeat jungle monsters and bosses as he goes down
                each level, with the goal of reaching the **1st floor** to escape.

                **What I practiced here:**
                - Basic game logic and flow
                - Storytelling and character progression
                - Simple combat and level mechanics (concept)
                """
            )

    st.write("---")

    if project_filter in ["All", "WildShoppers"]:
        st.subheader("WildShoppers (Project Manager Role)")
        cols = st.columns([1, 2])
        with cols[0]:
            try:
                st.image("assets/wildshoppers.jpg")
            except:
                st.info("Add a file at: assets/wildshoppers.jpg")
        with cols[1]:
            st.write(
                """
                **Description:**  
                WildShoppers is an app concept where students can **buy items inside the campus**, such as school
                merch and school supplies. They can **reserve items online** and then pay at the counter in person.

                I was the **Project Manager** for this app, so my role focused more on planning and coordination.

                **What I practiced here as Project Manager:**
                - Assigning tasks to teammates
                - Helping decide basic features and flow of the app
                - Communicating with members about deadlines and progress
                """
            )

elif page == "Hobbies / Contact":
    st.title("Hobbies and Contact")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Hobbies / Interests")

       
        st.write(
            """
            Outside of coding and school, I have a lot of hobbies that keep me busy and help me relax:
            
            - **Hot Wheels collector** – I enjoy collecting different models and designs  
            - **Anime figurine collector** – I like collecting figures from anime that I watch  
            - **Interested in perfumes** – I like learning about different scents and fragrances  
            - **Mobile games** – I play mobile games during my free time  
            - **Basketball** – I like playing basketball for fun and exercise  
            """
        )

    with col2:
        st.subheader("Contact Information")

        st.write("If you want to reach out to me, you can contact me here:")

        st.write("**Email:**")
        st.write("📧  lanticsev@gmail.com")

        st.write("---")

        st.write(
            """
            You can use this small form to send a simple message (for demo only, not connected to a real backend):
            """
        )

        name = st.text_input("Your name")
        message = st.text_area("Message")

        if st.button("Submit"):
            if name.strip() == "" or message.strip() == "":
                st.warning("Please fill in both fields before submitting.")
            else:
                st.success("Thank you! Your message has been recorded (locally in this app).")
                st.write("Preview:")
                st.write(f"**From:** {name}")
                st.write(f"**Message:** {message}")