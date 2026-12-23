<div align="center">
<p class="smol-heading"> MACHINE LEARNING: MODULE 1 </p>
<p class="big-heading"><b> Introduction to Machine Learning </b></p>
</div>

---

## Machine Learning

### What is Machine Learning (ML)

- Machine Learning is a branch of Artificial Intelligence which identifies patterns from data without explicitly programming them.
- Machine Learning is classified into
  - Supervised Learning
  - Unsupervised Learning
  - Semi-Supervised Learning
  - Reinforcement Learning

### Supervised Learning

- The data has labels associated with it.
- Since the labels convey the ground truth, accuracy of SLA(expand) are usually high.
- Supervised Learning can be broadly classified into
  - Regression
  - Classification

<table>
  <thead>
    <tr><th scope="col">Regression</th><th scope="col">Classification</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>Predicts a continuous numerical value.</td>
      <td>Predicts a class or category.</td>
    </tr>
    <tr>
      <td><strong>Example:</strong> Predicting a student's CGPA at the end of a course.</td>
      <td><strong>Example:</strong> Predicting whether a student will graduate.</td>
    </tr>
  </tbody>
</table>

### Unsupervised Learning

- The data will not have labels assiciated with it.
- The algorithm is expected to explore the data, find common patterns and group the data into different clusters.
- **eg.** Customer Segmentation, wherein customers are grouped into different clusters based on their product purchase trends.

### Semi-Supervised Learning

- A small amount of data will be having labels, but the larger part of it is unlabelled.
- It happens when labelling data is a complicated task, using requiring help from an expert.
- **eg.** Medical Scans, Legal Documents, etc.

### Reinforcement Learning

- An agent works in an environment and takes action based on the action taken, the agent will be either rewarded or given a penalty.
- **eg.** Chess Games, Robotic Systems, Self-Driving Cars, etc.

## Types of Data

<table>
  <thead>
    <tr><th scope="col">Data type</th><th scope="col">Description and examples</th></tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Structured</th>
      <td>Has a predefined, fixed structure with clearly defined fields. <strong><br>Examples:</strong> student records, bank transaction records.</td>
    </tr>
    <tr>
      <th scope="row">Unstructured</th>
      <td>Has no predefined structure; algorithms analyze it to identify patterns. <strong><br>Examples:</strong> text files, conversational data.</td>
    </tr>
    <tr>
      <th scope="row">Semi-structured</th>
      <td>Has no fixed table structure, but includes fields or tags that identify important elements. <strong><br>Examples:</strong> JSON files, email, XML files.</td>
    </tr>
  </tbody>
</table>

## Data Preprocessing

The prcoess of converting raw, unstructured data into proper format so that it can be used for data analytics and ML applications.

The real world data can have:

- duplicate records
- missing values
- noise and outliers
- inconsistent data

Data must be properly preprocessed to get correct outputs by applying ML algorithms.

## Data Imputation

- It is a class of methods used to handle missing values.

### Mean Imputation

- Replace missing values with the mean of available values for the given feature.

### Mod Imputation

- The missing values will be replaced by the most recurring value.

### Constant Imputation

- The missing values will be repalced with a constant like `NULL`, `0`, or `unknown`.

## Data Cleaning Methods

- Missing Data
- Duplicate Data
- Inconsistent Data
- Invalid Data
- Noisy Data
- Outliers

### Why clean data?

- Real life data is rarely perfect
- Data cleaning is the process of identifying the technique correcting modifying or removing duplicate, inconsistent or incorrect data to improve the suitability of the data for data analytics.

### Handling Missing Data

The reasons for missing data are:

1. Human Error: The person may have forgotten to enter the data.
1. Equipment Failure: Sensor may have failed in recording data.
1. Optional Data-fields: May have no values.
1. Data loss during handling

Solutions:

- Deleting records containing missing data is the easiest to implement, but leads to data loss.
- Deleting fields containing missing data, but leads to data loss too.
- Replace missing values with constants like `0`, `NULL`, `unknown`, etc.

### Handling Duplicate Data

## Regression

```mermaid
flowchart TD
R[Regression] --> LR[Linear Regression]
R --> LG[Logistic Regression]
LR --> SLR[Simple Linear Regression]
LR --> MLR[Multi Linear Regression]
```

### Linear Regression

- It is a statistical method used to predict continuous values.
- It is a Supervised learning algorithm
- It is classified into two:
  - Simple Linear Regression
    - It predicts the
    - It follows the equation \\[\hat{y} = b_0 + b_1 x\\]
  - Multi Linear Regression
    - Makes use of multiple features to make a prediction.
    - eg. Marks obtained by a student may depend on many other features like the IQ, understanding, complexity of the exam, etc, other than just hours studied.
    - MLR considers all of these factors and follows the equation
      \\[\hat{y} = b_0 + b_1 x_1 + b_2 x_2 + \dots \\]

### Logistic Regression

- It is a statistical method used to predict class labels, ie. classification
- If the previous dataset is the marks obtained by an exam conducted out of 50, the marks obtained may violate the bound.
- Logistic Regression solves this problem by confining the output to the range \\(0 - 1\\)
- Logistic Regression is a supervised classification method, which uses the `sigmoid` function to limit the output to the range \\(0 - 1\\)

\\[\sigma(z) = \frac{1}{1+e^{-z}}\\]

<div class="questionbox">
  For the dataset,

| Sl.no | Hours Studied | Marks Obtained |
| ----- | ------------- | -------------- |
| 1     | 2             | 17             |
| 2     | 3             | 19             |
| 3     | 4             | 21             |
| 4     | 5             | 26             |
| 5     | 8             | 42             |

![Graph Image](.)

\\[ b_0 = \bar{y} - b_1\bar{x}\\]
\\[b_1 = \frac{\sum_{i = 1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i = 1}^{n} (x_i - \bar{x})^2 }\\]

Subbing into formulae

\\(b_0 = 6.115\\) <br>
\\(b_1 = 4.29\\)

\\(\therefore\\) subbing the x values,

| Sl.no | Hours Studied | Marks Obtained | Predicted Marks \\(\hat{y}\\) |
| ----- | ------------- | -------------- | ----------------------------- |
| 1     | 2             | 17             | 14                            |
| 2     | 3             | 19             | 18.9                          |
| 3     | 4             | 21             | 23.2                          |
| 4     | 5             | 26             | 27.5                          |
| 5     | 8             | 42             | 40.45                         |

The gap between the predicted output and the actual output is called the Residual.

\\[\text {Residual} = y - \hat{y}\\]

| Sl.no | Hours Studied \\((x)\\) | Marks Obtained \\((y)\\) | Predicted Marks \\((\hat{y})\\) | \\(\sigma (\hat{y})(\frac{1}{1+e^{-\hat{y}}})\\) | Class Label \\((\text{threshold}=0.5)\\) |
| ----- | ----------------------- | ------------------------ | ------------------------------- | ------------------------------------------------ | ---------------------------------------- |
| 1     | 2                       | 17                       | 14.6                            | .99                                              | Pass                                     |
| 2     | 3                       | 19                       | 18.9                            | .999                                             | Pass                                     |
| 3     | 4                       | 21                       | 23.2                            | .999                                             | Pass                                     |
| 4     | 5                       | 26                       | 27.5                            | 1                                                | Pass                                     |
| 5     | 8                       | 42                       | 40.45                           | 1                                                | Pass                                     |

- Different class set threshold to classify into different classes if the values outputted are greater

- If the values outputted by the sigmoid function are greater than the threshold, then the class label is assigned as one label, else it is assigned as another. The threshold can be set to any value between 0 and 1, depending on the requirement.

- eg. Here the threshold is set to 0.5, so all the values outputted by the sigmoid function are greater than 0.5, hence all the class labels are assigned as `Pass`.

</div>

## Training and Resting

### Training

- Roughly 80% of the dataset is used for training the model.
- The machine learning module identifies patterns and relationships from the data during this phase.

### Validation

- Roughly 10% of the training dataset is used for validation.
- The model parameters are tuned during this phase to improve the accuracy of the model.

### Testing

- Roughly 10% of the dataset is used for testing the model.
- This data is completely unseen by the model, and is used to evaluate the accuracy of the model.

## Underfitting and Overfitting

### Underfitting

- The model performs poorly on both the training and testing datasets.
- Training accuracy may be about 30% and testing accuracy may be about 20%.

### Overfitting

- The model performs exceptionally well on the training dataset, but poorly on the testing dataset.
- The model might even learn the noise and outliers in the training dataset, which may not be present in the testing dataset.
- Training accuracy may be about 98% and testing accuracy may be about 47%.
