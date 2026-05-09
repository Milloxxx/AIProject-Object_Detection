# Cityscapes YOLOv7 Object Detection - AI detection Project

------------------------------------------------------------------------

## Introduction

This repository contains my implementation of an object detection project using **YOLOv7** on the **Cityscapes dataset**. The two main tasks are:

1.  Train an object detector on the Cityscapes dataset.
2.  Use the trained detector to detect objects on the Cityscapes **video frames** package

The Cityscapes dataset according to its website is designed for urban scene understanding. It contains street-level images collected from different cities and includes annotations for objects and scene components such as humans, vehicles, roads, buildings, nature, sky, and other urban elements. According to the assignment description, Cityscapes provides *"semantic, instance-wise, and dense pixel annotations for 30 classes grouped into 8 categories"*. The dataset included around **5,000** fine annotated images and **20,000** coarse annotated images, captured in 50 cities during daytime and good weather conditions. The frames were originally recorded as video and manually selected to include dynamic objects, varying scene layouts, and different urban backgrounds.

The project included environment setup, dataset preparation, annotation conversion, model training, evaluation, troubleshooting, and inference. For this project, I used **YOLOv7** as the object detector. ***YOLO stands for “You Only Look Once.”*** It is a deep learning object detection model that predicts bounding boxes and class probabilities in a single forward pass through a convolutional neural network. This makes YOLO fast and efficient compared to multi-stage detectors.

------------------------------------------------------------------------

## Table of Contents

-   [Project Overview](#project-overview)
-   [Showcase](#showcase)
-   [Main Features](#main-features)
-   [Project Workflow](#project-workflow)
-   [Environment](#environment)
-   [Repository Structure](#repository-structure)
-   [Integrity Notice](#academic-integrity-notice)
-   [References](#references)

------------------------------------------------------------------------

## Project Overview {#project-overview}

| Category | Description |
|:---|:---|
| Dataset | Cityscapes |
| Model | YOLOv7 |
| Task | Object Detection on video frames |
| Main Classes | Person, car, truck, rider, motorcycle, bicycle, bus, train |
| Development Environment | VS Code, Conda, Windows, CUDA GPU |
| Final Evaluation | [mAP\@0.5](mailto:mAP@0.5){.email} ≈ 0.599, [mAP\@0.5](mailto:mAP@0.5){.email}:0.95 ≈ 0.362 |

------------------------------------------------------------------------

## Showcase video frame detection

<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/f7d7812e-330e-4760-aed2-a4c0d23ac2ab" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/0379eb4a-30a4-4d4a-b376-b8f8447c4da2" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/b7196160-36a0-4ca8-bee4-5dfb61dec326" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/1feef1e6-fdef-4505-8327-8cda4e2557f7" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/796a7486-e866-460c-99c0-2b679a573247" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/c6e3a46e-e1d9-4683-a2d6-c8a7171a377c" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/0c475e7e-90e9-445a-a674-ddd14aa60e6b" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/ef836fd4-ddef-4a19-8248-645bec1e41b2" />

### Demo video Frame Detection

<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/1e05540e-f59b-4f94-b154-0652250b65f4" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/93e8c980-5b88-44f8-9568-b966bf0c5154" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/2cc41c48-1da8-4057-bc3d-2d6f062fc162" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/1d7fcc8a-6fd2-46d3-a831-cbe2a6d1cdf8" />
<img width="2048" height="1024" alt="image" src="https://github.com/user-attachments/assets/56091b02-4d17-4fa0-9fd3-8615863a06f3" />

### some of the Cropped Detected Objects by the model

<img width="1222" height="728" alt="image" src="https://github.com/user-attachments/assets/e57adbb1-56a7-455b-91f5-932f41808b04" />
<img width="356" height="286" alt="image" src="https://github.com/user-attachments/assets/1de2aa6c-ea94-43fc-b2f8-16aa73044e7a" />

------------------------------------------------------------------------

## Main Features

-   Trained a YOLOv7 object detector using the Cityscapes dataset.
-   Converted Cityscapes annotations into COCO format and then YOLO label format.
-   Created a manual COCO-to-YOLO conversion script when the provided converter did not generate labels correctly.
-   Tested inference on Cityscapes demo video frame sequences.
-   Evaluated model performance using object detection metrics such as mAP.
-   Documented troubleshooting steps related to Windows, Conda, CUDA, PyTorch, NumPy, and dataset path issues.

------------------------------------------------------------------------

## Project Workflow {#project-workflow}

``` text
Cityscapes Dataset
        ↓
Annotation Conversion
Cityscapes → COCO → YOLO
        ↓
YOLOv7 Training
        ↓
Model Evaluation
        ↓
Inference on Demo Video Frames
        ↓
Detected Objects and Cropped Outputs
```

------------------------------------------------------------------------

## Environment {#environment}

The project was developed and tested using the following environment:

| Tool / Library      | Version / Details          |
|:--------------------|:---------------------------|
| Python              | 3.10.11                    |
| PyTorch             | 1.13.1                     |
| Torchvision         | 0.14.1                     |
| CUDA                | 11.7                       |
| Operating System    | Windows                    |
| IDE                 | VS Code                    |
| Environment Manager | Conda                      |
| GPU                 | NVIDIA RTX 4060 Laptop GPU |

------------------------------------------------------------------------

## Results {#results}

The model was trained for **10 epochs** on the Cityscapes dataset.

| Metric                                  | Result                    |
|:----------------------------------------|:--------------------------|
| [mAP\@0.5](mailto:mAP@0.5){.email}      | Approximately 0.599       |
| [mAP\@0.5](mailto:mAP@0.5){.email}:0.95 | Approximately 0.362       |
| Validation Images                       | 500                       |
| Validation Labels                       | 9,792                     |
| Training Time                           | Approximately 1.194 hours |

The detector successfully identified urban objects such as cars, people, bicycles, motorcycles, trucks, buses, and trains.

------------------------------------------------------------------------

## Integrity Notice {#academic-integrity-notice}

*This repository is intended to document my work, learning process, implementation decisions, troubleshooting, and final results for an academic object detection project. The code, outputs, and documentation should be used as a reference for understanding the workflow and project structure. They should not be copied or submitted as another person's academic work.*

------------------------------------------------------------------------

## References {#references}

Cityscapes Dataset. (n.d.). *The Cityscapes Dataset*. Retrieved from <https://www.cityscapes-dataset.com/>

ghnmqdtg. (n.d.). *YOLOv7 on Cityscapes with bbox cropping* [GitHub repository]. GitHub. <https://github.com/ghnmqdtg/yolov7-on-cityscapes-with-bbox-cropping>

Wang, C.-Y., Bochkovskiy, A., & Liao, H.-Y. M. (2022). *YOLOv7: Trainable bag-of-freebies sets new state-of-the-art for real-time object detectors*. arXiv. <https://arxiv.org/abs/2207.02696>

Cordts, M., Omran, M., Ramos, S., Rehfeld, T., Enzweiler, M., Benenson, R., Franke, U., Roth, S., & Schiele, B. (2016). *The Cityscapes Dataset for semantic urban scene understanding*. Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 3213–3223. <https://doi.org/10.1109/CVPR.2016.350>

TillBeemelmanns. (n.d.). *cityscapes-to-coco-conversion* [GitHub repository]. GitHub. <https://github.com/TillBeemelmanns/cityscapes-to-coco-conversion>

CompVis. (n.d.). *LDM Super Resolution 4x OpenImages* [Model]. Hugging Face. <https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages>

PyTorch. (n.d.). *PyTorch documentation*. <https://pytorch.org/docs/stable/index.html>

OpenCV. (n.d.). *OpenCV documentation*. <https://docs.opencv.org/>

------------------------------------------------------------------------

## Author

*Harvy Maza*

*University of Arkansas\
Object Detection / Artificial Intelligence Project*
