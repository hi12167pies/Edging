from PIL import Image
import numpy

# Open the JPG file
img = Image.open('image.jpg')

line_colour = (255, 0, 0)

# This delta defines the difference required for a pixel to be a line. It is currently arbitrary to me, but it has a relation to luminance
delta = 0.0299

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

def get_nearby(x, y):
  lumanince = lumaninces[y][x]
  array = []

  for offset_y in range(-1, 2): # -1, 0, 1
    for offset_x in range(-1, 2):
      cur_x = x + offset_x
      cur_y = y + offset_y
      # make sure no out of bounds
      if cur_x >= width or cur_y >= height or cur_x < 0 or cur_y < 0:
        array.append(0)
        continue
      # ignore current pixel
      if cur_x == x and cur_y == y:
        continue
      # ignore current pixel
      # shape of the array does not matter, since we are just doing basic math
      array.append(abs(lumanince - lumaninces[cur_y][cur_x]))

  return array

print("Begin processing")

lumaninces = []
for y in range(height):
  row = []
  for x in range(width):
    row.append(get_lumanince(img.getpixel((x, y))))
  lumaninces.append(row)

print("Done calculating lumaninces")

for y in range(height):
  for x in range(width):
    nearby = get_nearby(x, y)
    lum = numpy.average(nearby)
    if lum > delta:
      img.putpixel((x, y), line_colour)

print("Done drawing lines, saved added")
img.save("image-out.jpg")

print("Making all other piexls black")

for y in range(height):
  for x in range(width):
    if img.getpixel((x, y)) != line_colour:
      img.putpixel((x, y), (0, 0, 0))

img.save("image-out-line.jpg")
