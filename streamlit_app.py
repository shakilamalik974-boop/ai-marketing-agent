import streamlit as st
import requests
from app.vectorstore import create_vectorstore
import os

from pdf_generator import generate_pdf

from database import (
    create_table,
    save_campaign,
    get_campaigns,
    get_campaign_by_id,
    delete_campaign
)



st.set_page_config(
    page_title="AI Marketing Agent",
    page_icon="🤖",
    layout="wide"
)



create_table()





# -------- CSS --------


st.markdown(
"""
<style>


.main-title {

font-size:42px;
font-weight:700;
text-align:center;

}



.sub-title {

text-align:center;
font-size:18px;
color:gray;

}



.sidebar-section {

font-size:22px;
font-weight:700;

}



</style>

""",
unsafe_allow_html=True
)






# -------- Sidebar --------



st.sidebar.markdown(

"<div class='sidebar-section'>🤖 AI Marketing Agent</div>",

unsafe_allow_html=True

)



st.sidebar.write(

"Your AI powered marketing assistant"

)






# -------- Business Profile --------



st.sidebar.subheader(
"📊 Business Profile"
)



business_name = st.sidebar.text_input(
"Business Name"
)



business_type = st.sidebar.text_input(
"Business Type"
)



target_audience = st.sidebar.text_input(
"Target Audience"
)



goal = st.sidebar.selectbox(

"Main Goal",

[
"Increase Sales",
"Generate Leads",
"Grow Followers",
"Brand Awareness"
]

)







# -------- Marketing Task --------



marketing_mode = st.sidebar.selectbox(

"🚀 Marketing Task",

[

"General Marketing Strategy",

"Facebook Ad Generator",

"Instagram Content Creator",

"SEO Blog Writer",

"30-Day Content Calendar",

"Email Campaign Writer"

]

)







# -------- Campaign History --------


st.sidebar.subheader(
    "📜 Campaign History"
)



campaigns = get_campaigns()



if campaigns:


    for campaign in campaigns[:10]:


        col1, col2 = st.sidebar.columns([5,1])



        with col1:


            if st.button(

                f"📌 {campaign[1]} - {campaign[5]}",

                key=f"open_campaign_{campaign[0]}",

                use_container_width=True

            ):


                st.session_state["selected_campaign"] = campaign[0]





        with col2:


            if st.button(

                "🗑",

                key=f"delete_campaign_{campaign[0]}"

            ):


                delete_campaign(

                    campaign[0]

                )


                if "selected_campaign" in st.session_state:


                    if st.session_state["selected_campaign"] == campaign[0]:

                        del st.session_state["selected_campaign"]



                st.success(
                    "Campaign deleted"
                )


                st.rerun()



else:


    st.sidebar.info(
        "No campaigns yet"
    )






# -------- New Campaign --------



if st.sidebar.button(

    "➕ New Campaign",

    key="new_campaign_btn",

    use_container_width=True

):


    st.session_state.messages = []


    if "selected_campaign" in st.session_state:

        del st.session_state["selected_campaign"]


    st.rerun()












# -------- Knowledge Base --------



st.sidebar.subheader(
"📂 Knowledge Base"
)



docs_folder = "data/docs"



if not os.path.exists(docs_folder):

    os.makedirs(docs_folder)



files = os.listdir(docs_folder)



if files:


    for file in files:


        col1,col2 = st.sidebar.columns([4,1])



        with col1:

            st.write(
                f"📄 {file}"
            )



        with col2:


            if st.button(

                "🗑",

                key=file

            ):


                os.remove(

                    os.path.join(

                        docs_folder,

                        file

                    )

                )


                create_vectorstore()

                st.rerun()



else:


    st.sidebar.info(
        "No documents uploaded"
    )




    # -------- Upload Documents --------



uploaded_files = st.sidebar.file_uploader(

    "Upload PDF / TXT",

    type=["pdf","txt"],

    accept_multiple_files=True

)





if uploaded_files:


    for file in uploaded_files:


        file_path = os.path.join(

            docs_folder,

            file.name

        )


        with open(file_path,"wb") as f:


            f.write(

                file.getbuffer()

            )



    st.sidebar.success(

        "Documents uploaded"

    )




    if st.sidebar.button(

        "⚡ Build Knowledge Base"

    ):


        create_vectorstore()


        st.sidebar.success(

            "AI memory updated 🤖"

        )









# -------- Main UI --------



st.markdown(

    "<div class='main-title'>🤖 AI Marketing Agent</div>",

    unsafe_allow_html=True

)



st.markdown(

    "<div class='sub-title'>Your personal digital marketing consultant</div>",

    unsafe_allow_html=True

)






if "messages" not in st.session_state:

    st.session_state.messages = []






if st.button(

    "🧹 Clear Conversation"

):


    st.session_state.messages = []






for message in st.session_state.messages:


    with st.chat_message(

        message["role"]

    ):


        st.markdown(

            message["content"]

        )








# -------- Saved Campaign Viewer --------



if "selected_campaign" in st.session_state:


    campaign = get_campaign_by_id(

        st.session_state["selected_campaign"]

    )



    if campaign:


        st.subheader(

            "📂 Saved Campaign"

        )



        st.write(

            f"Business: {campaign[1]}"

        )



        st.write(

            f"Task: {campaign[5]}"

        )



        st.write(

            f"Created: {campaign[7]}"

        )



        st.divider()



        st.markdown(

            campaign[6]

        )






        pdf_file = generate_pdf(

            "saved_campaign_report.pdf",

            campaign[6],

            campaign[1],

            campaign[2],

            campaign[3],

            campaign[4],

            campaign[5]

        )





        with open(pdf_file,"rb") as file:


            st.download_button(

                "📄 Download Report",

                file,

                file_name="saved_campaign_report.pdf",

                mime="application/pdf"

            )






        if st.button(

            "🗑 Delete Campaign"

        ):


            delete_campaign(

                campaign[0]

            )



            del st.session_state["selected_campaign"]



            st.success(

                "Campaign deleted"

            )


            st.rerun()









# -------- Chat --------



question = st.chat_input(

    "Ask marketing strategy, content ideas, ads..."

)






if question:



    profile = f"""

Business Name:

{business_name}



Business Type:

{business_type}



Target Audience:

{target_audience}



Main Goal:

{goal}

"""






    chat_history = "\n".join(

        [

            f"{msg['role']}: {msg['content']}"

            for msg in st.session_state.messages

        ]

    )






    final_question = f"""

Marketing Task:

{marketing_mode}



Business Profile:

{profile}



Previous Conversation:

{chat_history}



Current User Request:

{question}

"""







    st.session_state.messages.append(

        {

            "role":"user",

            "content":question

        }

    )





    with st.chat_message("user"):


        st.markdown(question)







    response = requests.post(

        "http://127.0.0.1:8000/ask",

        json={

            "question": final_question

        }

    )







    if response.status_code == 200:


        answer = response.json()["answer"]



    else:


        answer = f"Backend Error: {response.text}"







    st.session_state.messages.append(

        {

            "role":"assistant",

            "content":answer

        }

    )






    save_campaign(

        business_name,

        business_type,

        target_audience,

        goal,

        marketing_mode,

        answer

    )







    with st.chat_message("assistant"):


        st.markdown(answer)





        pdf_file = generate_pdf(

            "marketing_report.pdf",

            answer,

            business_name,

            business_type,

            target_audience,

            goal,

            marketing_mode

        )





        with open(pdf_file,"rb") as file:


            st.download_button(

                label="📄 Download Marketing Report",

                data=file,

                file_name="marketing_report.pdf",

                mime="application/pdf"

            )