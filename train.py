import tensorflow as tf
from tensorflow import keras

import numpy as np
import pandas as pd

import pathlib
import os
import glob
import shutil


# CLASS NAMES
classes = ['Peritoneum', 'Ovary', 'Uterus', 'DIE', 'NoPathology']

# DIRECTORIES
base_dir = os.path.expanduser('~/Clasificacion_Endometriosis/Clasificacion_Datos/Clasificacion_Dataset/')

train_dir = os.path.join(base_dir, 'train')
validation_dir = os.path.join(base_dir, 'validation')

peritoneum_dir = os.path.join(train_dir, 'Peritoneum')
ovary_dir = os.path.join(train_dir, 'Ovary')
uterus_dir = os.path.join(train_dir, 'Uterus')
die_dir = os.path.join(train_dir, 'DIE')
nopathology_dir = os.path.join(train_dir, 'NoPathology')

def split_data():
    for c in classes:
        img_path = os.path.join(base_dir, c)
        images = glob.glob(img_path + '/*.jpg')
        print("{}: {} Imagenes".format(c, len(images)))

        num_train = int(round(len(images)*0.8)) # 80% for training

        train, validation = images[:num_train], images[num_train:]

        if not os.path.exists(os.path.join(base_dir, "train", c)):
            os.makedirs(os.path.join(base_dir, "train", c))
        else:
            shutil.rmtree(os.path.join(base_dir, "train", c))
        
        if not os.path.exists(os.path.join(base_dir, "validation", c)):
            os.makedirs(os.path.join(base_dir, "validation", c))
        else:
            shutil.rmtree(os.path.join(base_dir, "validation", c))

        for t in train:
            shutil.move(t, os.path.join(base_dir, 'train', c))

        for v in validation:
            shutil.move(v, os.path.join(base_dir, 'validation', c))