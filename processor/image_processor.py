
import matplotlib.pyplot as plt
from skimage import io
from glob import glob


def show_image(image, title='Image', cmap_type='gray'):
    plt.imshow(image)    
    plt.title(title)
    plt.axis('off')
    plt.show()

# Import the slic function from segmentation module
from skimage.segmentation import slic

# Import the label2rgb function from color module
from skimage.color import label2rgb
from skimage.transform import rescale
import numpy as np

n_segments_array = [500,700,900,1100,1300,1500,1700,1900,2000,2500]
images = [io.imread(f) for f in glob("images/*.jpg")]
files = glob("images/*.jpg")
print(files)

for file in files:
    image = io.imread(file)
    for n_segment in n_segments_array:
        segments = slic(image, n_segments= n_segment)
        segmented_image = label2rgb(segments, image, kind='avg')
        output_name = file.split("\\")[-1].replace(".jpg", f"_{n_segment}.jpg")
        io.imsave(f"images_shaped_2/{output_name}_shaped.jpg", segmented_image)


# face_image = image_Blanka
# # Obtain the segmentation with 400 regions
# segments = slic(face_image, n_segments= 500)

# # Put segments on top of original image to compare
# segmented_image = label2rgb(segments, face_image, kind='avg')

# # Show the segmented image
# show_image(segmented_image, "Segmented image, 400 superpixels")

# io.imsave("wynik.jpg", image)