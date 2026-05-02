import zipfile
import os
from datetime import datetime, timezone


def gerar_core_xml(title, creator, keywords, description, category):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
  xmlns:dc="http://purl.org/dc/elements/1.1/"
  xmlns:dcterms="http://purl.org/dc/terms/"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>{title}</dc:title>
  <dc:creator>{creator}</dc:creator>
  <cp:keywords>{keywords}</cp:keywords>
  <cp:description>{description}</cp:description>
  <cp:category>{category}</cp:category>
  <dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created>
  <dcterms:modified xsi:type="dcterms:W3CDTF">{now}</dcterms:modified>
</cp:coreProperties>'''


def editar_metadados(arquivo, title, creator, keywords, description, category):
    temp = arquivo.replace(".docx", "_temp.docx")
    novo_core = gerar_core_xml(title, creator, keywords, description, category)

    with zipfile.ZipFile(arquivo, 'r') as zin:
        with zipfile.ZipFile(temp, 'w', zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                if item.filename == "docProps/core.xml":
                    zout.writestr(item, novo_core)
                else:
                    zout.writestr(item, zin.read(item.filename))

    os.replace(temp, arquivo)
    print(f"✅ Metadados atualizados: {arquivo}")


print("=" * 50)
print("  Editor de Metadados para Currículo (.docx)")
print("  Melhore seu currículo para passar pelo ATS!")
print("=" * 50)
print()

arquivo = input("Caminho do arquivo .docx: ").strip()

if not arquivo.endswith(".docx"):
    print("❌ Erro: o arquivo precisa ser um .docx!")
else:
    title = input("Título (nome da vaga exata): ").strip()
    creator = input("Seu nome completo: ").strip()
    keywords = input("Palavras-chave (separadas por vírgula): ").strip()
    description = input("Descrição breve: ").strip()
    category = "Currículo"

    editar_metadados(arquivo, title, creator, keywords, description, category)