import qrcode
from qrcode.image.svg import SvgPathImage

# 1. Solicitar el enlace al usuario
url = input("Ingresa el enlace para generar el QR: ")

# 2. Configurar el generador de QR
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=20,
    border=2,
)

# 3. Añadir datos al QR
qr.add_data(url)
qr.make(fit=True)

# 4. Generar imagen SVG
img = qr.make_image(image_factory=SvgPathImage, fill_color="black", back_color="white")

# 5. Guardar el archivo SVG
nombre_archivo = "codigo_qr.svg"
img.save(nombre_archivo)

print(f"✅ QR generado exitosamente en: {nombre_archivo}")