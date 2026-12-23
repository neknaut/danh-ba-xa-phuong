"""Small OOXML workbook. All cells are literal strings to preserve codes."""
from xml.sax.saxutils import escape
from zipfile import ZipFile, ZIP_DEFLATED

NS = "http://schemas.openxmlformats.org/"
SHEET = NS + "spreadsheetml/2006/main"
REL = NS + "officeDocument/2006/relationships"


def workbook(path, rows):
    with ZipFile(path, "w", ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", f'''<Types xmlns="{NS}package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
</Types>''')
        for name, kind, target in [("_rels/.rels", "officeDocument", "xl/workbook.xml"),
                                   ("xl/_rels/workbook.xml.rels", "worksheet", "worksheets/sheet1.xml")]:
            z.writestr(name, f'<Relationships xmlns="{NS}package/2006/relationships">'
                       f'<Relationship Id="rId1" Type="{REL}/{kind}" Target="{target}"/></Relationships>')
        z.writestr("xl/workbook.xml", f'<workbook xmlns="{SHEET}" xmlns:r="{REL}"><sheets>'
                   '<sheet name="Danh mục" sheetId="1" r:id="rId1"/></sheets></workbook>')
        body = "".join("<row>" + "".join(f'<c t="inlineStr"><is><t>{escape(v)}</t></is></c>'
                                          for v in row) + "</row>" for row in rows)
        z.writestr("xl/worksheets/sheet1.xml",
                   f'<worksheet xmlns="{SHEET}"><sheetData>{body}</sheetData></worksheet>')
