# Run in Natron Script Editor after build.ps1. Creates a separate compositing branch.
import os
root=os.path.join(os.path.expanduser("~"),"Development","Creative-Web-Lab-Cyber-Recovery","output")
reader=app1.createReader(os.path.join(root,"frames","source.####.png"))
tail=reader
for plugin in ("net.sf.openfx.ColorCorrect","net.sf.openfx.Glow"):
    try:
        node=app1.createNode(plugin)
        if node is None: raise RuntimeError("Plugin unavailable")
        node.connectInput(0,tail)
        tail=node
        print("Added "+plugin+"; adjust controls in Properties")
    except Exception as e:
        print("Optional plugin unavailable: "+plugin+" "+str(e))
writer=app1.createWriter(os.path.join(root,"advanced.####.png"))
writer.connectInput(0,tail)
app1.Viewer1.connectInput(0,tail)
frames=app1.getProjectParam("frameRange")
frames.setValue(1,0)
frames.setValue(720,1)
print("Advanced branch ready. Inspect effects before rendering.")
