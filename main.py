import streamlit as st

# Setup Page Configuration
st.set_page_config(page_title="Rent Tracker - किराया ट्रैकर", layout="centered")

# Language Selector Sidebar
language = st.sidebar.radio("Select Language / भाषा चुनें", ["English", "हिंदी"])

if language == "English":
    st.title("🏢 Project Rent Portal")
    st.subheader("Private Worker Rent Status")
    st.info("⚠️ Note: Please check your project site details below. Rent is due on the 1st of every month.")
    
    # Select Worker Site
    site = st.selectbox("Select Your Project Site:", ["Site A - Delhi Office", "Site B - Mumbai Project", "Site C - Bangalore Site"])
    
    # Mock Data for illustration based on Selection
    if site == "Site A - Delhi Office":
        st.error("Status: PENDING (₹15,000)")
        st.write("**Landlord Address for Cash:** 123 Main St, Near Metro Station, Delhi")
        st.write("**Online Payment Details:** UPI ID: business@upi or Bank Account: 1234567890 (IFSC: HDFC0001)")
    elif site == "Site B - Mumbai Project":
        st.success("Status: PAID (₹20,000)")
        st.write("**Landlord Address for Cash:** 456 Park Road, Andheri West, Mumbai")
    else:
        st.error("Status: PENDING (₹18,000)")
        st.write("**Landlord Address for Cash:** 789 Tech Park Lane, Bangalore")

else:
    st.title("🏢 प्रोजेक्ट किराया पोर्टल")
    st.subheader("निजी कर्मचारी किराया स्थिति")
    st.info("⚠️ नोट: कृपया नीचे अपने प्रोजेक्ट साइट के विवरण की जांच करें। किराया हर महीने की 1 तारीख को देय है।")
    
    # Select Worker Site (Hindi)
    site = st.selectbox("अपने प्रोजेक्ट साइट का चयन करें:", ["साइट ए - दिल्ली कार्यालय", "साइट बी - मुंबई परियोजना", "साइट सी - बैंगलोर साइट"])
    
    # Mock Data based on selection (Hindi)
    if site == "साइट ए - दिल्ली कार्यालय":
        st.error("स्थिति: बाकी है (₹15,000)")
        st.write("**नकद के लिए मकान मालिक का पता:** 123 मेन सेंट, मेट्रो स्टेशन के पास, दिल्ली")
        st.write("**ऑनलाइन भुगतान विवरण:** UPI ID: business@upi या बैंक खाता: 1234567890 (IFSC: HDFC0001)")
    elif site == "साइट बी - मुंबई परियोजना":
        st.success("स्थिति: भुगतान हो गया (₹20,000)")
        st.write("**नकद के लिए मकान मालिक का पता:** 456 पार्क रोड, अंधेरी वेस्ट, मुंबई")
    else:
        st.error("स्थिति: बाकी है (₹18,000)")
        st.write("**नकद के लिए मकान मालिक का पता:** 789 टेक पार्क लेन, बैंगलोर")

# Shared Image Upload Option for Receipts
st.divider()
st.subheader("🧾 Upload Receipt / रसीद अपलोड करें")
uploaded_file = st.file_uploader("Upload payment screenshot or cash receipt photo / भुगतान का स्क्रीनशॉट या नकद रसीद की फोटो अपलोड करें", type=["jpg", "png", "jpeg"])
if uploaded_file is not None:
    st.success("Receipt uploaded successfully! / रसीद सफलतापूर्वक अपलोड हो गई!")
        
