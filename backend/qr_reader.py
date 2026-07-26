# from pyzbar.pyzbar import decode
# from PIL import Image

# def read_qr(image_path):
#     try:
#         img = Image.open(image_path)

#         result = decode(img)

#         if len(result) == 0:
#             return None

#         qr_data = result[0].data.decode("utf-8")

#         return qr_data

#     except Exception as e:
#         print(e)
#         return None