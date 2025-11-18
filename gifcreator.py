import imageio.v3 as iio

filenames = ['1.png', '2.png','3.png','4.png','5.png']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('caine.gif', images, duration = 500, loop = 0)