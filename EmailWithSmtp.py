#SINGLE AND BULK EMAIL\GMAIL SENDER WITH SMTP.......
import smtplib
import re
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def get_recipients():
    print("\n" + "-"*40)
    
    while True:
        try:
            count = int(input("How many people do you want to send email to? "))
            if count <= 0:
                print("Please enter a number greater than 0.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")
    
    recipients = []
    print(f"\nEnter {count} recipient email address(es):")
    
    for i in range(1, count + 1):
        while True:
            email = input(f"Recipient {i}: ").strip()
            if not email:
                print("Email cannot be empty!")
                continue
            if not validate_email(email):
                print("Invalid email format! Please enter a valid email address.")
                continue
            recipients.append(email)
            break
    
    return recipients

def main():
    print("\n" + "="*60)
    print("SINGLE AND BULK EMAIL\GMAIL SENDER")
    print("="*60)
    
    print("\nNOTE: Make sure you have:")
    print("1. Enabled 2-Step Verification in Google Account")
    print("2. Generated App Password from: https://myaccount.google.com/apppasswords")
    print("="*60)
    
    sender_email = input("\nEnter Your Gmail Address: ").strip()
    if not validate_email(sender_email):
        print("Invalid email format!")
        return
    
    app_password = input("Enter Your App Password: ").strip()
    if not app_password:
        print("App Password cannot be empty!")
        return
    
    recipients = get_recipients()
    
    subject = input("\nEnter Subject: ").strip()
    if not subject:
        print("Subject cannot be empty!")
        return
    
    message = input("Enter Message: ").strip()
    if not message:
        print("Message cannot be empty!")
        return
    
    print("\n" + "="*40)
    print("SUMMARY")
    print("="*40)
    print(f"From: {sender_email}")
    print(f"Total Recipients: {len(recipients)}")
    print("Recipients:")
    for i, email in enumerate(recipients, 1):
        print(f"  {i}. {email}")
    print(f"Subject: {subject}")
    print(f"Message: {message}")
    print("="*40)
    
    confirm = input("\nSend email to all recipients? (y/n): ").strip().lower()
    if confirm != 'y':
        print("Cancelled!")
        return
    
    success_count = 0
    failed_emails = []
    
    try:
        print("\nConnecting to Gmail SMTP server...")
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        
        print("Authenticating...")
        server.login(sender_email, app_password)
        
        print("\nSending emails...")
        print("-"*40)
        
        for i, recipient in enumerate(recipients, 1):
            try:
                # Create a NEW message for each recipient
                msg = MIMEMultipart()
                msg['From'] = sender_email
                msg['To'] = recipient
                msg['Subject'] = subject
                msg.attach(MIMEText(message, 'plain'))
                
                print(f"({i}/{len(recipients)}) Sending to {recipient}...", end=" ")
                server.send_message(msg)
                print("✓ SUCCESS")
                success_count += 1
                time.sleep(0.5)  # Small delay to avoid rate limiting
                
            except smtplib.SMTPRecipientsRefused:
                print("✗ FAILED - Recipient refused")
                failed_emails.append(recipient)
                
            except smtplib.SMTPSenderRefused:
                print("✗ FAILED - Sender refused")
                failed_emails.append(recipient)
                
            except smtplib.SMTPDataError as e:
                print(f"✗ FAILED - Data error: {str(e)[:50]}")
                failed_emails.append(recipient)
                
            except Exception as e:
                print(f"✗ FAILED - {str(e)[:50]}")
                failed_emails.append(recipient)
        
        server.quit()
        
        print("-"*40)
        print("\n" + "="*40)
        print("BULK EMAIL SENDING COMPLETE!")
        print("="*40)
        print(f"Total Recipients: {len(recipients)}")
        print(f"Successfully Sent: {success_count}")
        print(f"Failed: {len(failed_emails)}")
        
        if failed_emails:
            print("\nFailed Recipients:")
            for email in failed_emails:
                print(f"  - {email}")
        
    except smtplib.SMTPAuthenticationError:
        print("\nAUTHENTICATION FAILED!")
        print("Please check:")
        print("- Your Gmail address is correct")
        print("- App Password is correct (not regular password)")
        print("- 2-Step Verification is enabled")
        print("- App Password was generated correctly")
        
    except smtplib.SMTPServerDisconnected:
        print("\nCONNECTION FAILED!")
        print("Check your internet connection.")
        
    except Exception as e:
        print(f"\nERROR: {e}")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()