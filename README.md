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

## Showcase {#showcase}

### Demo Frame Detection

<p align="center">

![](images/clipboard-293144131.png)

![](images/clipboard-3249832780.png)

![](images/clipboard-1759950726.png)

</p>

### some of the Cropped Detected Objects by the model

|  |  |  |
|----|----|----|
| ![](images/clipboard-1359450859.png) | ![](images/clipboard-1723977825.png) | ![](images/clipboard-2622016088.png) |

------------------------------------------------------------------------

## Main Features {#main-features}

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
