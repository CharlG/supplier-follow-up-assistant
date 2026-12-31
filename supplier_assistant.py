#Objetivo: Generar correos profesionales en inglés o español para solicitar información sobre materiales, órdenes de compra y fechas de entrega.
#Objective: To draft professional emails in English or Spanish to request information regarding materials, purchase orders, and delivery dates.

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# Configuracion de la app
st.set_page_config(
    page_title="Supplier Follow-up Assistant"
    ,page_icon="📦"
)

st.title("📦 Supplier Follow-Up Assistant")

st.markdown(
    "Generate professional emails to request updates  "
    "on pending materials and purchase orders."
)

# Initialize email editor state
if "email_editor" not in st.session_state:
    st.session_state.email_editor = ""

if "generated_email" not in st.session_state:
    st.session_state.generated_email = ""

# Configuracion del modelo
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

# Formulario
with st. form("supplier_form"):

    supplier = st.text_input("Supplier Name")

    purchase_order = st.text_input("Purchase Order Number")

    materials = st.text_area("Materials Numbers", placeholder="put your purchase orders")

    request_type = st.selectbox(
        "Request Type",
        [
            "Request Delivery Status"
            ,"Confirm Expected Delivery Date"
            ,"Follow Up on Delayed Materials"
            ,"Request Additional Information"
        ]
    )

    language = st.selectbox(
        "Email Language",
        [
            "English"
            ,"German"
            ,"Portuguese"
            ,"Spanish"
        ]
    )

    tone = st.selectbox(
        "Email Tone",
        [
            "Professional"
            ,"Formal"
            ,"Urgent but Respectful"
            ,"Ñero"
        ]
    )

    generate = st.form_submit_button("Generate Email")

# Prompt Template
prompt = PromptTemplate(
    input_variables=[
        "supplier"
        ,"purchase_order"
        ,"materials"
        ,"request_type"
        ,"language"
        ,"tone"
    ],

    template = """
You are a professional business communication specialist with expertis in
supplier management, purchasing, and material delivery follow-up.

Your task is to generate professional emails requesting information about purchase orders
and material deliveries.

Supplier Information:

Supplier Name: {supplier}
Purchase Order: {purchase_order}
Material Numbers: {materials}
Request Type: {request_type}
Email Language: {language}
Email Tone: {tone}

Instructions:

1. Generate a clear and professional email subject.
2. Start with an appropriate business greeting.
3. Reference the purchase order number.
4. Include all provide material numbers.
5. Request the information related to the selected request type.
6. Maintain the selected professional tone.
7. Do not invent delivery dates or supplier commitments.
8. End with a professional closing.
9. Write the entire email in the selected language.
10. If German is selected, use formal business German.
11. If Portuguese is selected, use Brazilian Portuguese.
12. If Spanish is selected, use Mexican Spanish.
13. Do not mix languages in the email subject or body.
14. Keep the email concise, clear and professional.
15. If selected tone is "Ñero", write the entire email in colloquial Mexican Spanish.
16. Use playful expressions associated with Mexico City street slang, such as "que tranza", "carnal", "que onda", "echame la mano".
17. Keep the message understandable and avoid offensive or discriminatory language.
18. If "Ñero" is selected override the language selection and use Spanish.

Return only the email subject and email body.

"""
)

# Create LCEL chain

chain = prompt | llm

# Email generation
if generate:
    if not supplier or not purchase_order or not materials:
        st.warning(
            " Please complete the Supplier name, " \
            "Purchase Order number, and Material Numbers"
        )
    else:

        try:
            with st.spinner("Generating your email..."):
                
                response = chain.invoke({
                    "supplier": supplier
                    ,"purchase_order":purchase_order
                    ,"materials": materials
                    ,"request_type": request_type
                    ,"language": language
                    ,"tone": tone
                })

            #update editor with the new email
            st.session_state.email_editor = response.content

        except Exception as e:
            st.error(f"An error ocurred while generating the eamil: {e}")

# Editable email preview
if st.session_state.email_editor:
    st.subheader("Generated Email")
    st.text_area("Edit your email before copying", key="email_editor", height=350)

    st.markdown("### 📋 Copy Your Email")
    st.code(st.session_state.email_editor, language= None)

    st.caption("Click the copy icon in the upper-right corner " \
    "of the box above to copy your email.")

# Footer
st.divider()

st.caption(" Built with Python, LangChain & Streamlit | Create by Charlie G")