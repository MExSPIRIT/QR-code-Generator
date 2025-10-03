import qrcode

#Taking UPI ID as Input

upi_id = input("Enter your UPI ID :")

#Payment UPI Format

#upi://pay?pa=<UPI_ID&pn=<NAME>&am=<AMOUNT>&cu=CURRENCY&tn=MESSAGE

#Defining Payment URL based on the UPI ID

phonepe_url = f'upi://pay?pa={upi_id}&pn=Recipent%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&pn=Recipent%20Name&mc=1234'
google_pay_url = f'upi://pay?pa={upi_id}&pn=Recipent%20Name&mc=1234'

#Create QR codes for each payment app

phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(google_pay_url)

#Save the QR codes as image files 

phonepe_qr.save("phonepe_qr.png")
paytm_qr.save("paytm_qr.png")
google_pay_qr.save("google_pay_qr.png")

#Display the QR Codes (you may need to install qr code pil/pillow library )

phonepe_qr.show()
paytm_qr.show()
google_pay_qr.show()

