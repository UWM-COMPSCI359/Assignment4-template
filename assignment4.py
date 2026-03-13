import numpy as np

from mesh import Mesh
from camera import OrthoCamera
from screen import Screen
from renderer import Renderer

def ortho_camera():
    mesh = Mesh.from_stl("unit_cube.stl")
    mesh.transform.set_rotation(-45, -45, 45)
   
    camera = OrthoCamera(1.5, -1.5, -1.5, 1.5, -1, -50)
    camera.transform.set_position(0, 5, 0)

    verts = [camera.project_point(p) for p in mesh.verts]

    #test unit cube in model space 
    for vert in verts:
        print(vert)

    #test camera coordinate system transform
    verts = [camera.transform.apply_inverse_to_point(p) for p in mesh.verts]

    for vert in verts:
        print(vert)

    #test unit cube in world space
    verts = [camera.project_point(mesh.transform.apply_to_point(p)) for p in mesh.verts]

    for vert in verts:
        print(vert)


def test_point():
    camera = OrthoCamera(-1.5, 1.5, -1.5, 1.5, 1, 51)

    p_world = np.array([0., 26, 0.])

    # Test camera at origin
    camera.transform.set_position(0,0,0)
    p_screen = camera.project_point(p_world)
    assert np.allclose(p_screen ,np.array([0., 0., 0.]))

    # Test camera translation
    camera.transform.set_position(0, -25, 0)
    p_screen = camera.project_point(p_world)
    assert np.allclose(p_screen ,np.array([0., 1., 0.]))

    # Test just camera rotation
    camera = OrthoCamera(-2.5, -.5, -1.5, 1.5, 1, 50)
    camera.transform.set_rotation(0.0,30.0,0.0)
    assert np.allclose(
        camera.project_point(np.array([0,2,1])),
        np.array([1.0, -0.959183673469387, 0.577350269189625])
    )

    # Test camera translation and rotation
    camera = OrthoCamera(-3.5, 3.5, -2.5, 2.5, 1, 50)
    camera.transform.set_position(0,-3,0)
    camera.transform.set_rotation(0.0,30.0,0.0)
    assert np.allclose(
        camera.project_point(np.array([0,2,1])),
        np.array([-0.14285714285714282, -0.8367346938775511, 0.3464101615137755])
    )

def test_inverse_point():
    #Test just camera translation
    camera = OrthoCamera(-1.5, 1.5, -1.5, 1.5, 1, 50)
    camera.transform.set_position(0,3,0)
    assert np.allclose(
        camera.inverse_project_point(np.array([0.5,0.5,1.0])),
        np.array([0.75, 40.75, 1.5])
    )

    #Test just camera rotation
    camera = OrthoCamera(-2.5, 2.5, -1.5, 1.5, 1, 50)
    camera.transform.set_rotation(0.0,30.0,0.0)
    assert np.allclose(camera.inverse_project_point(
        np.array([0.5,0.5,1.0])),
        np.array([1.8325317547305482, 37.75, 0.674038105676658])
    )

    #Test camera translation and rotation
    camera = OrthoCamera(-3.5, 3.5, -2.5, 2.5, 1, 50)
    camera.transform.set_position(0,-3,0)
    camera.transform.set_rotation(0.0,30.0,0.0)
    assert np.allclose(camera.inverse_project_point(
        np.array([0.5,0.5,1.0])),
        np.array([2.7655444566227674, 34.75, 1.290063509461096])
    )
    
def test_ratio():
    from math import isclose

    camera = OrthoCamera(-1.5, 1.5, -1.5, 1.5, 1, 51)
    assert isclose(camera.ratio(), 1.0)

    camera = OrthoCamera(-3.5, 3.5, -2.5, 2.5, 1, 51)
    assert isclose(camera.ratio(), 1.4)

if __name__ == '__main__':
    screen = Screen(500, 500)

    camera = OrthoCamera(-1, 1, -1, 1, 0.5, 100)
    camera.transform.set_position(0, -15, 0)

    mesh = Mesh.from_stl("unit_cube.stl")
    mesh.transform.set_rotation(15, 0, 45)

    renderer = Renderer(screen, camera, mesh)
    renderer.render("silhouette", [100, 50, 50])

    screen.show()

