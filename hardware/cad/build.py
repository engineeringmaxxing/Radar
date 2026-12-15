"""RadarStation CAD V0.2: user-editable parametric CadQuery source.
Dimensions mm. TI STEP origin geometry inspected; electronics physical fit is NOT hardware validated.
Run: python build.py  (requires cadquery + OCP)
"""
import cadquery as cq
from pathlib import Path
from OCP.STEPControl import STEPControl_Reader
from OCP.IFSelect import IFSelect_RetDone
D=Path(__file__).resolve().parent
TI=(D/'TI_RevC_Manufacturer_Reference.step')
W,L,H=80.73,90.0,25.0
PW,PL,PH=105.0,80.0,40.0
WALL,FLOOR=2.5,3.0

def box_shell(w,l,h):
    a=cq.Workplane('XY').box(w,l,h,centered=(True,True,False))
    b=cq.Workplane('XY').box(w-2*WALL,l-2*WALL,h-FLOOR+0.5,centered=(True,True,False)).translate((0,0,FLOOR))
    return a.cut(b)

def corner_bosses(base,w,l,h):
    coords=[(x,y) for x in (-w/2+4.7,w/2-4.7) for y in (-l/2+4.7,l/2-4.7)]
    for x,y in coords:
        base=base.union(cq.Workplane('XY').center(x,y).circle(3.5).extrude(h-FLOOR).translate((0,0,FLOOR)))
        base=base.cut(cq.Workplane('XY').center(x,y).circle(1.3).extrude(11).translate((0,0,h-10)))
    return base,coords

def lid(w,l,z,coords,aperture=None,vents=False):
    p=cq.Workplane('XY').box(w,l,2.5,centered=(True,True,False)).translate((0,0,z))
    if aperture:
        ax,ay=aperture
        p=p.cut(cq.Workplane('XY').box(ax,ay,3,centered=(True,True,False)).translate((0,0,z-.2)))
    if vents:
        for y in (-18,-12,-6,0,6,12,18):
            p=p.cut(cq.Workplane('XY').center(0,y).box(62,3,3,centered=(True,True,False)).translate((0,0,z-.2)))
    for x,y in coords:
        p=p.cut(cq.Workplane('XY').center(x,y).circle(1.65).extrude(3).translate((0,0,z-.2)))
    return p

def mount_posts(base,coords,height=7.5,diameter=6,drill=2.1):
    for x,y in coords:
        base=base.union(cq.Workplane('XY').center(x,y).circle(diameter/2).extrude(height).translate((0,0,FLOOR)))
        base=base.cut(cq.Workplane('XY').center(x,y).circle(drill/2).extrude(height+0.2).translate((0,0,FLOOR)))
    return base

# TI manufacturer STEP has PCB bounding box x=[0,55], y=[-7.832249,60.624679], z=[-1.52,0].
# Hole cylinder radius 1.5 mm, axes +Z, x=[3,52], y=[8.624,27.624,35.719,57.124].
# Shift board XY center to (0,0) via x -= 27.5, y -= 26.396215.
TI_XSHIFT=-27.5
TI_YSHIFT=-26.396215
TI_ZSHIFT=12.0 # board underside z=10.48, posts stop at 10.5; 4.23 mm below lowest component
radar_holes=[(round(x+TI_XSHIFT,4),round(y+TI_YSHIFT,4)) for x in (3.0,52.0) for y in (8.624,57.124)]
radar=box_shell(W,L,H)
radar,radar_lid_screws=corner_bosses(radar,W,L,H)
radar=mount_posts(radar,radar_holes,height=7.48,diameter=6.3,drill=2.05)
# Service-access opening in wall at the negative-Y (connector) edge, provisional USB access.
radar=radar.cut(cq.Workplane('XY').box(28,7,14,centered=(True,True,False)).translate((9,-L/2,7)))
radar_lid=lid(W,L,H,radar_lid_screws,aperture=(63,74))

# Pi board 85 x 56; mounting hole pattern 58 x 49, Ø2.7.
pi=box_shell(PW,PL,PH)
pi,pi_lid_screws=corner_bosses(pi,PW,PL,PH)
pi_holes=[(x,y) for x in (-29,29) for y in (-24.5,24.5)]
pi=mount_posts(pi,pi_holes,height=8,diameter=6.3,drill=2.05)
# Generous side access windows: deliberately not connector-specific until real Pi+plug fit check.
# Keep corner and base supporting material. Open each long wall x=+-52.5, length in Y 50, height 15.
for x in (-PW/2,PW/2):
    pi=pi.cut(cq.Workplane('XY').box(7,50,15,centered=(True,True,False)).translate((x,0,13)))
# additional service access on negative Y side, for alternative cables.
pi=pi.cut(cq.Workplane('XY').box(58,7,14,centered=(True,True,False)).translate((0,-PL/2,14)))
pi_lid=lid(PW,PL,PH,pi_lid_screws,vents=True)
# Pi 5 reference PCB proxy; not a CAD model of its components, only mechanical hole footprint.
pi_ref=cq.Workplane('XY').box(85,56,1.6,centered=(True,True,False)).translate((0,0,11))
for x,y in pi_holes:
    pi_ref=pi_ref.cut(cq.Workplane('XY').center(x,y).circle(1.35).extrude(2).translate((0,0,10.9)))
# Estimated cooler clearance placeholder, to be replaced with cooler actual model when available.
pi_cooler_env=cq.Workplane('XY').box(66,48,20,centered=(True,True,False)).translate((0,0,12.6))
# Mounting bracket CONCEPT, detachable: 70 x 28 x 5 plate, pair of M4 clearance holes 30 mm apart.
# Not structurally analysed; installer must engineer bracket-to-enclosure attachment.
bracket=cq.Workplane('XY').box(70,28,5,centered=(True,True,False))
for x in (-15,15):bracket=bracket.cut(cq.Workplane('XY').center(x,0).circle(2.25).extrude(5.5))
parts={'Radar_Enclosure_Base':radar,'Radar_Open_Antenna_Lid':radar_lid,'Pi5_Enclosure_Base':pi,
       'Pi5_Vented_Lid':pi_lid,'Pi5_Board_Reference_Only':pi_ref,'Mount_Bracket_Concept':bracket}
for name,obj in parts.items():
    cq.exporters.export(obj,str(D/f'{name}.step'))
    if 'Reference' not in name:
        cq.exporters.export(obj,str(D/f'{name}.stl'),tolerance=0.08,angularTolerance=.1)
    print(name,'volume',round(obj.val().Volume(),1))

# Lightweight assembly; components are independent shells, not merged.
ass=cq.Assembly(name='RadarStation_Two_Module_V02')
for name,obj,shift,color in [
    ('Radar_Base',radar,(0,0,0),cq.Color(.15,.35,.44)),
    ('Radar_Aperture_Lid',radar_lid,(0,0,0),cq.Color(.55,.7,.75)),
    ('Pi_Base',pi,(145,0,0),cq.Color(.21,.35,.40)),
    ('Pi_Lid',pi_lid,(145,0,0),cq.Color(.55,.7,.75)),
    ('Pi_Board_Dimensional_Proxy',pi_ref,(145,0,0),cq.Color(.15,.5,.3)),
    ('Bracket_UNMOUNTED',bracket,(0,0,-20),cq.Color(.5,.5,.5))]:
    ass.add(obj,name=name,loc=cq.Location(cq.Vector(*shift)),color=color)
ass.save(str(D/'RadarStation_Two_Module_V02_Concept_Assembly.step'))

# Integrated TI reference assembly: original 1391-body manufacturer CAD imported with correct board origin
# Compounds may produce a larger STEP; software may take time to display all electronics details.
if TI.exists():
    print('Importing original TI 3D STEP to create electronics-inclusive assembly...',flush=True)
    reader=STEPControl_Reader()
    assert reader.ReadFile(str(TI))==IFSelect_RetDone
    reader.TransferRoots()
    ti_shape=cq.Shape.cast(reader.OneShape())
    radarass=cq.Assembly(name='RadarStation_Radar_TiBoard_Assembly_V02')
    radarass.add(radar,name='Original_Radar_Base',color=cq.Color(.13,.3,.4))
    radarass.add(radar_lid,name='Original_Open_Aperture_Lid',color=cq.Color(.5,.7,.75))
    radarass.add(ti_shape,name='TI_RevC_Board_Manufacturer_Reference',loc=cq.Location(cq.Vector(TI_XSHIFT,TI_YSHIFT,TI_ZSHIFT)),color=cq.Color(.2,.55,.3))
    radarass.save(str(D/'Radar_Assembly_With_TI_RevC_Electronics.step'))
    print('TI assembly saved',flush=True)
print('ALL DONE')