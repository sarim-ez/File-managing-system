import streamlit as st
from pathlib import Path

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="File Manager",
    page_icon="📁",
    layout="centered"
)

# ---------------- TITLE ----------------
st.title("📁 File Handling Manager")
st.caption("A simple Python + Streamlit project for managing files & folders")

st.divider()

# ---------------- SIDEBAR ----------------
st.sidebar.header("⚙️ Actions")

option = st.sidebar.radio(
    "Select Operation",
    [
        "📂 View Files & Folders",
        "📁 Create Folder",
        "✏️ Rename Folder",
        "🗑️ Delete Folder",
        "📄 Create File",
        "📖 Read File",
        "✍️ Update File",
        "❌ Delete File"
    ]
)

# ---------------- HELPERS ----------------
def show_items():
    p = Path(".")
    items = list(p.iterdir())
    if not items:
        st.info("No files or folders found")
    for item in items:
        if item.is_dir():
            st.write(f"📁 {item.name}")
        else:
            st.write(f"📄 {item.name}")

# ---------------- MAIN UI ----------------

if option == "📂 View Files & Folders":
    st.subheader("📂 Current Directory")
    show_items()

elif option == "📁 Create Folder":
    st.subheader("📁 Create New Folder")
    name = st.text_input("Folder name")
    if st.button("Create Folder", use_container_width=True):
        try:
            Path(name).mkdir()
            st.success("Folder created successfully")
        except Exception as e:
            st.error(e)

elif option == "✏️ Rename Folder":
    st.subheader("✏️ Rename Folder")
    old = st.text_input("Old folder name")
    new = st.text_input("New folder name")
    if st.button("Rename Folder", use_container_width=True):
        p = Path(old)
        if p.exists() and p.is_dir():
            p.rename(new)
            st.success("Folder renamed")
        else:
            st.error("Folder not found")

elif option == "🗑️ Delete Folder":
    st.subheader("🗑️ Delete Folder")
    name = st.text_input("Folder name")
    if st.button("Delete Folder", use_container_width=True):
        p = Path(name)
        if p.exists() and p.is_dir():
            p.rmdir()
            st.success("Folder deleted")
        else:
            st.error("Folder not found")

elif option == "📄 Create File":
    st.subheader("📄 Create File")
    name = st.text_input("File name (with extension)")
    data = st.text_area("Write content")
    if st.button("Create File", use_container_width=True):
        p = Path(name)
        if not p.exists():
            p.write_text(data)
            st.success("File created successfully")
        else:
            st.error("File already exists")

elif option == "📖 Read File":
    st.subheader("📖 Read File")
    name = st.text_input("File name")
    if st.button("Read File", use_container_width=True):
        p = Path(name)
        if p.exists() and p.is_file():
            st.code(p.read_text(), language="text")
        else:
            st.error("File not found")

elif option == "✍️ Update File":
    st.subheader("✍️ Update File (Overwrite)")
    name = st.text_input("File name")
    data = st.text_area("New content")
    if st.button("Update File", use_container_width=True):
        p = Path(name)
        if p.exists():
            p.write_text(data)
            st.success("File updated")
        else:
            st.error("File not found")

elif option == "❌ Delete File":
    st.subheader("❌ Delete File")
    name = st.text_input("File name")
    if st.button("Delete File", use_container_width=True):
        p = Path(name)
        if p.exists():
            p.unlink()
            st.success("File deleted")
        else:
            st.error("File not found")

st.divider()
st.caption("Built with Python 🐍 and Streamlit 🚀")
