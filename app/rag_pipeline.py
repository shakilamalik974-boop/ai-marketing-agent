from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM
import os
from dotenv import load_dotenv


load_dotenv()



# -------- Marketing Task Logic --------


def get_task_instruction(question):


    if "Facebook Ad Generator" in question:


        return """

Create a professional Facebook Ad.

Use this format:

1. Ad Headline
2. Primary Ad Text
3. Call To Action (CTA)
4. Target Audience
5. Ad Strategy Tips

Make it ready to use.

"""



    elif "Instagram Content Creator" in question:


        return """

Create Instagram content.

Use this format:

1. Caption
2. Reel Idea
3. Hashtags
4. Engagement Strategy
5. Posting Tips

"""



    elif "SEO Blog Writer" in question:


        return """

Create an SEO blog plan.

Use this format:

1. Blog Title
2. Target Keywords
3. Blog Outline
4. SEO Optimization Tips

"""



    elif "30-Day Content Calendar" in question:


        return """

Create a 30 day content calendar.

Format:

Day 1:
Content idea

Day 2:
Content idea

Continue with practical daily ideas.

"""



    elif "Email Campaign Writer" in question:


        return """

Create an email marketing campaign.

Use this format:

1. Email Subject
2. Email Body
3. CTA
4. Follow-up Strategy

"""



    else:


        return """

Create a complete marketing strategy.

Include:

1. Audience Analysis
2. Content Strategy
3. Promotion Ideas
4. Growth Tips

"""






def create_rag_chain():


    embeddings = HuggingFaceEmbeddings(

        model_name="sentence-transformers/all-MiniLM-L6-v2"

    )



    vectorstore = FAISS.load_local(

        "db",

        embeddings,

        allow_dangerous_deserialization=True

    )



    llm = OllamaLLM(

        model="llama3.2",

        temperature=0.2

    )



    return vectorstore, llm







def ask_question(question, chat_history=""):



    vectorstore, llm = create_rag_chain()





    docs_with_scores = vectorstore.similarity_search_with_score(

        question,

        k=2

    )





    print("\n🔎 Retrieved Documents:")



    docs = []



    for doc, score in docs_with_scores:



        print("\nScore:", score)


        print(
            "Source:",
            doc.metadata.get("source")
        )


        print(
            "Text:",
            doc.page_content[:300]
        )



        docs.append(doc)





    if not docs:


        return "I couldn't find this information in the uploaded documents."







    context = "\n\n".join(

        [

            doc.page_content

            for doc in docs

        ]

    )





    task_instruction = get_task_instruction(question)







    prompt = f"""


You are an expert AI Marketing Consultant.


Your role is to help businesses grow using digital marketing.



You specialize in:

- Social Media Marketing
- Facebook Ads
- Instagram Growth
- SEO
- Email Marketing
- Content Strategy
- Brand Growth
- Sales Strategy




Business Knowledge Base:


{context}





User Request:


{question}


Previous Conversation:
{chat_history}






Marketing Task Instructions:


{task_instruction}





Rules:

- Give practical marketing advice.
- Act like a professional agency consultant.
- Create ready-to-use content when required.
- Use headings and bullet points.
- Avoid generic answers.
- Keep answers actionable.
- Use previous conversation to understand follow-up questions.
- Remember business details from previous messages.





Marketing Consultant Response:


"""






    print("\n========== PROMPT ==========\n")

    print(prompt)







    response = llm.invoke(prompt)





    print("\n========== MODEL RESPONSE ==========\n")

    print(response)







    sources = "\n".join(

        set(

            [

                f"- {doc.metadata.get('source','Unknown')}"

                for doc in docs

            ]

        )

    )







    final_answer = f"""

{response}



📚 Sources:

{sources}

"""



    return final_answer











if __name__ == "__main__":



    while True:



        question = input(

            "\nAsk your question (type exit to stop): "

        )



        if question.lower() == "exit":


            break





        answer = ask_question(question)



        print("\nAnswer:\n")

        print(answer)