import tkinter as tk
from tkinter import filedialog, messagebox
import zipfile
import os
from datetime import datetime, timezone



def gerar_core_xml(title, creator, keywords, description):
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
  <cp:category>Currículo</cp:category>
  <dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created>
  <dcterms:modified xsi:type="dcterms:W3CDTF">{now}</dcterms:modified>
</cp:coreProperties>'''


def selecionar_arquivo():
    caminho = filedialog.askopenfilename(filetypes=[("Word Documents", "*.docx")])
    if caminho:
        entrada_arquivo.delete(0, tk.END)
        entrada_arquivo.insert(0, caminho)


def atualizar():
    arquivo = entrada_arquivo.get().strip()
    title = entrada_titulo.get().strip()
    creator = entrada_nome.get().strip()
    keywords = entrada_keywords.get().strip()
    description = entrada_descricao.get().strip()

    if not arquivo or not title or not creator or not keywords or not description:
        messagebox.showerror("Erro", "Preencha todos os campos!")
        return

    if not arquivo.endswith(".docx"):
        messagebox.showerror("Erro", "O arquivo precisa ser um .docx!")
        return

    try:
        temp = arquivo.replace(".docx", "_temp.docx")
        novo_core = gerar_core_xml(title, creator, keywords, description)

        with zipfile.ZipFile(arquivo, 'r') as zin:
            with zipfile.ZipFile(temp, 'w', zipfile.ZIP_DEFLATED) as zout:
                for item in zin.infolist():
                    if item.filename == "docProps/core.xml":
                        zout.writestr(item, novo_core)
                    else:
                        zout.writestr(item, zin.read(item.filename))

        os.replace(temp, arquivo)
        messagebox.showinfo("Sucesso", "✅ Metadados atualizados com sucesso!")

    except Exception as e:
        messagebox.showerror("Erro", f"Algo deu errado:\n{e}")


# ─── Interface ───────────────────────────────────────────────────────────────

janela = tk.Tk()
janela.title("Editor de Metadados para Currículo")
janela.resizable(False, False)
janela.configure(padx=20, pady=20)

campos = [
    ("Arquivo .docx:", None),
    ("Título da vaga:", None),
    ("Seu nome completo:", None),
    ("Palavras-chave:", None),
    ("Descrição breve:", None),
]

tk.Label(janela, text="Editor de Metadados para Currículo", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=3, pady=(0, 15))

tk.Label(janela, text="Arquivo .docx:").grid(row=1, column=0, sticky="e", pady=5)
entrada_arquivo = tk.Entry(janela, width=40)
entrada_arquivo.grid(row=1, column=1, pady=5, padx=5)
tk.Button(janela, text="📂", command=selecionar_arquivo).grid(row=1, column=2)

tk.Label(janela, text="Título da vaga:").grid(row=2, column=0, sticky="e", pady=5)
entrada_titulo = tk.Entry(janela, width=40)
entrada_titulo.grid(row=2, column=1, pady=5, padx=5)

tk.Label(janela, text="Seu nome completo:").grid(row=3, column=0, sticky="e", pady=5)
entrada_nome = tk.Entry(janela, width=40)
entrada_nome.grid(row=3, column=1, pady=5, padx=5)

tk.Label(janela, text="Palavras-chave:").grid(row=4, column=0, sticky="e", pady=5)
entrada_keywords = tk.Entry(janela, width=40)
entrada_keywords.grid(row=4, column=1, pady=5, padx=5)

tk.Label(janela, text="Descrição breve:").grid(row=5, column=0, sticky="e", pady=5)
entrada_descricao = tk.Entry(janela, width=40)
entrada_descricao.grid(row=5, column=1, pady=5, padx=5)

tk.Button(janela, text="✅ Atualizar Metadados", command=atualizar, bg="#2E75B6", fg="white", font=("Arial", 11, "bold"), padx=10, pady=5).grid(row=6, column=0, columnspan=3, pady=15)

janela.mainloop()