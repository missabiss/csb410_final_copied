# Multi-Modal Deep Learning System

TO DO: Add the following to Readme

- Setup and installation instructions
- How to run each model individually
- How to run the full system
- Environment setup using requirements.yml

## Datasets

- [Food 101](https://www.tensorflow.org/datasets/catalog/food101)

- [Food.com Recipes and Interactions](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions)

## The 4 Model Components

### 1. GAN — Where is the food? (Segmentation Generator)

Input: Original food image

Output: Binary mask (food vs. non-food)

Purpose:
- Identify food pixels
- Enable measurement of food area + shape

### 2. Autoencoder — Clean the segmentation mask

Input: Mask from GAN

Output: Smoother, cleaner, more realistic mask

Purpose:
- Fix jagged/incorrect boundaries
- Improve accuracy of volume estimation
- Acts as a post-processing refinement to reduce segmentation noise.

### 4. CNN — What food is it?

Input: Food region (cropped by the mask)

Output: Dish or primary ingredient classification

Purpose:
- Provide the type of food
- Necessary for calorie lookup — different foods → different densities/calories
- We can fine-tune a pretrained CNN (e.g., EfficientNet) on Food-101 classes.

### 4. NLP — What will it taste like?

Input: Text from user (e.g., recipe name or ingredient list)

Output: Flavor profile (cheesy, fluffy, etc)
 
Purpose: 
- TBD

## Final Stage: Tasty Bot

Inputs:
- Mask → approximate volume of food (geometry estimation)
- CNN → food type & density info
- NLP → flavor profile list

Output:
- Predicted food category and flavor profile

- Final Deliverable

A Colab demo where the user can:

- Upload a food image

- (Optional) Type the dish or ingredients
 
- See:
 
- Segmented food mask
- Detected dish name
- Ingredient breakdown?
- Final flavor estimate 

