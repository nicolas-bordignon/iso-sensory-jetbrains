#!/usr/bin/env python3
"""Gera o link do Firefox Color com o tema ISO-SENSORY (vault: Tema ISO-SENSORY).
Mesma codificação do site (json-url, codec "lzma"): msgpack → LZMA (formato do LZMA-JS) → base64 url-safe."""
import base64, lzma, struct, sys
import msgpack

P = dict(bg="21242B", surface="282C34", overlay="393D45", fg="C1C6D0", comment="7F848E",
         blue="6699CC", yellow="CDA861")
rgb = lambda k: dict(zip("rgb", bytes.fromhex(P[k])))
mapa = {
    "frame": "bg", "frame_inactive": "bg", "tab_background_text": "fg", "tab_background_separator": "overlay",
    "toolbar": "surface", "toolbar_text": "fg", "tab_selected": "surface", "tab_text": "fg",
    "tab_line": "blue", "tab_loading": "blue", "icons": "fg", "icons_attention": "yellow",
    "toolbar_field": "bg", "toolbar_field_text": "fg", "toolbar_field_focus": "bg", "toolbar_field_text_focus": "fg",
    "toolbar_field_border": "overlay", "toolbar_field_border_focus": "blue", "toolbar_field_separator": "overlay",
    "toolbar_field_highlight": "blue", "toolbar_field_highlight_text": "bg",
    "toolbar_top_separator": "bg", "toolbar_bottom_separator": "overlay", "toolbar_vertical_separator": "overlay",
    "button_background_hover": "overlay", "button_background_active": "overlay",
    "popup": "surface", "popup_text": "fg", "popup_border": "overlay", "popup_highlight": "blue", "popup_highlight_text": "bg",
    "sidebar": "bg", "sidebar_text": "fg", "sidebar_border": "overlay", "sidebar_highlight": "blue", "sidebar_highlight_text": "bg",
    "ntp_background": "bg", "ntp_text": "fg",
}
tema = {"colors": {k: rgb(v) for k, v in mapa.items()}, "images": {"additional_backgrounds": []}, "title": "ISO-SENSORY"}

dados = msgpack.packb(tema)
# LZMA-JS grava o tamanho descomprimido no cabeçalho; o Python grava "desconhecido": troca pelos 8 bytes reais
comp = lzma.compress(dados, format=lzma.FORMAT_ALONE, preset=9)
comp = comp[:5] + struct.pack("<Q", len(dados)) + comp[13:]
url = "https://color.firefox.com/?theme=" + base64.urlsafe_b64encode(comp).decode().rstrip("=")

# validação: decodifica de volta e compara
volta = base64.urlsafe_b64decode(url.split("theme=")[1] + "==")
assert msgpack.unpackb(lzma.decompress(volta, format=lzma.FORMAT_ALONE)) == tema
print(url)
