import streamlit as std

#Title
std.title("Theo's Image Classification (Pets)")
std.markdown("-----")
std.header("Data Collection Section")
  
with std.form("data_form"):
    name =std.text_input("Enter your name here")
    age= std.slider("Select your age through the slide", min_value= 10, max_value=36)
    location= std.selectbox("Where do you reside?",["Ayeduase", "Boadi", "On-campus", " Kotei", "Bomso", "Kentikrono"])
    submission = std.form_submit_button("Click her to submit")
 
if submission:
    std.success("Data sent Successfully ")
    std.write(f"**name:**{name}")
    std.write(f"**age:**{age}")
    std.write(f"**location:**{location}")


std.header("Image Upload Section")
std.markdown("----")
 
uploaded_file= std.file_uploader(
    "Drag and drop file here or browse", type=["jpg", "jpeg","png"]
)

if uploaded_file is not None:
    std.image(uploaded_file, caption="Upload image here", use_column_width=True)
    std.success("Successfully uploaded Image")

    std.info(" Model prediction feature coming soon!")

