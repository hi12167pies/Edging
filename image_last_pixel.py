from PIL import Image

# Open the JPG file
img = Image.open('image.jpg')

width, height = img.size

#https://stackoverflow.com/questions/596216/formula-to-determine-perceived-brightness-of-rgb-color
def get_lumanince(pixel):
  r, g, b = pixel
  # Normalize values
  R = r / 255
  G = g / 255
  B = b / 255
  # Times by random numbers that stackoverflow told me to
  return (0.2126*R + 0.7152*G + 0.0722*B)

def compare(last, current):
  lumanince_last = get_lumanince(last)
  lumanince_current = get_lumanince(current)

  diff = lumanince_current - lumanince_last
  # Random delta that i find works well
  return diff > 0.0199
  

last_pixel_data = (0, 0, 0)
for y in range(height):
  for x in range(width):
    current_pixel = img.getpixel((x, y))

    if compare(last_pixel_data, current_pixel):
      img.putpixel((x,y), (255,0,0))

    last_pixel_data = current_pixel

img.show()