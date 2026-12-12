#!/usr/bin/env python3
"""Build a Visio stencil (.vssx) from SVG drawings.

Usage: build_vssx.py spec.json out.vssx
spec.json:
{
  "title": "APC SRT3000RMXLA",
  "masters": [
    {"name": "SRT3000RMXLA Front", "svg": "front.svg", "width_in": 19.0, "height_in": 3.5,
     "props": {"Manufacturer": "APC", "Model": "SRT3000RMXLA", ...}}
  ]
}
Each master is a foreign (PNG) shape rendered from the SVG at high DPI, sized to real
dimensions, with Shape Data (Property section) from "props". Requires rsvg-convert + Pillow.
"""
import json, os, subprocess, sys, tempfile, uuid, zipfile, io, base64

_FIXED = (2026, 1, 1, 0, 0, 0)


class StableZip(zipfile.ZipFile):
    """ZipFile with fixed timestamps so identical content gives identical bytes."""
    def writestr(self, name, data, *a, **k):
        if isinstance(name, str):
            name = zipfile.ZipInfo(name, _FIXED); name.compress_type = zipfile.ZIP_DEFLATED
        return super().writestr(name, data, *a, **k)

    def write(self, filename, arcname=None, *a, **k):
        with open(filename, "rb") as f:
            return self.writestr(arcname or os.path.basename(filename), f.read())
from xml.sax.saxutils import escape as esc
from PIL import Image

NS = 'xmlns="http://schemas.microsoft.com/office/visio/2012/main" ' \
     'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xml:space="preserve"'
HDR = '<?xml version="1.0" encoding="utf-8" standalone="yes"?>\n'
DPI = 300

def guid(seed=None):
    """Deterministic GUID from a seed so rebuilds are byte-stable in git."""
    u = uuid.uuid5(uuid.NAMESPACE_URL, seed) if seed else uuid.uuid4()
    return "{" + str(u).upper() + "}"

def render(svg, w_in):
    fd, png = tempfile.mkstemp(suffix=".png"); os.close(fd)
    subprocess.run(["rsvg-convert", "-w", str(int(w_in * DPI)), svg, "-o", png], check=True)
    return png

def cell(n, v, u=None, f=None):
    a = f' U="{u}"' if u else ""
    a += f' F="{esc(f, {chr(34): "&quot;"})}"' if f else ""
    return f'<Cell N="{n}" V="{v}"{a}/>'

def props_section(props):
    rows = []
    for i, (k, v) in enumerate(props.items()):
        nm = "".join(ch for ch in k if ch.isalnum()) or f"Prop{i}"
        rows.append(f'<Row N="{nm}">{cell("Label", esc(k))}'
                    f'<Cell N="Value" V="{esc(str(v))}" U="STR"/>{cell("Type", 0)}{cell("SortKey", f"{i:02d}")}'
                    f'{cell("Invisible", 0)}</Row>')
    return f'<Section N="Property">{"".join(rows)}</Section>'

def master_xml(m):
    w, h = m["width_in"], m["height_in"]
    cells = "".join([
        cell("PinX", w/2, "IN"), cell("PinY", h/2, "IN"), cell("Width", w, "IN"), cell("Height", h, "IN"),
        cell("LocPinX", w/2, "IN", "Width*0.5"), cell("LocPinY", h/2, "IN", "Height*0.5"),
        cell("Angle", 0), cell("FlipX", 0), cell("FlipY", 0), cell("ResizeMode", 0),
        cell("ImgOffsetX", 0, "IN", "ImgWidth*0"), cell("ImgOffsetY", 0, "IN", "ImgHeight*0"),
        cell("ImgWidth", w, "IN", "Width*1"), cell("ImgHeight", h, "IN", "Height*1"),
        cell("LockAspect", 1), cell("LockRotate", 0), cell("LineWeight", 0, "PT"), cell("LinePattern", 0),
        cell("FillPattern", 0),
    ])
    # connection points at the four side midpoints (handy for cabling/power diagrams)
    conn = ('<Section N="Connection">'
            '<Row T="Connection" IX="0">' + cell("X", 0, "IN", "Width*0") + cell("Y", h/2, "IN", "Height*0.5") + '</Row>'
            '<Row T="Connection" IX="1">' + cell("X", w, "IN", "Width*1") + cell("Y", h/2, "IN", "Height*0.5") + '</Row>'
            '<Row T="Connection" IX="2">' + cell("X", w/2, "IN", "Width*0.5") + cell("Y", 0, "IN", "Height*0") + '</Row>'
            '<Row T="Connection" IX="3">' + cell("X", w/2, "IN", "Width*0.5") + cell("Y", h, "IN", "Height*1") + '</Row>'
            '</Section>')
    geom = ('<Section N="Geometry" IX="0">' + cell("NoFill", 1) + cell("NoLine", 1) + cell("NoShow", 0) +
            f'<Row T="RelMoveTo" IX="1">{cell("X",0)}{cell("Y",0)}</Row>'
            f'<Row T="RelLineTo" IX="2">{cell("X",1)}{cell("Y",0)}</Row>'
            f'<Row T="RelLineTo" IX="3">{cell("X",1)}{cell("Y",1)}</Row>'
            f'<Row T="RelLineTo" IX="4">{cell("X",0)}{cell("Y",1)}</Row>'
            f'<Row T="RelLineTo" IX="5">{cell("X",0)}{cell("Y",0)}</Row></Section>')
    return (HDR + f'<MasterContents {NS}><Shapes>'
            f'<Shape ID="5" NameU="{esc(m["name"])}" Name="{esc(m["name"])}" Type="Foreign" LineStyle="0" FillStyle="0" TextStyle="0">'
            f'{cells}{props_section(m.get("props", {}))}{conn}{geom}'
            '<ForeignData ForeignType="Bitmap" CompressionType="PNG"><Rel r:id="rId1"/></ForeignData>'
            '</Shape></Shapes></MasterContents>')

def masters_xml(ms):
    out = [HDR, f'<Masters {NS}>']
    for i, m in enumerate(ms, 1):
        w, h = m["width_in"], m["height_in"]
        out.append(
            f'<Master ID="{i}" NameU="{esc(m["name"])}" Name="{esc(m["name"])}" Prompt="{esc(m.get("prompt", ""))}" '
            f'IconSize="1" AlignName="2" MatchByName="0" IconUpdate="1" UniqueID="{guid("unique:" + m["name"])}" BaseID="{guid("base:" + m["name"])}" '
            f'PatternFlags="0" Hidden="0" MasterType="2">'
            f'<PageSheet LineStyle="0" FillStyle="0" TextStyle="0">{cell("PageWidth", w, "IN")}{cell("PageHeight", h, "IN")}'
            f'{cell("ShdwOffsetX", 0.125, "IN")}{cell("ShdwOffsetY", -0.125, "IN")}{cell("PageScale", 1, "IN")}'
            f'{cell("DrawingScale", 1, "IN")}{cell("DrawingSizeType", 4)}{cell("DrawingScaleType", 0)}'
            f'{cell("InhibitSnap", 0)}{cell("UIVisibility", 0)}</PageSheet>'
            f'<Rel r:id="rId{i}"/></Master>')
    out.append('</Masters>')
    return "".join(out)

DOCUMENT = HDR + f'''<VisioDocument {NS}>
<DocumentSettings TopPage="0" DefaultTextStyle="0" DefaultLineStyle="0" DefaultFillStyle="0" DefaultGuideStyle="0">
<GlueSettings>9</GlueSettings><SnapSettings>65847</SnapSettings><SnapExtensions>34</SnapExtensions>
<SnapAngles/><DynamicGridEnabled>1</DynamicGridEnabled><ProtectStyles>0</ProtectStyles><ProtectShapes>0</ProtectShapes>
<ProtectMasters>0</ProtectMasters><ProtectBkgnds>0</ProtectBkgnds></DocumentSettings>
<Colors><ColorEntry IX="24" RGB="#000000"/><ColorEntry IX="25" RGB="#FFFFFF"/></Colors>
<FaceNames><FaceName NameU="Calibri" UnicodeRanges="-536859905 -1073732485 9 0" CharSets="536871423 0" Panose="2 15 5 2 2 2 4 3 2 4" Flags="325"/></FaceNames>
<StyleSheets><StyleSheet ID="0" NameU="No Style" IsCustomNameU="1" Name="No Style" IsCustomName="1">
<Cell N="EnableLineProps" V="1"/><Cell N="EnableFillProps" V="1"/><Cell N="EnableTextProps" V="1"/>
<Cell N="HideForApply" V="0"/><Cell N="LineWeight" V="0.01041666666666667" U="PT"/><Cell N="LineColor" V="0"/>
<Cell N="LinePattern" V="1"/><Cell N="Rounding" V="0"/><Cell N="EndArrowSize" V="2"/><Cell N="BeginArrow" V="0"/>
<Cell N="EndArrow" V="0"/><Cell N="LineCap" V="0"/><Cell N="BeginArrowSize" V="2"/><Cell N="LineColorTrans" V="0"/>
<Cell N="CompoundType" V="0"/><Cell N="FillForegnd" V="1"/><Cell N="FillBkgnd" V="0"/><Cell N="FillPattern" V="1"/>
<Cell N="ShdwForegnd" V="0"/><Cell N="ShdwPattern" V="0"/><Cell N="FillForegndTrans" V="0"/><Cell N="FillBkgndTrans" V="0"/>
<Cell N="ShdwForegndTrans" V="0"/><Cell N="ShapeShdwType" V="0"/><Cell N="ShapeShdwOffsetX" V="0"/>
<Cell N="ShapeShdwOffsetY" V="0"/><Cell N="ShapeShdwObliqueAngle" V="0"/><Cell N="ShapeShdwScaleFactor" V="1"/>
<Cell N="ShapeShdwBlur" V="0"/><Cell N="ShapeShdwShow" V="0"/>
<Cell N="LeftMargin" V="0" U="PT"/><Cell N="RightMargin" V="0" U="PT"/><Cell N="TopMargin" V="0" U="PT"/>
<Cell N="BottomMargin" V="0" U="PT"/><Cell N="VerticalAlign" V="1"/><Cell N="TextBkgnd" V="0"/>
<Cell N="DefaultTabStop" V="0.5"/><Cell N="TextDirection" V="0"/><Cell N="TextBkgndTrans" V="0"/>
<Cell N="LockTextEdit" V="0"/><Cell N="LockVtxEdit" V="0"/><Cell N="ObjType" V="0"/>
<Section N="Character"><Row IX="0"><Cell N="Font" V="Calibri"/><Cell N="Color" V="0"/><Cell N="Style" V="0"/>
<Cell N="Case" V="0"/><Cell N="Pos" V="0"/><Cell N="FontScale" V="1"/><Cell N="Size" V="0.1666666666666667"/>
<Cell N="ColorTrans" V="0"/><Cell N="LangID" V="en-US"/></Row></Section>
<Section N="Paragraph"><Row IX="0"><Cell N="IndFirst" V="0"/><Cell N="IndLeft" V="0"/><Cell N="IndRight" V="0"/>
<Cell N="SpLine" V="-1.2"/><Cell N="SpBefore" V="0"/><Cell N="SpAfter" V="0"/><Cell N="HorzAlign" V="1"/>
<Cell N="Bullet" V="0"/><Cell N="BulletStr" V=""/></Row></Section>
</StyleSheet></StyleSheets>
<DocumentSheet NameU="TheDoc" IsCustomNameU="1" Name="TheDoc" IsCustomName="1" LineStyle="0" FillStyle="0" TextStyle="0">
<Cell N="OutputFormat" V="0"/><Cell N="LockPreview" V="0"/><Cell N="AddMarkup" V="0"/><Cell N="ViewMarkup" V="0"/>
<Cell N="DocLockReplace" V="0"/><Cell N="NoCoauth" V="0"/><Cell N="DocLockDuplicatePage" V="0"/>
<Cell N="PreviewQuality" V="0"/><Cell N="PreviewScope" V="0"/><Cell N="DocLangID" V="en-US"/></DocumentSheet>
</VisioDocument>'''

EMPTY_PAGES = (HDR + f'<Pages {NS}><Page ID="0" NameU="Page-1" Name="Page-1" ViewScale="-1" ViewCenterX="0" ViewCenterY="0">'
               '<PageSheet LineStyle="0" FillStyle="0" TextStyle="0"><Cell N="PageWidth" V="8.5"/><Cell N="PageHeight" V="11"/>'
               '<Cell N="PageScale" V="1" U="IN_F"/><Cell N="DrawingScale" V="1" U="IN_F"/><Cell N="DrawingSizeType" V="0"/>'
               '<Cell N="DrawingScaleType" V="0"/></PageSheet></Page></Pages>')
WINDOWS = HDR + f'<Windows ClientWidth="0" ClientHeight="0" {NS}/>'


def build(spec_path, out):
    if isinstance(spec_path, dict):
        spec, base = spec_path, spec_path.get("_base", ".")
    else:
        spec = json.load(open(spec_path)); base = os.path.dirname(os.path.abspath(spec_path))
    ms = spec["masters"]; n = len(ms)
    ct = [HDR, '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
          '<Default Extension="xml" ContentType="application/xml"/>',
          '<Default Extension="png" ContentType="image/png"/>',
          '<Override PartName="/visio/document.xml" ContentType="application/vnd.ms-visio.stencil.main+xml"/>',
          '<Override PartName="/visio/masters/masters.xml" ContentType="application/vnd.ms-visio.masters+xml"/>',
          '<Override PartName="/visio/pages/pages.xml" ContentType="application/vnd.ms-visio.pages+xml"/>',
          '<Override PartName="/visio/windows.xml" ContentType="application/vnd.ms-visio.windows+xml"/>',
          '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
          '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>']
    ct += [f'<Override PartName="/visio/masters/master{i}.xml" ContentType="application/vnd.ms-visio.master+xml"/>' for i in range(1, n+1)]
    ct.append('</Types>')
    R = 'http://schemas.openxmlformats.org/package/2006/relationships'
    root_rels = (HDR + f'<Relationships xmlns="{R}">'
                 '<Relationship Id="rId1" Type="http://schemas.microsoft.com/visio/2010/relationships/document" Target="visio/document.xml"/>'
                 '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
                 '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
                 '</Relationships>')
    doc_rels = (HDR + f'<Relationships xmlns="{R}"><Relationship Id="rId1" '
                'Type="http://schemas.microsoft.com/visio/2010/relationships/masters" Target="masters/masters.xml"/>'
                '<Relationship Id="rId2" Type="http://schemas.microsoft.com/visio/2010/relationships/pages" Target="pages/pages.xml"/>'
                '<Relationship Id="rId3" Type="http://schemas.microsoft.com/visio/2010/relationships/windows" Target="windows.xml"/>'
                '</Relationships>')
    mrels = HDR + f'<Relationships xmlns="{R}">' + "".join(
        f'<Relationship Id="rId{i}" Type="http://schemas.microsoft.com/visio/2010/relationships/master" Target="master{i}.xml"/>'
        for i in range(1, n+1)) + '</Relationships>'
    core = (HDR + '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
            f'<dc:title>{esc(spec.get("title", "Stencil"))}</dc:title><dc:creator>{esc(spec.get("author", "Cody White"))}</dc:creator>'
            '</cp:coreProperties>')
    app = (HDR + '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
           '<Application>Microsoft Visio</Application><Template></Template></Properties>')
    with StableZip(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", "".join(ct))
        z.writestr("_rels/.rels", root_rels)
        z.writestr("docProps/core.xml", core); z.writestr("docProps/app.xml", app)
        z.writestr("visio/document.xml", DOCUMENT)
        z.writestr("visio/_rels/document.xml.rels", doc_rels)
        z.writestr("visio/pages/pages.xml", EMPTY_PAGES)
        z.writestr("visio/windows.xml", WINDOWS)
        z.writestr("visio/masters/masters.xml", masters_xml(ms))
        z.writestr("visio/masters/_rels/masters.xml.rels", mrels)
        for i, m in enumerate(ms, 1):
            png = render(os.path.join(base, m["svg"]), m["width_in"])
            z.write(png, f"visio/media/image{i}.png"); os.remove(png)
            z.writestr(f"visio/masters/master{i}.xml", master_xml(m))
            z.writestr(f"visio/masters/_rels/master{i}.xml.rels",
                       HDR + f'<Relationships xmlns="{R}"><Relationship Id="rId1" '
                       'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
                       f'Target="../media/image{i}.png"/></Relationships>')
    print("wrote", out)


def build_sample_vsdx(spec_path, out):
    """Drawing with every master instanced on one page (for verification / quick use)."""
    import re
    tmp = out + ".stencil.tmp"; build(spec_path, tmp)
    src = zipfile.ZipFile(tmp)
    spec = spec_path if isinstance(spec_path, dict) else json.load(open(spec_path)); ms = spec["masters"]
    R = 'http://schemas.openxmlformats.org/package/2006/relationships'
    pw = max(m["width_in"] for m in ms) + 2; ph = sum(m["height_in"] + 1 for m in ms) + 1
    shapes, y = [], ph - 1
    for i, m in enumerate(ms, 1):
        y -= m["height_in"] / 2
        shapes.append(f'<Shape ID="{i}" Type="Foreign" Master="{i}">{cell("PinX", pw/2, "IN")}{cell("PinY", y, "IN")}</Shape>')
        y -= m["height_in"] / 2 + 1
    page = (HDR + f'<PageContents {NS}><Shapes>' + "".join(shapes) + '</Shapes></PageContents>')
    pages = (HDR + f'<Pages {NS}><Page ID="0" NameU="Page-1" Name="Page-1" ViewScale="-1" ViewCenterX="{pw/2}" ViewCenterY="{ph/2}">'
             f'<PageSheet LineStyle="0" FillStyle="0" TextStyle="0">{cell("PageWidth", pw, "IN")}{cell("PageHeight", ph, "IN")}'
             f'{cell("PageScale", 1, "IN")}{cell("DrawingScale", 1, "IN")}{cell("DrawingSizeType", 0)}</PageSheet>'
             '<Rel r:id="rId1"/></Page></Pages>')
    with StableZip(out, "w", zipfile.ZIP_DEFLATED) as z:
        for n in src.namelist():
            d = src.read(n)
            if n == "[Content_Types].xml":
                d = d.decode().replace("vnd.ms-visio.stencil.main+xml", "vnd.ms-visio.drawing.main+xml").replace(
                    "</Types>", '<Override PartName="/visio/pages/page1.xml" ContentType="application/vnd.ms-visio.page+xml"/></Types>').encode()
            elif n == "visio/pages/pages.xml":
                continue  # replaced by the sample page list below
            z.writestr(n, d)
        z.writestr("visio/pages/pages.xml", pages)
        z.writestr("visio/pages/_rels/pages.xml.rels", HDR + f'<Relationships xmlns="{R}"><Relationship Id="rId1" Type="http://schemas.microsoft.com/visio/2010/relationships/page" Target="page1.xml"/></Relationships>')
        z.writestr("visio/pages/page1.xml", page)
        z.writestr("visio/pages/_rels/page1.xml.rels", HDR + f'<Relationships xmlns="{R}">' + "".join(
            f'<Relationship Id="rId{i}" Type="http://schemas.microsoft.com/visio/2010/relationships/master" Target="../masters/master{i}.xml"/>'
            for i in range(1, len(ms)+1)) + '</Relationships>')
    src.close(); os.remove(tmp); print("wrote", out)

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
    if len(sys.argv) > 3: build_sample_vsdx(sys.argv[1], sys.argv[3])
