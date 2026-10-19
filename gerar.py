#!/usr/bin/env python3
"""Gera o tema ISO-SENSORY para JetBrains/Android Studio (esquema do editor + tema de UI).
Especificação: vault "20 Areas/21 Pessoal/Tema ISO-SENSORY.md". Só cores da paleta."""
import json, os
P = dict(bg="21242B", surface="282C34", overlay="393D45", fg="C1C6D0", comment="7F848E",
         blue="6699CC", green="66B285", red="D9737F", yellow="CDA861", magenta="B48EAD", cyan="56B6C2", orange="D19A66")
AQUI = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- esquema do editor (.icls/.xml)
cores = {  # chaves de <colors>
    "CARET_COLOR": P["fg"], "CARET_ROW_COLOR": P["surface"], "CONSOLE_BACKGROUND_KEY": P["bg"],
    "GUTTER_BACKGROUND": P["bg"], "LINE_NUMBERS_COLOR": P["comment"], "LINE_NUMBER_ON_CARET_ROW_COLOR": P["fg"],
    "INDENT_GUIDE": P["overlay"], "SELECTED_INDENT_GUIDE": P["comment"], "RIGHT_MARGIN_COLOR": P["overlay"],
    "SELECTION_BACKGROUND": P["overlay"], "SELECTION_FOREGROUND": "", "TEARLINE_COLOR": P["overlay"],
    "SELECTED_TEARLINE_COLOR": P["comment"], "METHOD_SEPARATORS_COLOR": P["overlay"], "WHITESPACES": P["overlay"],
    "DOCUMENTATION_COLOR": P["surface"], "LOOKUP_COLOR": P["surface"], "NOTIFICATION_BACKGROUND": P["surface"],
    "INFORMATION_HINT": P["surface"], "QUESTION_HINT": P["surface"], "ERROR_HINT": P["surface"],
    "FILESTATUS_ADDED": P["green"], "FILESTATUS_MODIFIED": P["blue"], "FILESTATUS_DELETED": P["comment"],
    "FILESTATUS_UNKNOWN": P["red"], "FILESTATUS_IGNORED": P["comment"], "FILESTATUS_MERGED": P["magenta"],
    "ADDED_LINES_COLOR": P["green"], "MODIFIED_LINES_COLOR": P["blue"], "DELETED_LINES_COLOR": P["comment"],
    "VCS_ANNOTATIONS_COLOR_1": P["surface"], "VISUAL_INDENT_GUIDE": P["overlay"],
    "ScrollBar.Mac.thumbColor": P["overlay"], "ScrollBar.thumbColor": P["overlay"],
}
def a(fg=None, bg=None, fonte=None, efeito=None, cor_efeito=None, stripe=None):
    return dict(fg=fg, bg=bg, fonte=fonte, efeito=efeito, cor_efeito=cor_efeito, stripe=stripe)
NEGRITO, ITALICO = 1, 2
atributos = {
    # base
    "TEXT": a(P["fg"], P["bg"]), "DEFAULT_IDENTIFIER": a(P["fg"]), "IDENTIFIER_UNDER_CARET_ATTRIBUTES": a(bg=P["overlay"]),
    "WRITE_IDENTIFIER_UNDER_CARET_ATTRIBUTES": a(bg=P["overlay"], efeito=1, cor_efeito=P["yellow"]),
    "SEARCH_RESULT_ATTRIBUTES": a(P["bg"], P["yellow"]), "WRITE_SEARCH_RESULT_ATTRIBUTES": a(P["bg"], P["orange"]),
    "TEXT_SEARCH_RESULT_ATTRIBUTES": a(P["bg"], P["yellow"]), "MATCHED_BRACE_ATTRIBUTES": a(P["blue"], P["overlay"], NEGRITO),
    "UNMATCHED_BRACE_ATTRIBUTES": a(P["bg"], P["red"]), "TODO_DEFAULT_ATTRIBUTES": a(P["yellow"], fonte=ITALICO),
    "HYPERLINK_ATTRIBUTES": a(P["cyan"], efeito=1, cor_efeito=P["cyan"]), "FOLLOWED_HYPERLINK_ATTRIBUTES": a(P["magenta"], efeito=1, cor_efeito=P["magenta"]),
    "FOLDED_TEXT_ATTRIBUTES": a(P["comment"], P["surface"]), "INJECTED_LANGUAGE_FRAGMENT": a(bg=P["surface"]),
    "LIVE_TEMPLATE_ATTRIBUTES": a(efeito=0, cor_efeito=P["blue"]), "BREAKPOINT_ATTRIBUTES": a(bg=P["surface"], stripe=P["red"]),
    "EXECUTIONPOINT_ATTRIBUTES": a(P["bg"], P["blue"]),
    # comentários e documentação (só informação secundária)
    "DEFAULT_LINE_COMMENT": a(P["comment"], fonte=ITALICO), "DEFAULT_BLOCK_COMMENT": a(P["comment"], fonte=ITALICO),
    "DEFAULT_DOC_COMMENT": a(P["comment"], fonte=ITALICO), "DEFAULT_DOC_COMMENT_TAG": a(P["comment"], fonte=ITALICO | NEGRITO),
    "DEFAULT_DOC_COMMENT_TAG_VALUE": a(P["cyan"], fonte=ITALICO), "DEFAULT_DOC_MARKUP": a(P["comment"]),
    # tokens gerais
    "DEFAULT_KEYWORD": a(P["magenta"]), "DEFAULT_STRING": a(P["green"]), "DEFAULT_VALID_STRING_ESCAPE": a(P["cyan"]),
    "DEFAULT_INVALID_STRING_ESCAPE": a(P["red"], efeito=2, cor_efeito=P["red"]), "DEFAULT_NUMBER": a(P["orange"]),
    "DEFAULT_CONSTANT": a(P["orange"]), "DEFAULT_STATIC_FIELD": a(P["orange"]), "DEFAULT_INSTANCE_FIELD": a(P["fg"]),
    "DEFAULT_FUNCTION_DECLARATION": a(P["blue"]), "DEFAULT_FUNCTION_CALL": a(P["blue"]), "DEFAULT_STATIC_METHOD": a(P["blue"], fonte=ITALICO),
    "DEFAULT_INSTANCE_METHOD": a(P["blue"]), "DEFAULT_CLASS_NAME": a(P["cyan"]), "DEFAULT_CLASS_REFERENCE": a(P["cyan"]),
    "DEFAULT_INTERFACE_NAME": a(P["cyan"], fonte=ITALICO), "DEFAULT_PARAMETER": a(P["fg"]), "DEFAULT_LOCAL_VARIABLE": a(P["fg"]),
    "DEFAULT_GLOBAL_VARIABLE": a(P["orange"]), "DEFAULT_METADATA": a(P["yellow"]), "DEFAULT_LABEL": a(P["yellow"]),
    "DEFAULT_PREDEFINED_SYMBOL": a(P["cyan"]), "DEFAULT_OPERATION_SIGN": a(P["fg"]), "DEFAULT_BRACES": a(P["fg"]),
    "DEFAULT_BRACKETS": a(P["fg"]), "DEFAULT_PARENTHS": a(P["fg"]), "DEFAULT_COMMA": a(P["fg"]), "DEFAULT_DOT": a(P["fg"]),
    "DEFAULT_SEMICOLON": a(P["fg"]), "DEFAULT_TAG": a(P["red"]), "DEFAULT_ATTRIBUTE": a(P["orange"]), "DEFAULT_ENTITY": a(P["cyan"]),
    "DEFAULT_TEMPLATE_LANGUAGE_COLOR": a(bg=P["surface"]),
    # Kotlin
    "KOTLIN_KEYWORD": a(P["magenta"]), "KOTLIN_BUILTIN_ANNOTATION": a(P["magenta"]), "KOTLIN_SOFT_KEYWORD": a(P["magenta"]),
    "KOTLIN_ANNOTATION": a(P["yellow"]), "KOTLIN_ANNOTATION_ATTRIBUTE_NAME_ATTRIBUTES": a(P["yellow"]),
    "KOTLIN_LABEL": a(P["yellow"]), "KOTLIN_FUNCTION_DECLARATION": a(P["blue"]), "KOTLIN_FUNCTION_CALL": a(P["blue"]),
    "KOTLIN_PACKAGE_FUNCTION_CALL": a(P["blue"], fonte=ITALICO), "KOTLIN_EXTENSION_FUNCTION_CALL": a(P["blue"], fonte=ITALICO),
    "KOTLIN_CONSTRUCTOR": a(P["cyan"]), "KOTLIN_CLASS": a(P["cyan"]), "KOTLIN_TYPE_PARAMETER": a(P["cyan"], fonte=ITALICO),
    "KOTLIN_TYPE_ALIAS": a(P["cyan"]), "KOTLIN_ENUM_ENTRY": a(P["orange"]), "KOTLIN_OBJECT": a(P["cyan"]),
    "KOTLIN_INSTANCE_PROPERTY": a(P["fg"]), "KOTLIN_PACKAGE_PROPERTY": a(P["orange"]), "KOTLIN_BACKING_FIELD_VARIABLE": a(P["fg"]),
    "KOTLIN_MUTABLE_VARIABLE": a(efeito=1, cor_efeito=P["comment"]), "KOTLIN_PARAMETER": a(P["fg"]),
    "KOTLIN_NAMED_ARGUMENT": a(P["orange"]), "KOTLIN_SMART_CAST_VALUE": a(bg=P["surface"]), "KOTLIN_SMART_CAST_RECEIVER": a(bg=P["surface"]),
    "KOTLIN_CLOSURE_DEFAULT_PARAMETER": a(P["orange"], fonte=ITALICO), "KOTLIN_STRING_ESCAPE": a(P["cyan"]),
    "KOTLIN_DSL_STYLE1": a(P["blue"]), "KOTLIN_DSL_STYLE2": a(P["cyan"]), "KOTLIN_DSL_STYLE3": a(P["green"]), "KOTLIN_DSL_STYLE4": a(P["orange"]),
    # Java
    "ANNOTATION_NAME_ATTRIBUTES": a(P["yellow"]), "ANNOTATION_ATTRIBUTE_NAME_ATTRIBUTES": a(P["yellow"]),
    "STATIC_FINAL_FIELD_ATTRIBUTES": a(P["orange"], fonte=ITALICO), "ENUM_CONST": a(P["orange"]), "TYPE_PARAMETER_NAME_ATTRIBUTES": a(P["cyan"], fonte=ITALICO),
    "ABSTRACT_CLASS_NAME_ATTRIBUTES": a(P["cyan"], fonte=ITALICO), "IMPLICIT_ANONYMOUS_CLASS_PARAMETER_ATTRIBUTES": a(P["fg"]),
    "REASSIGNED_LOCAL_VARIABLE_ATTRIBUTES": a(efeito=1, cor_efeito=P["comment"]), "REASSIGNED_PARAMETER_ATTRIBUTES": a(efeito=1, cor_efeito=P["comment"]),
    # XML (layouts, manifest)
    "XML_TAG": a(P["fg"]), "XML_TAG_NAME": a(P["red"]), "XML_ATTRIBUTE_NAME": a(P["orange"]), "XML_ATTRIBUTE_VALUE": a(P["green"]),
    "XML_NS_PREFIX": a(P["magenta"]), "XML_PROLOGUE": a(P["comment"]), "XML_ENTITY_REFERENCE": a(P["cyan"]), "XML_TAG_DATA": a(P["fg"]),
    "HTML_TAG_NAME": a(P["red"]), "HTML_ATTRIBUTE_NAME": a(P["orange"]), "HTML_ATTRIBUTE_VALUE": a(P["green"]),
    # JSON / properties / Gradle
    "JSON.PROPERTY_KEY": a(P["blue"]), "JSON.KEYWORD": a(P["orange"]), "PROPERTIES.KEY": a(P["blue"]), "PROPERTIES.VALUE": a(P["green"]),
    # erros e avisos
    "ERRORS_ATTRIBUTES": a(efeito=2, cor_efeito=P["red"], stripe=P["red"]), "WRONG_REFERENCES_ATTRIBUTES": a(P["red"]),
    "WARNING_ATTRIBUTES": a(efeito=2, cor_efeito=P["yellow"], stripe=P["yellow"]), "GENERIC_SERVER_ERROR_OR_WARNING": a(efeito=2, cor_efeito=P["orange"], stripe=P["orange"]),
    "WEAK_WARNING_ATTRIBUTES": a(efeito=2, cor_efeito=P["comment"]), "INFO_ATTRIBUTES": a(efeito=2, cor_efeito=P["comment"]),
    "NOT_USED_ELEMENT_ATTRIBUTES": a(P["comment"]), "DEPRECATED_ATTRIBUTES": a(efeito=3, cor_efeito=P["comment"]),
    "MARKED_FOR_REMOVAL_ATTRIBUTES": a(efeito=3, cor_efeito=P["red"]), "TYPO": a(efeito=2, cor_efeito=P["comment"]),
    "INLINE_PARAMETER_HINT": a(P["comment"], P["surface"]), "INLINE_PARAMETER_HINT_HIGHLIGHTED": a(P["fg"], P["overlay"]),
    "INLAY_DEFAULT": a(P["comment"], P["surface"]), "INLAY_TEXT_WITHOUT_BACKGROUND": a(P["comment"]),
    # console e diff
    "CONSOLE_NORMAL_OUTPUT": a(P["fg"]), "CONSOLE_ERROR_OUTPUT": a(P["red"]), "CONSOLE_SYSTEM_OUTPUT": a(P["comment"]),
    "CONSOLE_USER_INPUT": a(P["green"], fonte=ITALICO), "LOG_ERROR_OUTPUT": a(P["red"]), "LOG_WARNING_OUTPUT": a(P["yellow"]),
    "LOG_INFO_OUTPUT": a(P["fg"]), "LOG_DEBUG_OUTPUT": a(P["comment"]), "LOG_VERBOSE_OUTPUT": a(P["comment"]),
    "CONSOLE_BLACK_OUTPUT": a(P["surface"]), "CONSOLE_RED_OUTPUT": a(P["red"]), "CONSOLE_GREEN_OUTPUT": a(P["green"]),
    "CONSOLE_YELLOW_OUTPUT": a(P["yellow"]), "CONSOLE_BLUE_OUTPUT": a(P["blue"]), "CONSOLE_MAGENTA_OUTPUT": a(P["magenta"]),
    "CONSOLE_CYAN_OUTPUT": a(P["cyan"]), "CONSOLE_WHITE_OUTPUT": a(P["fg"]), "CONSOLE_GRAY_OUTPUT": a(P["comment"]),
    "CONSOLE_DARKGRAY_OUTPUT": a(P["comment"]),
    # diff: fundo Surface (sem tons fora da paleta), a cor fica na faixa lateral
    "DIFF_INSERTED": a(bg=P["surface"], stripe=P["green"]), "DIFF_MODIFIED": a(bg=P["surface"], stripe=P["blue"]),
    "DIFF_DELETED": a(bg=P["surface"], stripe=P["comment"]), "DIFF_CONFLICT": a(bg=P["surface"], stripe=P["red"]),
}

def esquema(nome):
    l = [f'<scheme name="{nome}" version="142" parent_scheme="Darcula">',
         '  <metaInfo>', '    <property name="created">2026-10-19</property>', '    <property name="ide">AndroidStudio</property>',
         '    <property name="description">ISO-SENSORY: paleta de acessibilidade (vault: Tema ISO-SENSORY)</property>', '  </metaInfo>',
         '  <colors>']
    l += [f'    <option name="{k}" value="{v}" />' for k, v in cores.items()]
    l += ['  </colors>', '  <attributes>']
    for k, v in atributos.items():
        l.append(f'    <option name="{k}">'); l.append('      <value>')
        for campo, chave in (("fg", "FOREGROUND"), ("bg", "BACKGROUND"), ("fonte", "FONT_TYPE"), ("cor_efeito", "EFFECT_COLOR"),
                             ("efeito", "EFFECT_TYPE"), ("stripe", "ERROR_STRIPE_COLOR")):
            if v.get(campo) is not None:
                l.append(f'        <option name="{chave}" value="{v[campo]}" />')
        l.append('      </value>'); l.append('    </option>')
    l += ['  </attributes>', '</scheme>']
    return "\n".join(l) + "\n"

open(os.path.join(AQUI, "src/themes/ISO-SENSORY.xml"), "w").write(esquema("ISO-SENSORY"))
open(os.path.join(AQUI, "ISO-SENSORY.icls"), "w").write(esquema("ISO-SENSORY"))

# ---------------------------------------------------------------- tema de UI
h = lambda k: "#" + P[k]
tema = {
    "name": "ISO-SENSORY", "dark": True, "author": "Nícolas Bordignon", "editorScheme": "/themes/ISO-SENSORY.xml",
    "colors": {k: h(k) for k in P},
    "ui": {
        "*": {"background": h("bg"), "foreground": h("fg"), "infoForeground": h("comment"), "disabledForeground": h("comment"),
              "selectionBackground": h("blue"), "selectionForeground": h("bg"), "selectionInactiveBackground": h("overlay"),
              "selectionBackgroundInactive": h("overlay"), "selectionInactiveForeground": h("fg"), "hoverBackground": h("overlay"),
              "borderColor": h("overlay"), "separatorColor": h("overlay"), "focusColor": h("blue"), "focusedBorderColor": h("blue"),
              "inactiveBackground": h("bg"), "lightSelectionBackground": h("overlay"), "acceleratorForeground": h("comment"),
              "acceleratorSelectionForeground": h("bg"), "errorForeground": h("red"), "underlinedTabBackground": h("surface"),
              "underlineColor": h("blue"), "arc": 0},
        "MainToolbar": {"background": h("bg"), "inactiveBackground": h("bg"), "Dropdown.hoverBackground": h("overlay"),
                        "Icon.hoverBackground": h("overlay")},
        "MainWindow.Tab": {"background": h("bg"), "selectedBackground": h("surface"), "hoverBackground": h("overlay"),
                           "selectedForeground": h("fg"), "foreground": h("comment")},
        "ToolWindow": {"background": h("bg"), "Header.background": h("surface"), "Header.inactiveBackground": h("bg"),
                       "HeaderTab.selectedInactiveBackground": h("overlay"), "HeaderTab.hoverBackground": h("overlay"),
                       "Button.selectedBackground": h("overlay"), "Button.hoverBackground": h("overlay"), "Stripe.background": h("bg")},
        "EditorTabs": {"background": h("bg"), "selectedBackground": h("surface"), "underlinedTabBackground": h("surface"),
                       "underlineColor": h("blue"), "inactiveUnderlineColor": h("comment"), "hoverBackground": h("overlay"),
                       "borderColor": h("overlay"), "underlinedTabForeground": h("fg")},
        "StatusBar": {"background": h("bg"), "borderColor": h("overlay"), "Widget.hoverBackground": h("overlay")},
        "Popup": {"background": h("surface"), "borderColor": h("overlay"), "Header.activeBackground": h("surface"),
                  "Header.inactiveBackground": h("surface"), "separatorColor": h("overlay")},
        "PopupMenu": {"background": h("surface"), "selectionBackground": h("blue"), "selectionForeground": h("bg")},
        "Menu": {"background": h("surface"), "selectionBackground": h("blue"), "selectionForeground": h("bg"), "separatorColor": h("overlay")},
        "MenuItem": {"background": h("surface"), "selectionBackground": h("blue"), "selectionForeground": h("bg"), "acceleratorForeground": h("comment")},
        "List": {"background": h("bg"), "selectionBackground": h("blue"), "selectionForeground": h("bg"),
                 "selectionInactiveBackground": h("overlay"), "hoverBackground": h("surface")},
        "Tree": {"background": h("bg"), "selectionBackground": h("blue"), "selectionForeground": h("bg"),
                 "selectionInactiveBackground": h("overlay"), "hoverBackground": h("surface"), "modifiedItemForeground": h("blue")},
        "Table": {"background": h("bg"), "stripeColor": h("surface"), "selectionBackground": h("blue"), "selectionForeground": h("bg"),
                  "selectionInactiveBackground": h("overlay"), "gridColor": h("overlay")},
        "TableHeader": {"background": h("surface"), "bottomSeparatorColor": h("overlay"), "separatorColor": h("overlay")},
        "Button": {"startBackground": h("surface"), "endBackground": h("surface"), "startBorderColor": h("overlay"),
                   "endBorderColor": h("overlay"), "focusedBorderColor": h("blue"),
                   "default.startBackground": h("blue"), "default.endBackground": h("blue"), "default.foreground": h("bg"),
                   "default.startBorderColor": h("blue"), "default.endBorderColor": h("blue"), "default.focusedBorderColor": h("fg"),
                   "arc": 0},
        "ComboBox": {"background": h("surface"), "nonEditableBackground": h("surface"), "ArrowButton.background": h("surface"),
                     "ArrowButton.nonEditableBackground": h("surface"), "selectionBackground": h("blue"), "selectionForeground": h("bg")},
        "TextField": {"background": h("surface"), "selectionBackground": h("overlay"), "selectionForeground": h("fg")},
        "TextArea": {"background": h("surface"), "selectionBackground": h("overlay")},
        "EditorPane": {"background": h("bg"), "selectionBackground": h("overlay")},
        "Component": {"borderColor": h("overlay"), "focusedBorderColor": h("blue"), "focusColor": h("blue"),
                      "errorFocusColor": h("red"), "inactiveErrorFocusColor": h("red"), "warningFocusColor": h("yellow"),
                      "inactiveWarningFocusColor": h("yellow"), "arc": 0},
        "CheckBox": {"Background.Default": h("surface"), "Background.Selected": h("blue"), "Foreground.Selected": h("bg"),
                     "Border.Default": h("comment"), "Border.Selected": h("blue"), "Checkmark.Selected": h("bg")},
        "ProgressBar": {"trackColor": h("overlay"), "progressColor": h("blue"), "indeterminateStartColor": h("blue"),
                        "indeterminateEndColor": h("cyan"), "passedColor": h("green"), "failedColor": h("red")},
        "ScrollBar": {"thumbColor": h("overlay"), "hoverThumbColor": h("comment"), "Transparent.thumbColor": h("overlay"),
                      "Transparent.hoverThumbColor": h("comment"), "track": h("bg")},
        "TabbedPane": {"underlineColor": h("blue"), "hoverColor": h("overlay"), "focusColor": h("surface"), "contentAreaColor": h("overlay")},
        "Notification": {"background": h("surface"), "borderColor": h("overlay"), "errorBackground": h("surface"),
                         "errorBorderColor": h("red"), "errorForeground": h("fg"), "ToolWindow.informativeBackground": h("surface"),
                         "ToolWindow.warningBackground": h("surface"), "ToolWindow.errorBackground": h("surface")},
        "ToolTip": {"background": h("surface"), "foreground": h("fg"), "borderColor": h("blue")},
        "Link": {"activeForeground": h("cyan"), "hoverForeground": h("cyan"), "pressedForeground": h("blue"),
                 "visitedForeground": h("magenta")},
        "Counter": {"background": h("blue"), "foreground": h("bg")},
        "SearchMatch": {"startBackground": h("yellow"), "endBackground": h("yellow")},
        "SearchEverywhere": {"Header.background": h("surface"), "Tab.selectedBackground": h("overlay"),
                             "SearchField.background": h("surface"), "List.separatorForeground": h("comment")},
        "VersionControl.FileHistory.Commit.selectedBranchBackground": h("surface"),
        "FileColor": {"Yellow": h("surface"), "Green": h("surface"), "Blue": h("surface"), "Violet": h("surface"),
                      "Orange": h("surface"), "Rose": h("surface")},
    },
    "icons": {"ColorPalette": {
        "Actions.Grey": h("comment"), "Actions.Red": h("red"), "Actions.Yellow": h("yellow"), "Actions.Green": h("green"),
        "Actions.Blue": h("blue"), "Actions.GreyInline.Dark": h("comment"),
        "Objects.Grey": h("comment"), "Objects.RedStatus": h("red"), "Objects.Red": h("red"), "Objects.Pink": h("magenta"),
        "Objects.Yellow": h("yellow"), "Objects.Green": h("green"), "Objects.Blue": h("blue"), "Objects.Purple": h("magenta"),
        "Objects.BlackText": h("bg"), "Objects.YellowDark": h("orange"), "Objects.GreenAndroid": h("green"),
        "Checkbox.Background.Default.Dark": h("surface"), "Checkbox.Border.Default.Dark": h("comment"),
        "Checkbox.Foreground.Selected.Dark": h("bg"), "Checkbox.Background.Selected.Dark": h("blue"),
        "Checkbox.Border.Selected.Dark": h("blue")}},
}
json.dump(tema, open(os.path.join(AQUI, "src/themes/iso-sensory.theme.json"), "w"), ensure_ascii=False, indent=2)
open(os.path.join(AQUI, "src/META-INF/plugin.xml"), "w").write("""<idea-plugin>
  <id>local.iso-sensory.theme</id>
  <name>ISO-SENSORY Theme</name>
  <version>1.0.0</version>
  <vendor>Nícolas Bordignon</vendor>
  <description>Tema de acessibilidade visual ISO-SENSORY (paleta OKLCH de luminância fixa): interface e esquema de cores do editor.</description>
  <idea-version since-build="241"/>
  <depends>com.intellij.modules.platform</depends>
  <extensions defaultExtensionNs="com.intellij">
    <themeProvider id="iso-sensory" path="/themes/iso-sensory.theme.json"/>
  </extensions>
</idea-plugin>
""")
print("ok:", len(cores), "cores,", len(atributos), "atributos")
