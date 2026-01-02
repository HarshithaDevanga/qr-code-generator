import qrcode

# Your link
link = "https://harshithadevanga.lovable.app/"

# Create QR code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

qr.add_data(link)
qr.make(fit=True)

# Generate image
img = qr.make_image(fill_color="black", back_color="white")

# Save the QR code
img.save("website_qr.png")

print(" QR code generated as website_qr.png")
