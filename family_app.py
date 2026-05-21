import streamlit as st
import os
from PIL import Image
from datetime import datetime

def load_image_safely(base_path):
    for ext in ['.jpg', '.png', '.jpeg', '.JPG', '.PNG']:
        full_path = base_path + ext
        if os.path.exists(full_path):
            return Image.open(full_path)
    if os.path.exists(base_path):
        try: return Image.open(base_path)
        except: pass
    return None

st.set_page_config(page_title="Айзат & Мен ❤️", page_icon="💖", layout="centered")

st.sidebar.title("💖 БАШКЫ МЕНЮ")
page = st.sidebar.radio("Бөлүмдөрдү кыдыруу:", ["Биздин Сүйүү Баяныбыз 👩‍❤️‍👨", "Айзат экөөбүздүн 1 жылыбыз 📅", "Менин Алтын Үй-бүлөм 🏡"])

img_dir = "."

if page == "Биздин Сүйүү Баяныбыз 👩‍❤️‍👨":
    st.title("💖 Айзат, сени менен өткөн ар бир күн — бакыт!")
    st.subheader("Жүрөгүмдүн ээсине арналган эң таттуу баракча ✨")
    st.markdown("---")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        image1 = load_image_safely(os.path.join(img_dir, "love1"))
        if image1:
            st.image(image1, caption="Менин сулуум Айзат 🥰", use_column_width=True)
        else:
            st.warning("📷 'love1' сүрөтү табылган жок. Папкада 'love1.jpg' бар экенин текшериңиз.")
            
    with col2:
        st.write("#### ✨ Алтыным Айзат...")
        st.write("""
        Бул дүйнөдө мага берилген эң чоң бакыт — сенин жылуу кучагың, мээримдүү карашың жана мага болгон ишеничиң. 
        Жанымда ар дайым ушундай жаркырап, күлүп-жайнап жүрө бер. Сенин ар бир күлүп койгонуң мага дүйнөдөгү эң чоң күчтү берет.
        
        *Сен менин өтмүшүм, бүгүнкүм жана келечегимсиң...* ❤️
        """)
        st.info("🌹 **Сага болгон убадам:** Сени ар дайым коргоп, сыйлап жана бактылуу кылууга болгон күчүмдү жумшайм!")

    st.markdown("---")
    st.subheader("📸 Биздин бактылуу көз ирмемдер:")
    image2 = load_image_safely(os.path.join(img_dir, "love2"))
    if image2:
        st.image(image2, caption="Жүзүңдөн күлкү кетпесинчи жаным 💞", width=500)

elif page == "Айзат экөөбүздүн 1 жылыбыз 📅":
    st.title("📅 Жүрөккө жазылган өзгөчө даталар")
    st.markdown("---")
    
    start_date = datetime(2025, 5, 25) 
    current_date = datetime.now()
    days_together = (current_date - start_date).days
    
    st.subheader("💞 Айзат экөөбүз бирге өткөргөн күндөр:")
    st.markdown(f"<h1 style='text-align: center; color: #ff4b4b;'>❤️ {days_together} КҮН ❤️</h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align: center; font-size: 20px; font-weight: bold;'>✨ 25-май биздин бирге болгонубузга туптуура 1 ЖЫЛ толот! ✨</p>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align: center;'>Буйруса, алдыда бизди дагы талай-талай бактылуу жылдар күтүп турат, жаным. 🥰</p>", unsafe_allow_html=True)
    
    st.markdown("---")
    st.subheader("📜 Биздин маанилүү тарыхыбыз:")
    st.write("📌 **25-май 2025-жыл:** Айзат менен алгачкы ирет таанышкан, жашоомду өзгөрткөн эң сонун күн...")
    st.write("📌 **Алгачкы таттуу сөздөр:** Сенин ар бир жазган билдирүүң мага өзгөчө кубаныч тартуулаган убакыттар...")
    st.write("📌 **25-май 2026-жыл:** Биздин алгачкы чоң майрамыбыз — Сүйүүбүздүн 1 жылдыгы! 🥂🎉")

elif page == "Менин Үй-бүлөм 🏡":
    st.title("🏡 Менин Алтын Чебим — Үй-бүлөм")
    st.write("### Үй-бүлө — бул сүйүү башталган жана эч качан бүтпөгөн жалгыз жай.")
    st.markdown("---")
    
    image3 = load_image_safely(os.path.join(img_dir, "family"))
    if image3:
        st.image(image3, caption="Менин үй-бүлөм! 👨‍👩‍👧‍👦", use_column_width=True)
    else:
        st.info("📷 Бул жерге 'C:\\my_family\\family.jpg' деген ат менен үй-бүлөлүк сулуу сүрөтүңүздү салсаңыз, ушул жерге чыгат.")
        
    st.write("""
    💌 **Ыраазычылык сөз:**
    Мени ушул даражага жеткирип, ар дайым колдоп келген кымбаттуу ата-энеме жана бир туугандарыма таазим этем. 
    Сиздердин амандыгыңыздар — менин эң чоң бактым. Кудайым үйүбүзгө ар дайым береке, тынчтык жана түбөлүктүү ынтымак берсин!
    """)

st.markdown("---")
st.caption("❤️ Айзатка арналган жүрөктөн чыккан жеке веб-баракча. 2026-жыл.")
