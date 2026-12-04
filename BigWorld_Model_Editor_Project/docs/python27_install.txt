install

OpenGL, Tcl/Tk and IDLE.

C:\Python27\python.exe -m ensurepip

C:\Python27\python.exe -m pip install --upgrade pip==20.3.4 setuptools==44.1.1

C:\Python27\python.exe -m pip install PyOpenGL==3.1.5 pyopengltk==0.0.4

check

C:\Python27\python.exe -c "import Tkinter; print('Tkinter OK')"

C:\Python27\python.exe -c "from OpenGL.GL import *; from OpenGL.GLU import *; print('PyOpenGL OK')"

C:\Python27\python.exe -c "from pyopengltk import OpenGLFrame; print('pyopengltk OK')"