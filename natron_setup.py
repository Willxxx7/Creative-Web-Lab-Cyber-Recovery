# Run in Natron's Script Editor after generating frames.
import os
root = os.path.join(os.path.expanduser("~"), "Development", "Creative-Web-Lab-Cyber-Recovery", "output")
reader = app1.createReader(os.path.join(root,"frames","source.####.png"))
app1.Viewer1.connectInput(0,reader)
writer = app1.createWriter(os.path.join(root,"natron.####.png"))
writer.connectInput(0,reader)
reader.setPosition(100,100)
writer.setPosition(300,100)
frames=app1.getProjectParam("frameRange")
frames.setValue(1,0)
frames.setValue(720,1)
