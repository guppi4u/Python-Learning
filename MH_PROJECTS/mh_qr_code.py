"""
Write a program to generate a QR code based on user input, such as text or a
URL. The QR code should be saved as an image file that can be scanned with a
smartphone.
"""

import qrcode
from datetime import datetime

def generate_qr_code():

    """
    Generates a QR code from the given text or URL and saves it as a PNG image.
    """

    # this will create string of random letters and digits 
    # characters = string.ascii_letters + string.digits

    # generating random string 

    # random_str = " ".join(random.choices(characters,k=7))

    # generating time instance 

    now = datetime.now()

    
    # Format it into a clean string (Year-Month-Day_Hour-Minute-Second)
    timestamp= now.strftime("%Y-%m-%d_%H%M%S")

    user_data =input("Enter your text or url: ")
    file_name = input('Enter filename you want to save:')

    # create image
    qr_img = qrcode.make(user_data)
    # save .png file 
    qr_img.save(file_name+"-"+timestamp+".png")


 

generate_qr_code()





