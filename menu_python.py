
import streamlit as st
from twilio.rest import Client
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

st.title("📌 Menu-Driven Python Tasks Dashboard")

option = st.selectbox("Choose a Python Task", [
    "Send an Email",
    "Send an SMS (Twilio)",
    "Make a Phone Call (Twilio)",
    "Send WhatsApp Message",
    "Post on LinkedIn",
    "Post on Instagram"
   ])

if option == "Send an Email":
    st.subheader("📧 Send Email via Gmail (SMTP)")
    sender_email = st.text_input("Your Gmail")
    password = st.text_input("App Password", type="password")
    recipient = st.text_input("Recipient Email")
    subject = st.text_input("Subject")
    message = st.text_area("Message")

    if st.button("Send Email"):
        try:
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = recipient
            msg['Subject'] = subject
            msg.attach(MIMEText(message, 'plain'))

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, password)
            server.send_message(msg)
            server.quit()

            st.success("Email sent successfully!")
        except Exception as e:
            st.error(f"Failed to send email: {e}")

elif option == "Send an SMS (Twilio)":
    st.subheader("📩 Send SMS via Twilio")
    sid = st.text_input("Twilio SID")
    token = st.text_input("Auth Token", type="password")
    from_number = st.text_input("Twilio Number")
    to_number = st.text_input("Recipient Number")
    sms_text = st.text_area("Message")

    if st.button("Send SMS"):
        try:
            client = Client(sid, token)
            message = client.messages.create(
                body=sms_text,
                from_=from_number,
                to=to_number
            )
            st.success("SMS sent successfully!")
        except Exception as e:
            st.error(f"Failed to send SMS: {e}")

elif option == "Make a Phone Call (Twilio)":
    st.subheader("📞 Make Phone Call via Twilio")
    sid = st.text_input("Twilio SID")
    token = st.text_input("Auth Token", type="password")
    from_number = st.text_input("Twilio Number")
    to_number = st.text_input("Recipient Number")

    if st.button("Make Call"):
        try:
            client = Client(sid, token)
            call = client.calls.create(
                to=to_number,
                from_=from_number,
                twiml='<Response><Say>Hello! This is a test call from Python using Twilio.</Say></Response>'
            )
            st.success("Call initiated successfully!")
        except Exception as e:
            st.error(f"Failed to initiate call: {e}")

elif option == "Send WhatsApp Message":
    st.subheader("🟢 Send WhatsApp Message via Twilio")
    sid = st.text_input("Twilio SID")
    token = st.text_input("Auth Token", type="password")
    from_number = st.text_input("Twilio WhatsApp Number (e.g., 'whatsapp:+14155238886')")
    to_number = st.text_input("Recipient WhatsApp Number (e.g., 'whatsapp:+91xxxxxxxxxx')")
    msg = st.text_area("Message")

    if st.button("Send WhatsApp Message"):
        try:
            client = Client(sid, token)
            message = client.messages.create(
                body=msg,
                from_=from_number,
                to=to_number
            )
            st.success("WhatsApp message sent successfully!")
        except Exception as e:
            st.error(f"Failed to send WhatsApp message: {e}")

elif option == "Post on LinkedIn":
    st.info("🔗 Use LinkedIn API or third-party tools with access token and developer app.")
    st.warning("Note: LinkedIn API access requires business use case approval.")

elif option == "Post on Facebook":
    st.info("📘 Use Facebook Graph API to post using a Page access token.")
    st.warning("Note: Facebook App must be live and approved for public access.")

elif option == "Post on Instagram":
    st.info("📸 Instagram posting requires a connected Facebook Page and Business account.")
    st.warning("Use Graph API with Instagram Business credentials.")

elif option == "Post on Twitter (X)":
    st.info("🐦 Use Twitter API v2 with OAuth 2.0 Bearer Token or App keys.")
    st.warning("Apply for developer access at developer.twitter.com.")
