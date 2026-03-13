# Programming Assignment 4

## Overview

In this programming assignment, you are going to complete the fourth step towards building our renderer: a camera module. As discussed in class, our renderer is going to be composed of several independent modules. The camera module is responsible for implementing the data structure to perform camera view, normalization, and projection of world-space coordinates. Specifically, it will provide a class called `OrthoCamera` that contains a `Transform` for the camera orientation and orthographic projection variables. The `OrthoCamera` class will provide exposed methods that allow the renderer to transform world coordinates to camera coordinates and then project them into normalized device coordinates within the bounds of (-1,-1) to (1,1) and vice versa. Please read the entire document before starting the assignment.


## Instructions

For this assignment, you will create a python file called `camera.py`, and within that file there will be a class called `OrthoCamera`. Similarly, you will create a python file called `renderer.py`, and within that file there will be a class called `Renderer`. `OrthoCamera` and `Renderer` needs to be implemented as detailed below.

Now that we are able to transform 3D meshes within world space, we need to be able to project them into a camera viewport for rendering. This will be accomplished by creating a `OrthoCamera` module that can apply transformations to world space vertices. This module will implement an orthographic camera projection.

Like the previous Assignments, this assignment will make use of numeric checks on known transforms to validate your solutions, as visual validation is not possible not possible until we have methods to shade objects in our raster renderer.

Tip: Implementing the transformation from world space to camera space can be accomplished using the `apply_inverse_to_point` function of the camera's transform.

Tip: Recall in our coordinate system that the camera looks down the positive Y axis, with positive Z pointing up and positive X pointing to the right. However, we define "screen space" as positive Y pointing up and positive X pointing to the right. That means that at some point you will need to swap the Y and Z values as you transition from the canonical view volume to descritized pixels. Be very careful that you keep in mind where this transition is happening.

Tip: It may be beneficial to add a `image_to_screen(self,p)` function or similar to your Screen class for image space (canonical view volume) to screen space (pixels) coordinate transformation.

### Output

The following should be the output when `assignment4.py` is run:

```bash
python assignment4.py
```

![render](output_assignment4.png)

Note that `assignment4.py` requires that the `OrthoCamera` class has a `Transform` object member used to set the position and rotation of the camera.

The following should be the output when pytest with the verbose flag is run:

```bash
pytest -v assignment4.py
```

![test output](tests_output.png)

### Dependency Management
Each assignment will include a requirements.txt file that includes the python package requirements for the assignment. If you are using PyCharm it should automatically detect and install the dependencies when you create the virtual environment. Otherwise, [these instructions](https://www.jetbrains.com/help/pycharm/managing-dependencies.html#configure-requirements) will help you manually manage the requirements in PyCharm. If you are using something other than PyCharm, you can use the command line to manually install the packages from the requirements.txt file:

```bash
pip install -r requirements.txt
```

## The OrthoCamera Class

### Exposed Members

#### `transform`
A `Transform` object exposed to set the orientation (position and rotation) of the camera.

### Exposed Methods

#### `__init__(self)`
The constructor takes six floats as arguments: `left` ,  `right`,  `bottom`,  `top`,  `near`, and `far`. These arguments define the orthographic projection of the camera used to construct `ortho_transform`. The camera `transform` is initialized with the `Transform` default constructor.

#### `ratio(self)`
This method simply returns a float that is the ratio of the camera projection plane's width to height. That is, if the screen width is 6 in world space and the screen height is 3, then this method would return `2.0`.

#### `project_point(self, p)`
This method takes a 3 element Numpy array, `p`, that represents a 3D point in world space as input. It then transforms `p` to the camera coordinate system before performing an orthographic projection using `ortho_transform` and returns the resulting 3 element Numpy array.

#### `inverse_project_point(self, p)`
This method takes a 3 element Numpy array, `p`, that represents a 3D point in normalized device coordinates as input. It then transforms `p` to the camera coordinate system before transforming back to world space using `inverse_ortho_transform` and returns the resulting 3 element Numpy array.

## The `Renderer` class

### Exposed Members
There are no exposed members

### Exposed Methods

#### `__init__(self, screen, camera, mesh)`
The class constructor takes a screen object (of type `Screen`), and camera object (either of type `OrthoCamera` or 
`PerspectiveCamera`), and a mesh object (of type `Mesh`) and stores them.

#### `render(self, shader, bg_color)`
This method will for now take two arguments: `shader` and `bg_color`. `shader` is a string that the render loop will use to determine how to color each pixel (known as shading). `bg_color` is a three element list that is to be the 
background color of the render (that is, all of the pixels that are not part of a mesh). `render` will execute the 
basic render loop that we discussed in class to construct an image buffer. It will then draw that image buffer to 
the `screen` object using the `screen.draw` method, but it will not need to run the pygame loop (the calling function will 
call `screen.show`)

For this assignment, the render loop will only need to support a silhouette shader (the argument `shader` will be `"silhouette"`). For this shader, the render loop will simply color a pixel black (color value `[0, 0, 0]`) 
if the pixel "contains" a point on a mesh, and it will leave the pixel as the provided background color if it does not 
"contain" a point. NOTE: this means that there is no requirement to implement a z-buffer or normal culling at 
this stage.

## Extra Credit (2 points)
Extra credit for this assignment will be to add a new shader capability to the render loop. Specifically, you will add a barycentric shader (the render method `shader` argument will have the value `"barycentric"`) that assigns the color red ([255, 0, 0]) to the first vertex of a face, the color blue ([0, 255, 0]) to the second vertex of a face, and the colore green ([0, 0, 255]) to the third vertex of a face. All other points on the face will have a color that is determined by the interpolation of those three points/color using barycentric coordinates. The extra credit file is already created, and you should not modify it. The expected output is shown below:

```bash
python extracredit.py
```

![extra credit output](output_extracredit.png)

Note that unlike the silhouette shader, we must now only shade pixels for the faces we can see. This means that you must implement proper normal culling. Failure to do so will result in "undefined behavior". Here is an example of the same input as above, but without normal culling:

![no normal culling](no_normal_culling.png)


## Rubric
There are 20 points (22 with extra credit) for this assignment:
- *5 pts*: pytest test_project_point passed
- *5 pts*: pytest test_inverse_project_point passed
- *2 pts*: pytest test_ratio passed
- *8 pts*: running assignment4.py shows the expected image (see above)
