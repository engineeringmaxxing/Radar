"""Build native editable FreeCAD documents from geometric feature operations.
Run inside a Python environment containing FreeCAD and Part.
Output documents are provisional, not mechanically validated.
"""
import sys
import os
import pathlib
# Conda packages frequently install FreeCAD.so outside site-packages.
try:
    import FreeCAD as App
except ModuleNotFoundError:
    from glob import glob
    root=os.environ.get("CONDA_PREFIX",sys.prefix)
    candidates=glob(str(pathlib.Path(root)/"**"/"FreeCAD.so"),recursive=True)
    if not candidates:
        raise RuntimeError("FreeCAD.so not found in active environment: "+root)
    sys.path.insert(0,str(pathlib.Path(candidates[0]).parent))
    import FreeCAD as App
import Part
# Reimport after FreeCAD/Part initialise their Python bindings.
import pathlib
OUT = pathlib.Path(__file__).resolve().parent

def box(doc, name, dims, xyz):
    o=doc.addObject("Part::Box", name)
    o.Length,o.Width,o.Height=map(float,dims)
    o.Placement.Base=App.Vector(*map(float,xyz))
    return o

def cyl(doc, name, radius, height, xyz):
    o=doc.addObject("Part::Cylinder",name)
    o.Radius=float(radius);o.Height=float(height)
    o.Placement.Base=App.Vector(*map(float,xyz))
    return o

def fuse(doc,name,objs):
    o=doc.addObject("Part::MultiFuse",name);o.Shapes=objs
    return o

def subtract(doc,name,a,b):
    o=doc.addObject("Part::Cut",name);o.Base=a;o.Tool=b
    return o

def build(name,w,l,h,holes,ports,opening=None,vents=False):
    d=App.newDocument(name)
    outer=box(d,"Outside",(w,l,h),(-w/2,-l/2,0))
    void=box(d,"Inside",(w-5,l-5,h-2.5),(-w/2+2.5,-l/2+2.5,3))
    shell=subtract(d,"Shell",outer,void)
    corners=[(x,y) for x in (-w/2+4.7,w/2-4.7) for y in (-l/2+4.7,l/2-4.7)]
    bosses=[cyl(d,"LidBoss",3.5,h-3,(x,y,3)) for x,y in corners]
    body=fuse(d,"BossedShell",[shell]+bosses)
    drills=[cyl(d,"LidPilot",1.3,11,(x,y,h-10)) for x,y in corners]
    body=subtract(d,"LidPilots",body,fuse(d,"LidPilotTools",drills))
    posts=[cyl(d,"BoardPost",3.15,7.5 if w<100 else 8,(x,y,3)) for x,y in holes]
    body=fuse(d,"WithBoardPosts",[body]+posts)
    holes2=[cyl(d,"BoardPilot",1.025,7.7 if w<100 else 8.2,(x,y,3)) for x,y in holes]
    body=subtract(d,"BoardPilots",body,fuse(d,"BoardPilotTools",holes2))
    for dims,xyz in ports:
        body=subtract(d,"AccessOpening",body,box(d,"PortTool",dims,xyz))
    lid=box(d,"LidBlank",(w,l,2.5),(-w/2,-l/2,h))
    if opening:
        ax,ay=opening
        lid=subtract(d,"AntennaWindow",lid,box(d,"WindowTool",(ax,ay,3),(-ax/2,-ay/2,h-.2)))
    if vents:
        slots=[box(d,"VentTool",(62,3,3),(-31,y-1.5,h-.2)) for y in (-18,-12,-6,0,6,12,18)]
        lid=subtract(d,"LidVents",lid,fuse(d,"VentTools",slots))
    lidholes=[cyl(d,"LidHoleTool",1.65,3,(x,y,h-.2)) for x,y in corners]
    lid=subtract(d,"LidScrewHoles",lid,fuse(d,"ScrewCutTools",lidholes))
    d.recompute()
    if body.Shape.isNull() or lid.Shape.isNull():
        raise RuntimeError(name+" shape generation failed")
    for ob in d.Objects:
        if hasattr(ob,"ViewObject") and ob.ViewObject:
            ob.ViewObject.Visibility=ob in (body,lid)
    body.Label="Enclosure base (editable)"
    lid.Label="Removable lid (editable)"
    d.recompute()
    path=OUT/(name+".FCStd")
    d.saveAs(str(path))
    print("CREATED",path,"base volume",body.Shape.Volume,"lid volume",lid.Shape.Volume,flush=True)
    App.closeDocument(d.Name)

if __name__=="__main__":
    build("Radar_Enclosure_Native_Source",80.73,90.,25.,
          [(x,y) for x in (-24.5,24.5) for y in (-17.772215,30.727785)],
          [((28,7,14),(-5,-48.5,7))],opening=(63,74))
    build("Pi5_Enclosure_Native_Source",105.,80.,40.,
          [(x,y) for x in (-29,29) for y in (-24.5,24.5)],
          [((7,50,15),(-56,-25,13)),((7,50,15),(49,-25,13)),((58,7,14),(-29,-43.5,14))],
          vents=True)
